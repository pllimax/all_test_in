"""
Self-contained performance dashboard - no Docker/Prometheus/Grafana required.
Reads benchmark files directly and serves an interactive web dashboard.
Each test case = model + quantization + parallelism + input_len + output_len + request_rate + dataset
Results are compared across dates for each exact test case.
"""
import os
import re
import json
import sys
import time
import threading
import datetime
from concurrent.futures import ThreadPoolExecutor
import urllib.request
import urllib.parse
import http.server
import socketserver
import subprocess
import shutil
from prometheus_exporter import parse_filename, parse_benchmark_file, collect_eval_data, collect_accuracy_only_data, GIT_PULL_ENABLED, GIT_METRICS_DIR, get_metrics_dir, _iter_metrics_files, PERF_ONLY_FIELDS, git_pull


def _run(cmd, **kw):
    """subprocess.run 包装：默认捕获输出并以 UTF-8 解码（兼容 Windows 下 git 的
    UTF-8 输出与本地 GBK 编码不一致导致 text=True 解码抛异常的问题）。"""
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    kw.setdefault("encoding", "utf-8")
    kw.setdefault("errors", "replace")
    return subprocess.run(cmd, **kw)

DASHBOARD_PORT = int(os.environ.get("DASHBOARD_PORT", "8080"))
# 默认仅监听本机回环地址，避免在共享网络中意外暴露性能数据与备注接口；
# 需要对外提供时显式设置 DASHBOARD_HOST=0.0.0.0（并建议配置 NOTE_API_TOKEN）。
DASHBOARD_HOST = os.environ.get("DASHBOARD_HOST", "127.0.0.1")
# API 响应 CORS 来源：默认空（不发送 CORS 头，同源访问不受影响）；
# 需允许其它前端跨域访问时显式配置，例如 DASHBOARD_CORS_ORIGIN=https://example.com
DASHBOARD_CORS_ORIGIN = os.environ.get("DASHBOARD_CORS_ORIGIN", "")

# ============================================================
# 受管源码仓缓存目录（方案A）
# 配置了 repo_url 的 source，其用例列表 YAML 与测试脚本（基线）由
# dashboard 自己稀疏克隆/更新到该缓存目录，不再依赖本地手动克隆路径。
# 稀疏检出仅保留 workflows YAML 与测试脚本目录，避免全量克隆过大。
# ============================================================
TESTCASES_CACHE_DIR = os.environ.get(
    "TESTCASES_CACHE_DIR",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), ".testcases_repo"),
)
SPARSE_CHECKOUT_PATHS = [
    ".github/workflows",
    "test/registered/ascend",
    "test/registered/npu",
    # NPU suite 也可能注册 npu 子树之外的用例（如 nightly-1 的 unit 用例、
    # nightly-acc-4-npu-a5 的 accuracy/models 用例），需一并检出
    "test/registered/unit",
    "test/registered/accuracy",
]
# 源码仓周期性同步间隔（秒），与基线/链接缓存 TTL 一致（默认每 2 小时）
SOURCE_SYNC_INTERVAL = int(os.environ.get("SOURCE_SYNC_INTERVAL", "7200"))

# ============================================================
# suite → 用例 映射（新框架聚合 job 适配）
# 新测试框架将 a3 芯片用例聚合到 suite job（如 nightly-perf-2-npu-a3）运行，
# job 名 = suite 名，不含具体用例名。为把用例链接到其聚合 job，需从用例文件
# 的 register_npu_ci(suite="X", nightly=True) 注册信息构建 suite→用例 映射。
# pllimax 分支已合并到社区 main，直接使用 sgl-project/sglang 的 main 分支。
# ============================================================
SUITE_REGISTRY_CACHE_DIR = os.environ.get(
    "SUITE_REGISTRY_CACHE_DIR",
    os.path.join(TESTCASES_CACHE_DIR, "suite_registry"),
)
SUITE_REGISTRY_REPO_URL = os.environ.get(
    "SUITE_REGISTRY_REPO_URL", "https://github.com/sgl-project/sglang.git"
)
SUITE_REGISTRY_BRANCH = os.environ.get(
    "SUITE_REGISTRY_BRANCH", "main"
)
# NPU suite 用例可能分布在 npu 之外的子树（unit / accuracy），全部纳入扫描
SUITE_REGISTRY_SUBDIRS = [
    "test/registered/npu",
    "test/registered/unit",
    "test/registered/accuracy",
]

# ============================================================
# 平台展示用例的本地配置文件（权威来源）
# 为避免 GitHub 社区仓中用例被他人删除/修改导致平台用例列表漂移，
# 将识别到的用例清单固化为本地 testcases_config.json，
# collect_expected_test_cases 优先从该文件加载。
# 如需更新用例列表，执行 python dashboard.py --update-testcases-config
# （会先同步代码仓，再基于最新 YAML + 注册器扫描结果重新生成配置文件）。
# ============================================================
TESTCASES_CONFIG_FILE = os.environ.get(
    "TESTCASES_CONFIG_FILE",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "testcases_config.json"),
)

# 镜像版本配置：用例可通过 testcases_config.json 的 images 字段配置在哪些镜像上
# 执行/展示；不配置时默认视为仅在 DEFAULT_CASE_IMAGE（a3-cann9.2.0）上执行。
DEFAULT_IMAGE_VERSION = "a3-cann9.0.0"  # 历史无镜像标签数据的归一化兜底（历史数据实际运行于 cann9.0.0，保持不变）
DEFAULT_CASE_IMAGE = "a3-cann9.2.0"     # 用例未配置 images 字段时的默认镜像（nightly 主镜像已切换 cann9.2.0）
# cann9.0.0 已下线（镜像不再使用），不再作为合法展示版本；
# 历史无镜像标签数据兜底到 a3-cann9.0.0 后会被过滤，不再展示。
# cann9.1.0 保留用于展示历史数据；nightly 主镜像已切换 cann9.2.0。
VALID_IMAGE_VERSIONS = {"a3-cann9.1.0", "a3-cann9.2.0", "a5"}

# 占位行（未执行行）生成时间窗（天）：仅生成近 N 天及各分支最新一天的占位符。
# 前端历史窗口默认 7 天、最大 365 天，窗口外的"未执行"行无展示价值；
# 无时间窗会导致 /api/data payload 与 GitHub job 解析队列随历史数据无限膨胀。
PLACEHOLDER_HISTORY_DAYS = int(os.environ.get("PLACEHOLDER_HISTORY_DAYS", "90") or "90")

# 用例 → suite 全局映射（构建成功后缓存）
_suite_case_map = None       # {suite: [case_name, ...]}
_case_suite_map = None       # {case_name: suite}
_nightly_cases = None        # {case_name, ...} 注册表标记 nightly=True 的用例集合
_suite_map_ts = 0.0
_suite_map_lock = threading.RLock()  # 保护 suite 映射缓存的并发读写


def get_config_paths():
    """
    Get configuration paths with priority: environment variable > config file > relative path default.
    Supports cross-platform usage without modifying source code.

    Config structure (dashboard_config.json):
    {
        "sources": {
            "fulltest": {
                "repo_url": "https://...",
                "repo_root": "/path/to/repo",
                "yaml_config": "relative/path/to/workflow.yml"
            },
            "nightly": { ... }
        }
    }
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    config_file = os.path.join(current_dir, "dashboard_config.json")

    config_data = {}
    if os.path.isfile(config_file):
        try:
            with open(config_file, "r", encoding="utf-8") as f:
                config_data = json.load(f)
            print(f"[config] Loaded config from: {config_file}")
        except Exception as e:
            print(f"[config] Warning: Failed to load config file {config_file}: {e}")

    # Parse new "sources" structure
    sources = {}
    if "sources" in config_data:
        for source_name, source_cfg in config_data["sources"].items():
            repo_root = source_cfg.get("repo_root", "")
            yaml_rel = source_cfg.get("yaml_config", "")
            repo_url = source_cfg.get("repo_url", "")
            branch = source_cfg.get("branch", "")
            env_prefix = source_name.upper()

            # env var overrides
            repo_root = os.environ.get(f"{env_prefix}_REPO_ROOT", repo_root)
            yaml_rel = os.environ.get(f"{env_prefix}_YAML_CONFIG", yaml_rel)
            repo_url = os.environ.get(f"{env_prefix}_REPO_URL", repo_url)
            branch = os.environ.get(f"{env_prefix}_BRANCH", branch)

            # 方案A：配置了 repo_url 时，优先使用 dashboard 自管理的
            # 稀疏克隆缓存目录（.testcases_repo/{source_name}）。
            # 用例 YAML 与测试脚本（基线）均从该 git 仓动态读取，
            # 不依赖本地手动克隆的社区仓/测试仓路径。
            # 受管目录由 sync_repos 在启动时克隆/更新（clone 失败时
            # _sync_managed_repo 会打印错误，collect_* 内部跳过不存在的目录，
            # 不会因受管目录不可用导致 YAML 与测试脚本全部缺失）。
            if repo_url:
                managed_root = os.path.join(TESTCASES_CACHE_DIR, source_name)
                print(f"[config] {source_name}: 使用受管克隆目录 {managed_root} (branch={branch or 'main'}, 本地回退 {repo_root})")
                repo_root = managed_root

            if repo_root and yaml_rel:
                yaml_abs = os.path.join(repo_root, yaml_rel)
                sources[source_name] = {
                    "repo_root": repo_root,
                    "yaml_config": yaml_abs,
                    "repo_url": repo_url,
                    "branch": branch,
                }
                print(f"[config] {source_name}: repo={repo_root}, yaml={yaml_abs}")
            else:
                print(f"[config] Warning: source '{source_name}' missing repo_root or yaml_config")

    # Legacy fallback: flat structure with yaml_configs + test_scripts_roots
    if not sources:
        print("[config] Using legacy flat config structure")
        yaml_configs = []
        yaml_env = os.environ.get("YAML_CONFIG_PATHS")
        if yaml_env:
            yaml_configs = [p.strip() for p in yaml_env.split(";") if p.strip()]
        elif "yaml_configs" in config_data:
            yaml_configs = config_data["yaml_configs"]
        else:
            default_sglang_root = os.path.join(os.path.dirname(current_dir), "sglang")
            yaml_configs = [
                os.path.join(default_sglang_root, ".github", "workflows", "full-test-npu.yml"),
                os.path.join(default_sglang_root, ".github", "workflows", "nightly-test-npu.yml"),
            ]

        test_scripts_roots = []
        fulltest_root = os.environ.get("FULLTEST_TEST_SCRIPTS_ROOT", "")
        nightly_root = os.environ.get("NIGHTLY_TEST_SCRIPTS_ROOT", "")
        if not fulltest_root and "fulltest_test_scripts_root" in config_data:
            fulltest_root = config_data["fulltest_test_scripts_root"]
        if not nightly_root and "nightly_test_scripts_root" in config_data:
            nightly_root = config_data["nightly_test_scripts_root"]
        if fulltest_root:
            test_scripts_roots.append(fulltest_root)
        if nightly_root:
            test_scripts_roots.append(nightly_root)

        # Map legacy: index 0=fulltest, index 1=nightly
        for i, yp in enumerate(yaml_configs):
            src_name = "fulltest" if i == 0 else "nightly"
            root = test_scripts_roots[i] if i < len(test_scripts_roots) else ""
            sources[src_name] = {
                "repo_root": root,
                "yaml_config": yp,
                "repo_url": "",
                "branch": "",
            }

    # Validate and build derived structures
    valid_sources = {}
    for src_name, src_cfg in sources.items():
        repo_root = src_cfg["repo_root"]
        yaml_config = src_cfg["yaml_config"]
        if os.path.isfile(yaml_config):
            valid_sources[src_name] = src_cfg.copy()
        else:
            # 方案A：受管克隆目录在 sync_repos 前尚未创建，属正常现象，不告警
            if not src_cfg.get("repo_url"):
                print(f"[config] Warning: yaml not found for '{src_name}': {yaml_config}")
            # still keep it for repo sync, but mark yaml as missing
            valid_sources[src_name] = src_cfg.copy()
            valid_sources[src_name]["yaml_valid"] = False
            if src_name == "nightly":
                valid_sources[src_name]["yaml_valid"] = True  # still try

    test_scripts_roots = []
    yaml_configs = []
    for src_name, src_cfg in valid_sources.items():
        repo_root = src_cfg["repo_root"]
        # 测试脚本可能位于 test/registered/ascend 或 test/registered/npu
        # 注：不在此处用 os.path.isdir 过滤 —— 方案A 的受管目录由 sync_repos
        # 在启动后克隆创建；collect_baselines / _get_nnodes_from_script /
        # collect_script_urls 内部均会跳过不存在的目录，这里仅登记候选路径。
        if repo_root:
            for sub in ("ascend", "npu"):
                scripts_path = os.path.join(repo_root, "test", "registered", sub)
                if scripts_path not in test_scripts_roots:
                    test_scripts_roots.append(scripts_path)
        yaml_configs.append(src_cfg["yaml_config"])

    # Parse branch_repo_map: {branch前缀: repo_url}
    # 用于解析 CI 运行（GitHub Actions run）所属的仓库，
    # 分支模式数据目录名为 {分支}-{create_date}-{run_id}，run 通常运行在分支的 fork 仓。
    branch_repo_map = {}
    if "branch_repo_map" in config_data:
        branch_repo_map = {
            str(k).strip(): str(v).strip()
            for k, v in config_data["branch_repo_map"].items()
            if str(k).strip() and str(v).strip()
        }
    branch_repo_map_env = os.environ.get("BRANCH_REPO_MAP", "")
    if branch_repo_map_env:
        try:
            parsed = json.loads(branch_repo_map_env)
            if isinstance(parsed, dict):
                branch_repo_map = {str(k).strip(): str(v).strip() for k, v in parsed.items()}
        except Exception as e:
            print(f"[config] Warning: Failed to parse BRANCH_REPO_MAP env: {e}")
    if branch_repo_map:
        print(f"[config] branch_repo_map: {branch_repo_map}")

    return {
        "sources": valid_sources,
        "yaml_configs": yaml_configs,
        "test_scripts_roots": test_scripts_roots,
        "branch_repo_map": branch_repo_map,
    }


_config = get_config_paths()
SOURCES = _config["sources"]
YAML_CONFIGS = _config["yaml_configs"]
TEST_SCRIPTS_ROOTS = _config["test_scripts_roots"]
BRANCH_REPO_MAP = _config["branch_repo_map"]

# ============================================================
# 用例备注（notes）
# 每条备注针对「某一条执行结果」保存，而不是整个用例（yaml_name）共享一条。
# 执行结果由复合键标识：{yaml_name}|{date}|{branch}|{run_id}，
# 保证同一用例在不同日期/分支/run 下的执行结果可分别备注。
# 备注本地持久化到 notes.json，并可选定期 commit/push 到 git 仓（与 collect_metrics.sh 的 git 上传模式一致）。
# ============================================================
NOTES_FILE = os.environ.get(
    "NOTES_FILE",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.json"),
)
# 定期将备注持久化到 git 仓的间隔（秒），默认 14400s（4 小时）
NOTES_GIT_INTERVAL = int(os.environ.get("NOTES_GIT_INTERVAL", "14400"))
# 是否启用 git 持久化（配置 repo 与 git 可用时才有意义）
NOTES_GIT_PUSH_ENABLED = os.environ.get("NOTES_GIT_PUSH", "1") != "0"

NOTES_KEY_SEP = "|"

_notes = {}          # {复合键: note_text}
_notes_loaded = False
_notes_dirty = False  # 本地已有变更但尚未提交到 git
_notes_lock = threading.RLock()  # RLock：save_note 内调用 load_notes 需可重入


def _notes_path():
    return NOTES_FILE


def note_key_for(yaml_name, date="", branch="", run_id=""):
    """构造某条执行结果的备注复合键。"""
    return NOTES_KEY_SEP.join(
        [str(yaml_name or ""), str(date or ""), str(branch or ""), str(run_id or "")]
    )


def note_key_for_item(item):
    """从数据条目构造备注复合键。"""
    return note_key_for(
        item.get("yaml_name", ""),
        item.get("date", ""),
        item.get("branch", ""),
        item.get("run_id", ""),
    )


def load_notes():
    """加载备注（进程内缓存，首次从 notes.json 读取）。"""
    global _notes, _notes_loaded
    if _notes_loaded:
        return _notes
    with _notes_lock:
        if _notes_loaded:
            return _notes
        _notes = {}
        if os.path.isfile(_notes_path()):
            try:
                with open(_notes_path(), "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    _notes = {str(k): str(v) for k, v in data.items()}
            except Exception as e:
                print(f"[notes] load notes failed: {e}")
        _notes_loaded = True
        return _notes


def _write_notes_atomic(notes):
    """原子写 notes.json：先写临时文件再 os.replace，避免进程中断留下半写文件。"""
    tmp_path = _notes_path() + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, _notes_path())


def save_note(key, note_text):
    """保存一条执行结果的备注（复合键），立即写盘。返回 True 表示成功。"""
    global _notes, _notes_dirty
    with _notes_lock:
        load_notes()
        note_text = (note_text or "").strip()
        if note_text:
            _notes[key] = note_text
        else:
            _notes.pop(key, None)
        try:
            _write_notes_atomic(_notes)
            _notes_dirty = True
            return True
        except Exception as e:
            print(f"[notes] save notes failed: {e}")
            return False


def clear_notes_for_case(yaml_name):
    """删除某用例（yaml_name）的所有历史备注条目（纯键 + 复合键）。返回删除条数。
    用例名带/不带 test_npu_ 前缀两种形态下的备注键均会清除（兼容配置改名前后）。
    """
    global _notes, _notes_dirty
    with _notes_lock:
        load_notes()
        prefix = str(yaml_name or "").strip()
        if not prefix:
            return 0
        prefixes = _note_name_variants(prefix) or [prefix]
        removed = []
        for p in prefixes:
            removed.extend(k for k in _notes
                           if k == p or k.startswith(p + NOTES_KEY_SEP))
        removed = list(dict.fromkeys(removed))
        for k in removed:
            _notes.pop(k, None)
        try:
            _write_notes_atomic(_notes)
            _notes_dirty = True
            return len(removed)
        except Exception as e:
            print(f"[notes] clear notes failed: {e}")
            return 0


def _note_name_variants(yaml_name):
    """返回用例名的两种形态（裸名 / 带 test_npu_ 前缀），用于备注键的兼容匹配。

    配置中的用例名可能从裸名改为 test_npu_ 前缀（或反之），历史备注键可能以任意
    一种形态保存，匹配时需同时尝试两种，避免用例改名后备注在界面「丢失」。
    """
    name = str(yaml_name or "")
    if not name:
        return []
    if name.startswith("test_npu_"):
        return [name, name[len("test_npu_"):]]
    return [name, "test_npu_" + name]


def attach_notes(items):
    """为每条数据附加 note / note_date 字段（按执行结果复合键匹配）。

    优先级：
      1) 精确复合键命中 → 该执行结果自己的备注，note_date 为空（即当日备注）。
      2) 未命中 → 回退到该用例（同 yaml_name）最新的历史备注：从所有复合键中
         取日期（date）最大的一条作为默认备注，并附加其日期 note_date；
         若该用例只有纯 yaml_name 历史键（无日期）则回退到该键且 note_date 为空。

    备注键中的用例名可能带/不带 test_npu_ 前缀（配置曾改名为带前缀），
    精确复合键与历史回退匹配均按两种形态兼容（见 _note_name_variants）。
    """
    notes = load_notes()
    # 预构建 yaml_name → (date, note) 的最新历史备注映射（复合键，date 最大者）
    latest_hist = {}
    # 加锁保护对共享 _notes 字典的迭代，避免与 save_note / clear_notes_for_case
    # 的并发修改产生 RuntimeError: dictionary changed size during iteration
    with _notes_lock:
        for k, v in notes.items():
            parts = k.split(NOTES_KEY_SEP)
            if len(parts) >= 2:
                yaml_name = parts[0]
                date = parts[1]
                # 以裸名/带前缀两种形态登记，兼容用例改名前后保存的备注键
                for variant in _note_name_variants(yaml_name):
                    cur = latest_hist.get(variant)
                    if cur is None or date > cur[0]:
                        latest_hist[variant] = (date, v)
    for item in items:
        key = note_key_for_item(item)
        note = notes.get(key)
        note_date = None
        if note is None:
            yaml_name = str(item.get("yaml_name", "") or "")
            variants = _note_name_variants(yaml_name)
            # 尝试另一种形态的精确复合键（如备注保存在裸名键下）
            if variants:
                for vname in variants[1:]:
                    alt_key = note_key_for(
                        vname,
                        item.get("date", ""),
                        item.get("branch", ""),
                        item.get("run_id", ""),
                    )
                    note = notes.get(alt_key)
                    if note:
                        break
            # 回退到该用例最新的历史备注 / 纯 yaml_name 备注键（两种形态均尝试）
            if not note:
                hist = None
                for vname in (variants or [yaml_name]):
                    hist = latest_hist.get(vname)
                    if hist is not None:
                        break
                if hist is not None:
                    note, note_date = hist[1], hist[0]
                else:
                    for vname in (variants or [yaml_name]):
                        note = notes.get(vname, "")
                        if note:
                            break
        item["note"] = note or ""
        if note_date:
            item["note_date"] = note_date
        else:
            # 清理陈旧残留：未命中历史备注时显式移除，避免复用旧数据里的 note_date
            item.pop("note_date", None)
    return items

# Test cases to exclude from the dashboard
EXCLUDED_TEST_CASES = {
    "glm4_6v_flash_1p_mmmu",
    "test_npu_cp_vs_nocp_ttft",
}

# Mapping from test script attribute names to metric names
ATTR_TO_METRIC = {
    "ttft": "mean_ttft",
    "tpot": "mean_tpot",
    "e2e_latency": "mean_e2e_latency",
    "output_token_throughput": "output_token_throughput",
    "accuracy": "eval_score",
}

# Regex patterns to extract baseline values from Python test scripts
BASELINE_PATTERNS = {
    "ttft": re.compile(r'^\s*ttft\s*=\s*([\d.]+)', re.MULTILINE),
    "tpot": re.compile(r'^\s*tpot\s*=\s*([\d.]+)', re.MULTILINE),
    "e2e_latency": re.compile(r'^\s*e2e_latency\s*=\s*([\d.]+)', re.MULTILINE),
    "output_token_throughput": re.compile(r'^\s*output_token_throughput\s*=\s*([\d.]+)', re.MULTILINE),
    "accuracy": re.compile(r'^\s*accuracy\s*=\s*([\d.]+)', re.MULTILINE),
}


def parse_test_script_baselines(filepath):
    """Parse a single test script file and extract baseline values."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception:
        return {}
    baselines = {}
    for attr, pattern in BASELINE_PATTERNS.items():
        match = pattern.search(content)
        if match:
            metric = ATTR_TO_METRIC[attr]
            try:
                baselines[metric] = float(match.group(1))
            except ValueError:
                pass
    return baselines


# 基线缓存：启动时从两个仓刷新一次，此后周期性自动刷新（TTL），
# 避免平台长时间运行期间脚本仓新增/更新用例而基线不更新。
BASELINES_CACHE_TTL = 600  # 秒
_baselines_cache = None
_baselines_cache_ts = 0.0
_baselines_lock = threading.RLock()  # 保护基线缓存的并发读写


def collect_baselines(force=False):
    """Scan all test scripts and collect baseline values.
    Returns a dict: {test_case_name: {metric: value, ...}}
    每次启动 dashboard 时通过 force=True 刷新；此后每 BASELINES_CACHE_TTL 秒自动重扫。
    """
    global _baselines_cache, _baselines_cache_ts
    now = time.time()
    with _baselines_lock:
        if not force and _baselines_cache is not None and (now - _baselines_cache_ts) < BASELINES_CACHE_TTL:
            return _baselines_cache

    results = {}
    for category in ["performance", "accuracy"]:
        for test_scripts_root in TEST_SCRIPTS_ROOTS:
            cat_dir = os.path.join(test_scripts_root, category)
            if not os.path.isdir(cat_dir):
                continue
            for dirpath, _, filenames in os.walk(cat_dir):
                for filename in filenames:
                    if not filename.endswith(".py") or filename.startswith("__"):
                        continue
                    test_case_name = filename[:-3]
                    filepath = os.path.join(dirpath, filename)
                    baselines = parse_test_script_baselines(filepath)
                    if baselines:
                        if test_case_name not in results:
                            results[test_case_name] = {}
                        results[test_case_name].update(baselines)
    with _baselines_lock:
        _baselines_cache = results
        _baselines_cache_ts = time.time()
    return results


# ============================================================
# 用例脚本 Git 平台链接
# 启动时（sync_repos 拉取最新脚本后）强制重建一次，此后每
# SCRIPT_URLS_CACHE_TTL 秒自动重扫，保证新增/更新用例的链接始终最新。
# 结果形如: {script_name: {source_name: web_url}}
#   script_name = test_npu_xxx.py 去掉后缀；source_name = fulltest/nightly
# ============================================================
SCRIPT_URLS_CACHE_TTL = 600  # 秒
_script_urls_cache = {}
_script_urls_cache_ts = 0.0
_script_urls_lock = threading.RLock()  # 保护脚本链接缓存的并发读写


def _normalize_web_url(url):
    """将 git 仓库地址归一化为网页基地址（去掉 .git 后缀，ssh 形式转 https）。"""
    url = re.sub(r"\.git$", "", (url or "").strip())
    m = re.match(r"^git@([^:]+):(.+)$", url)
    if m:
        url = "https://" + m.group(1) + "/" + m.group(2)
    return url.rstrip("/")


def _get_git_web_url(repo_root, repo_url):
    """获取仓库在 Git 平台上的网页访问基地址（不含 .git 后缀）。
    优先使用配置的 repo_url，为空时回退到本地 git remote origin。
    支持 https://host/org/repo.git 与 git@host:org/repo.git 两种形式。
    无法解析时返回空字符串。
    """
    url = (repo_url or "").strip()
    if not url:
        try:
            result = _run(
                ["git", "remote", "get-url", "origin"],
                capture_output=True, text=True, timeout=15,
                cwd=repo_root,
            )
            if result.returncode == 0:
                url = result.stdout.strip()
        except Exception:
            pass
    if not url:
        return ""
    return _normalize_web_url(url)


def _get_git_branch(repo_root):
    """获取仓库当前分支名，失败时返回空字符串。"""
    try:
        result = _run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True, text=True, timeout=15,
            cwd=repo_root,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return ""


def _script_path_priority(rel_path):
    """用例脚本路径优先级（数值越小越优先）：同一脚本名在多个目录存在时，
    优先取 NPU nightly 实际执行的路径，避免链接指向 xpu/ 等无关变体。"""
    p = "/" + rel_path.lower()
    for rank, marker in enumerate(("/registered/npu/", "/registered/ascend/",
                                   "/registered/unit/", "/registered/xpu/")):
        if marker in p:
            return rank
    return 9


def _list_registered_scripts(repo_root):
    """列出 test/registered 下受版本控制的用例脚本（相对路径，按优先级排序）。

    优先 `git ls-files`：源码仓为稀疏检出（仅 ascend/npu，如 nightly 仓），
    索引中仍保留全部受控路径，可覆盖 unit/ 等未检出目录的用例脚本，
    避免这些用例的脚本链接缺失（如 test_vision_backend_selection）。
    git 不可用或仓库异常时回退到 ascend/npu 目录遍历。
    """
    rels = []
    try:
        result = _run(
            ["git", "ls-files", "test/registered"],
            cwd=repo_root, capture_output=True, text=True, timeout=30,
        )
        if result.returncode == 0:
            rels = [
                ln.strip() for ln in result.stdout.splitlines()
                if ln.strip().endswith(".py")
                and not os.path.basename(ln.strip()).startswith("__")
            ]
    except Exception:
        rels = []
    if not rels:
        for sub in ("ascend", "npu"):
            scripts_root = os.path.join(repo_root, "test", "registered", sub)
            if not os.path.isdir(scripts_root):
                continue
            for dirpath, _, filenames in os.walk(scripts_root):
                for filename in filenames:
                    if not filename.endswith(".py") or filename.startswith("__"):
                        continue
                    rels.append(
                        os.path.relpath(
                            os.path.join(dirpath, filename), repo_root
                        ).replace("\\", "/")
                    )
    return sorted(rels, key=lambda r: (_script_path_priority(r), r))


def collect_script_urls(force=False):
    """扫描各测试脚本仓（test/registered），构建脚本 → Git 平台链接映射。
    每次启动 dashboard 时通过 force=True 重建；此后每 SCRIPT_URLS_CACHE_TTL 秒自动重扫。
    """
    global _script_urls_cache, _script_urls_cache_ts
    now = time.time()
    with _script_urls_lock:
        if not force and _script_urls_cache and (now - _script_urls_cache_ts) < SCRIPT_URLS_CACHE_TTL:
            return _script_urls_cache

    results = {}
    for src_name, src_cfg in SOURCES.items():
        repo_root = src_cfg.get("repo_root", "")
        repo_url = src_cfg.get("repo_url", "")
        if not repo_root or not os.path.isdir(repo_root):
            continue
        web_base = _get_git_web_url(repo_root, repo_url)
        branch = _get_git_branch(repo_root)
        if not web_base or not branch:
            continue
        for rel_path in _list_registered_scripts(repo_root):
            script_name = os.path.basename(rel_path)[:-3]
            url = f"{web_base}/blob/{branch}/{rel_path}"
            # 同名脚本多目录并存时保留优先级最高的路径（首次写入即最优）
            results.setdefault(script_name, {}).setdefault(src_name, url)

    with _script_urls_lock:
        _script_urls_cache = results
        _script_urls_cache_ts = time.time()
    return results


def _match_script_urls(yaml_name, sources, script_urls):
    """根据用例 yaml_name 与其来源（fulltest/nightly）匹配脚本链接列表。
    yaml_name 可能带/不带 test_npu_ 前缀，两种形式都尝试。
    返回: [{"source": "fulltest", "url": "https://..."}, ...]
    """
    candidates = []
    if yaml_name:
        candidates.append(yaml_name)
        if not yaml_name.startswith("test_npu_"):
            candidates.append("test_npu_" + yaml_name)
    links = []
    for key in candidates:
        mapping = script_urls.get(key, {})
        if not mapping:
            continue
        for s in sources:
            url = mapping.get(s, "")
            if url and all(link["url"] != url for link in links):
                links.append({"source": s, "url": url})
        if links:
            break
    return links


def _resolve_repo_web_url(url):
    """将 repo_url 归一化为网页基地址（去掉 .git 后缀，ssh 形式转 https）。"""
    return _normalize_web_url(url)


def _get_repo_web_base_for_run(branch, source, run_workflow=""):
    """确定 CI 运行（GitHub Actions run）链接所属的仓库网页基地址。
    匹配优先级：
      0. 按数据实际来源的 workflow 目录（如 Nightly_Test_NPU → nightly）查 branch_repo_map；
      1. 按来源名（fulltest/nightly）查 branch_repo_map；
      2. 按分支前缀（最长优先）查 branch_repo_map；
      3. 回退到该来源配置的 base 仓（git remote）。
    无法解析时返回空字符串。
    """
    sources = [s.strip() for s in str(source or "").split(",") if s.strip()]
    # 0) 实际 workflow 目录优先（最精确：run 具体跑在哪个 workflow）。
    #    _iter_metrics_files 产出的 workflow 已是映射后的来源名（fulltest/nightly）。
    if run_workflow and run_workflow in BRANCH_REPO_MAP:
        web = _resolve_repo_web_url(BRANCH_REPO_MAP[run_workflow])
        if web:
            return web
    # 1) 来源名直查（如 "fulltest" / "nightly"）
    for s in sources:
        if s in BRANCH_REPO_MAP:
            web = _resolve_repo_web_url(BRANCH_REPO_MAP[s])
            if web:
                return web
    # 2) 分支前缀最长匹配（兼容分支模式数据目录 {branch}-{date}-{run_id}）
    if branch:
        for prefix in sorted(BRANCH_REPO_MAP, key=len, reverse=True):
            if branch.startswith(prefix):
                web = _resolve_repo_web_url(BRANCH_REPO_MAP[prefix])
                if web:
                    return web
    # 3) 回退来源配置的 base 仓
    for s in sources:
        src_cfg = SOURCES.get(s, {})
        repo_root = src_cfg.get("repo_root", "")
        if repo_root:
            web = _get_git_web_url(repo_root, src_cfg.get("repo_url", ""))
            if web:
                return web
    return ""


# GitHub Actions job 终态失败结论（与前端 dashboard.html 的 FAIL_JOB_CONCLUSIONS 一致）
JOB_FAIL_CONCLUSIONS = {"failure", "timed_out", "action_required", "cancelled"}


# ============================================================
# 用例执行结果持久化
# 将 GitHub jobs / suite 日志解析得到的用例状态保存到本地 JSON 文件：
# 服务重启或后台缓存被淘汰后，页面首次打开即可直接展示上次结果，
# 无需等待重新抓取 jobs 与下载 suite 日志；后台线程仍会持续刷新最新状态。
# ============================================================
CASE_RESULT_CACHE_FILE = os.environ.get(
    "CASE_RESULT_CACHE_FILE",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "ci_case_results.json"),
)
CASE_RESULT_FIELDS = ("job_url", "job_status", "job_conclusion", "func_status")
_case_result_cache = {}
_case_result_loaded = False
_case_result_dirty = False
_case_result_lock = threading.RLock()
_case_result_io_lock = threading.Lock()


def _case_result_key(item):
    return "|".join(
        str(item.get(k, "") or "")
        for k in ("yaml_name", "date", "branch", "run_id", "image_norm")
    )


def _load_case_result_cache():
    """从磁盘加载用例执行结果持久化缓存（单次）。"""
    global _case_result_loaded
    with _case_result_lock:
        if _case_result_loaded:
            return
        _case_result_loaded = True
    path = CASE_RESULT_CACHE_FILE
    if not os.path.isfile(path):
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        records = data.get("results", data) if isinstance(data, dict) else None
        if isinstance(records, dict):
            with _case_result_lock:
                for k, v in records.items():
                    if isinstance(k, str) and isinstance(v, dict):
                        rec = {
                            f: v[f]
                            for f in CASE_RESULT_FIELDS
                            if v.get(f) not in (None, "")
                        }
                        if rec:
                            _case_result_cache[k] = rec
        print(f"[case-result] loaded {len(_case_result_cache)} records from {path}")
    except Exception as e:
        print(f"[case-result] load failed: {e}")


def _save_case_result_cache():
    """将持久化用例结果原子写回磁盘（仅在内容变化时调用）。"""
    global _case_result_dirty
    with _case_result_lock:
        if not _case_result_dirty:
            return
        snapshot = dict(_case_result_cache)
        _case_result_dirty = False
    path = CASE_RESULT_CACHE_FILE
    tmp = path + ".tmp"
    payload = {"version": 1, "updated_at": time.time(), "results": snapshot}
    with _case_result_io_lock:
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False)
            os.replace(tmp, path)
        except Exception as e:
            with _case_result_lock:
                _case_result_dirty = True
            print(f"[case-result] save failed: {e}")


def _apply_or_update_case_results(items):
    """用持久化结果补齐缺失状态，并把本轮最新状态回写持久化缓存。"""
    global _case_result_dirty
    _load_case_result_cache()
    changed = False
    with _case_result_lock:
        for item in items:
            if not item.get("run_id"):
                continue
            key = _case_result_key(item)
            rec = _case_result_cache.get(key)
            if rec:
                # 最新抓取结果优先；仅在缺失或占位行临时 no_job 时使用持久化值
                fresh_job = item.get("job_status")
                persisted_job = rec.get("job_status")
                if persisted_job and (
                    not fresh_job
                    or (fresh_job == "no_job" and persisted_job != "no_job")
                    or (fresh_job == "no_job" and rec.get("job_conclusion"))
                ):
                    item["job_status"] = persisted_job
                    if rec.get("job_conclusion"):
                        item["job_conclusion"] = rec["job_conclusion"]
                    if rec.get("job_url"):
                        item["job_url"] = rec["job_url"]
                elif not item.get("job_url") and rec.get("job_url"):
                    item["job_url"] = rec["job_url"]
                if not item.get("func_status") and rec.get("func_status"):
                    item["func_status"] = rec["func_status"]
            new_rec = {
                f: item[f]
                for f in CASE_RESULT_FIELDS
                if item.get(f) not in (None, "")
            }
            if new_rec and new_rec != rec:
                _case_result_cache[key] = new_rec
                changed = True
            elif not new_rec and rec is not None:
                _case_result_cache.pop(key, None)
                changed = True
        if changed:
            _case_result_dirty = True
    if changed:
        _save_case_result_cache()


def _attach_script_urls(items):
    """为每个数据条目附加 script_urls（用例脚本在 Git 平台的链接）与 run_url（GitHub Actions 运行链接）。"""
    script_urls = collect_script_urls()
    for item in items:
        sources = [s.strip() for s in str(item.get("source", "")).split(",") if s.strip()]
        item["script_urls"] = _match_script_urls(item.get("yaml_name", ""), sources, script_urls)
        run_id = str(item.get("run_id", "") or "")
        if run_id:
            web_base = _get_repo_web_base_for_run(
                item.get("branch", ""), item.get("source", ""), item.get("run_workflow", "")
            )
            if web_base:
                item["run_url"] = f"{web_base}/actions/runs/{run_id}"

    # 解析到具体 job（GitHub Actions job_id），失败时保留 run_url 兜底
    # 新框架：matrix job 名含用例名；聚合 suite job 名 = suite 名（如 nightly-perf-2-npu-a3），
    # 用例通过 suite→用例 映射匹配到聚合 job。
    jobs_cache = fetch_run_jobs_for_items(items)
    case_suite_map = get_case_suite_map()
    nightly_cases = get_nightly_cases()
    for item in items:
        run_id = str(item.get("run_id", "") or "")
        run_url = item.get("run_url", "")
        if item.get("placeholder"):
            # 占位行（该用例该镜像当日无真实数据）不按用例名匹配 matrix job
            # （会命中同 run 内另一镜像的 job，导致未执行的镜像行被误显示为通过）。
            # 但当本镜像对应的 suite 聚合 job 已执行失败时，用例无上传数据多半
            # 正是任务失败所致（环境崩溃/eval 未产出指标等），应显示「失败」而非
            # 「未执行」：仅采纳镜像感知 suite 匹配到的失败结论，不采纳 success
            # （聚合 suite 成功不代表本用例执行过）。
            if run_id and run_url:
                repo = _web_base_to_repo(run_url)
                jobs_for_run = jobs_cache.get((repo, run_id))
                ph_job = None
                if jobs_for_run:
                    yaml_name = str(item.get("yaml_name", "") or "")
                    base = re.sub(r"^test_npu_", "", yaml_name)
                    ph_suite = None
                    for c in (yaml_name, base, "test_npu_" + base):
                        if c in case_suite_map:
                            ph_suite = case_suite_map[c]
                            break
                    if not ph_suite:
                        ph_suite = JOB_LOG_METRIC_FALLBACK_SUITES.get(yaml_name)
                    if ph_suite:
                        # 镜像感知候选：优先本镜像变体；本镜像变体 job 不在本 run
                        # （如 CI 切单镜像后已无 -cann910 后缀 job）而另一变体存在
                        # 时切换到另一变体。run 内只会执行单镜像的 suite job，
                        # job 存在性校验保证双镜像场景不串镜像。
                        ph_cands = _suite_name_candidates(ph_suite, item.get("image_norm", ""))
                        if (
                            len(ph_cands) > 1
                            and not _suite_has_jobs(ph_cands[0], jobs_for_run)
                            and _suite_has_jobs(ph_cands[1], jobs_for_run)
                        ):
                            ph_cands = ph_cands[::-1]
                        for name in ph_cands[:1]:
                            if name in jobs_for_run:
                                ph_job = jobs_for_run[name]
                                break
                        if ph_job is None:
                            # matrix suite（multi-node-mix-poc 等）：聚合 job 不存在，
                            # 本用例的 job 形如 "suite (case, ...)"，一个 job 对应一个
                            # 用例，可安全采用（单镜像 run，无跨镜像误归因风险）
                            ph_job = _match_matrix_suite_job(base, jobs_for_run, ph_suite)
                    if ph_job is None:
                        # suite 映射滞后或 suite 改名兜底（如 multi-node-poc-accuracy-odd-day/
                        # even-day、multi-node-poc-hicache 未登记在 suite 映射中）：
                        # 按用例名在 matrix job 中定位。下方仍只采纳失败结论，
                        # 不会把未执行的镜像行误显示为通过。
                        ph_job = _match_matrix_job_by_case(base, jobs_for_run)
                if (
                    ph_job
                    and str(ph_job.get("status", "")).lower() == "completed"
                    and str(ph_job.get("conclusion", "")).lower() in JOB_FAIL_CONCLUSIONS
                ):
                    item["job_url"] = f"{run_url}/job/{ph_job['job_id']}"
                    item["job_status"] = ph_job.get("status", "")
                    item["job_conclusion"] = ph_job.get("conclusion", "")
                else:
                    item["job_status"] = "no_job"
            continue
        if run_id and run_url:
            repo = _web_base_to_repo(run_url)
            jobs_for_run = jobs_cache.get((repo, run_id))
            job = _match_job_for_case_with_suite(
                item.get("yaml_name", ""), jobs_for_run, case_suite_map,
                item.get("image_norm", "")
            )
            if job:
                item["job_url"] = f"{run_url}/job/{job['job_id']}"
                # job 状态/结论用于前端区分「已执行但失败」与「尚未执行」
                item["job_status"] = job.get("status", "")
                item["job_conclusion"] = job.get("conclusion", "")
            elif jobs_for_run is not None:
                # 该 run 的 job 列表已抓取到但未匹配到本用例 → 该 run 未执行此用例
                item["job_status"] = "no_job"

    # per-case 结果：聚合 suite job 的结论是 suite 级，不能代表单个用例。
    # 后台线程下载 suite job 日志，解析 JSON 行得到每个用例的真实通过/失败
    # （func_status: pass/fail/running）以及真实执行该用例的 job_id。
    # 并行分区 job（同名多个，如 4 个 nightly-acc-2-npu-a3）无法靠 job 名区分
    # 用例归属，必须以日志为准覆盖 suite 聚合匹配的结果。
    func_log_cache = fetch_func_logs_for_items(items)
    for item in items:
        placeholder = bool(item.get("placeholder"))
        # 占位行不继承 job 级结论（见上方），但允许从与本行镜像一致的
        # suite 变体日志继承 per-case 状态：用例实际执行失败（如 eval 崩溃
        # 未产出指标）时无真实数据行，只剩占位行，若完全跳过会把「失败」
        # 误显示为「未执行」。镜像安全由下方候选列表只取主变体保证。
        run_id = str(item.get("run_id", "") or "")
        run_url = item.get("run_url", "")
        if not run_id or not run_url:
            continue
        repo = _web_base_to_repo(run_url)
        if not repo:
            continue
        yaml_name = str(item.get("yaml_name", "") or "")
        base = re.sub(r"^test_npu_", "", yaml_name)
        is_function = item.get("case_type") == "function"
        suite = None
        for c in (yaml_name, base, "test_npu_" + base):
            if c in case_suite_map:
                suite = case_suite_map[c]
                break
        if not suite:
            # CI 无法上传指标的用例（如 a5）：直接解析指定 suite job 的日志
            suite = JOB_LOG_METRIC_FALLBACK_SUITES.get(yaml_name)
        entry = None
        if suite:
            # 镜像感知：优先取与本行镜像一致的套件变体日志
            # （cann9.1.0 行 → -cann910 后缀变体，其余 → 原套件名）；
            # 主变体无该用例时兜底另一变体，两个变体都没抓到则走下方反查。
            # 占位行仅读唯一存在 job 的变体（见下方镜像安全逻辑）。
            suite_candidates = _suite_name_candidates(suite, item.get("image_norm", ""))
            if placeholder:
                # 占位行默认仅读本镜像变体；本镜像变体 suite job 不在本 run
                # （如 CI 切单镜像后已无 -cann910 后缀 job）而另一变体存在时
                # 切换变体。run 内只会执行单镜像的 suite job（双镜像时代的
                # run 也只含本镜像后缀变体），job 存在性校验保证不串镜像；
                # 两变体 job 都不存在时维持仅主变体，不放宽。
                jobs_ph = jobs_cache.get((repo, run_id)) or {}
                if (
                    len(suite_candidates) > 1
                    and not _suite_has_jobs(suite_candidates[0], jobs_ph)
                    and _suite_has_jobs(suite_candidates[1], jobs_ph)
                ):
                    suite_candidates = suite_candidates[::-1]
                suite_candidates = suite_candidates[:1]
            for v in suite_candidates:
                e = func_log_cache.get((repo, run_id, v, is_function))
                if e is None:
                    continue
                if entry is None:
                    entry = e
                if base in e.get("map", {}):
                    entry = e
                    break
        if entry is None:
            if placeholder:
                if suite:
                    # 已知 suite 且按上方镜像规则取完候选仍无该用例结果：
                    # 本镜像当日确实无执行证据，维持「未执行」
                    continue
                # 仅处理 nightly 用例（数据来源含 nightly，或注册表标记
                # nightly=True）；仅 fulltest 的用例不反查（保持「未执行」）。
                # source 判定不依赖注册表新鲜度（注册表滞后时 YAML 配置的
                # 用例仍可命中）；注册表不可用（None）时跳过注册表判定，
                # 避免同步失败导致 nightly 用例全部失去反查兜底。
                srcs = str(item.get("source", "") or "").split(",")
                is_nightly = "nightly" in srcs or not srcs[0]
                if not is_nightly and nightly_cases is not None:
                    is_nightly = (
                        yaml_name in nightly_cases
                        or ("test_npu_" + base) in nightly_cases
                    )
                if not is_nightly:
                    continue
            # 用例未通过注册表映射到 suite（注册表稀疏检出可能滞后于社区新增用例）：
            # 从已解析的 suite job 日志中反查该用例，避免实际已执行却显示「未执行」。
            # 占位行（注册表完全无映射的 nightly 用例）同样允许反查：map 只包含
            # 本 run 实际执行的 job 日志解析结果（run 单镜像执行），
            # `base in map` 过滤天然镜像安全。
            for (r, rid, s, f), e in func_log_cache.items():
                if (r, rid) == (repo, run_id) and base in e.get("map", {}):
                    entry = e
                    break
        if entry is None:
            continue
        pmap = entry.get("map", {})
        if base not in pmap:
            if entry.get("running"):
                # suite 仍有 job 执行中且本用例尚无结论（如 matrix 中未完成的
                # 用例）：显示执行中，等下一轮刷新拿到最终结论
                item["func_status"] = "running"
            continue
        case_info = pmap[base]
        # per-case 状态（功能与性能/精度用例均从聚合 suite job 日志解析，
        # 保证单用例状态与 GitHub 实际执行结果一致，而非套件级结论；
        # suite 部分执行中时，已完成用例按各自结论显示而非一律 running）
        item["func_status"] = "pass" if case_info.get("passed") else "fail"
        # eval 指标兜底：CI 无法上传指标的用例（如 a5）无真实数据行，仅占位行，
        # 从 suite job 日志解析的 [METRIC] 指标行补充 eval_score（不覆盖已上传指标）
        case_metrics = (entry.get("metrics") or {}).get(base)
        if case_metrics and item.get("eval_score") is None:
            # 日志里的 accuracy 可能是百分比数值（如 89.9），统一归一化到 0-1
            acc = _normalize_accuracy(case_metrics.get("accuracy"))
            if acc is not None:
                item["eval_score"] = acc
        # 性能指标兜底：multi-node mix 等 CI 不上传指标文件的用例，从 matrix
        # job 日志的 [METRIC] 行补充前端性能展示字段（不覆盖已上传的真实数据）
        if case_metrics:
            for mname, field in (
                ("ttft", "mean_ttft"),
                ("tpot", "mean_tpot"),
                ("throughput", "output_token_throughput"),
                ("e2e_latency", "mean_e2e_latency"),
            ):
                v = case_metrics.get(mname)
                if v is not None and item.get(field) is None:
                    item[field] = v
        # 覆盖 job 链接：仅当用例未被 job 名直配（matrix job）时，
        # 用日志解析出的真实 job（处理并行分区/重试同名 job 场景）。
        jobs_for_run = jobs_cache.get((repo, run_id))
        name_job = _match_job_for_case(yaml_name, jobs_for_run) if jobs_for_run else None
        if case_info.get("job_id") and (name_job is None or not item.get("job_url")):
            item["job_url"] = f"{run_url}/job/{case_info['job_id']}"
            item["job_status"] = case_info.get("status", "")
            item["job_conclusion"] = case_info.get("conclusion", "")

    # 持久化补齐/回写用例状态：避免页面首次打开或服务重启时等待后台抓取
    _apply_or_update_case_results(items)


# ============================================================
# GitHub Actions job 级链接解析
# 通过 GitHub REST API 拉取每个 run 下的 jobs 列表并按用例名匹配，
# 生成直达具体 job 的链接（actions/runs/{run_id}/job/{job_id}）。
# 需要环境变量 GH_TOKEN / GITHUB_TOKEN（认证限流 5000 次/小时）；
# 未配置或调用失败时回退到 run 级链接。
# ============================================================
JOBS_CACHE_TTL = 600  # 秒：已完成（终态）job 的缓存时长，过期后不再重复请求
JOBS_REFRESH_INTERVAL = 60  # 秒：非终态（queued/in_progress）job 的刷新间隔，用于更新执行状态
JOBS_RETRY_INTERVAL = 300  # 秒：抓取失败后的退避重试间隔，避免频繁请求耗尽 API 配额
JOBS_API_TIMEOUT = 20  # 秒
JOBS_CONCURRENCY = 4   # 后台并行抓取 jobs 的 run 数
_jobs_cache = {}       # {(repo, run_id): {case_name: {"job_id": ..., "name": ...}}}
_jobs_cache_ts = {}    # {(repo, run_id): 最近一次成功抓取时间}
_jobs_failed_ts = {}   # {(repo, run_id): 最近一次失败时间（退避用）}
_jobs_pending = set()  # 待后台抓取的 (repo, run_id)
_jobs_refresh_started = False
_jobs_fetch_logged = {}
_jobs_lock = threading.RLock()  # 保护 jobs 缓存系列变量的并发读写
_run_jobs_raw = {}     # {(repo, run_id): [job, ...]}  原始 job 列表（含重试 attempt），由 _fetch_run_jobs 填充，供功能用例日志解析使用


def _github_token():
    """读取 GitHub API token（环境变量 GH_TOKEN 或 GITHUB_TOKEN）。"""
    return os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""


def _web_base_to_repo(run_url):
    """从 run/job 链接中提取 owner/repo（如 https://github.com/sgl-project/sglang/actions/runs/... → sgl-project/sglang）。"""
    m = re.search(r"https://([^/]+)/([^/]+)/([^/]+)(?:/|$)", run_url)
    if m:
        return f"{m.group(2)}/{m.group(3)}"
    return ""


# ============================================================
# GitHub Actions 定时 runs 枚举兜底数据源
# 当某天没有任何上传文件（采集/上传异常或 CI 未产出结果）时，通过 GitHub API
# 枚举最近 workflow 的 schedule runs，生成占位日期上下文，复用后续 jobs /
# suite 日志解析展示每个用例的执行状态（通过/失败/执行中/未执行）。
# 下载 job 日志做 per-case 状态解析需要配置 GH_TOKEN / GITHUB_TOKEN。
# ============================================================
CI_RUNS_FALLBACK_ENABLED = os.environ.get("CI_RUNS_FALLBACK_ENABLED", "1") != "0"
CI_RUNS_FALLBACK_DAYS = int(os.environ.get("CI_RUNS_FALLBACK_DAYS", "7") or "7")
CI_RUNS_CACHE_TTL = 600       # 秒：runs 列表缓存时长
CI_RUNS_RETRY_INTERVAL = 300  # 秒：抓取失败后的退避重试间隔
CI_RUNS_API_TIMEOUT = 20      # 秒
_ci_runs_cache = {}           # {(repo, workflow, branch): [{"id", "head_branch", "created_at"}, ...]}
_ci_runs_cache_ts = {}
_ci_runs_failed_ts = {}
_ci_runs_lock = threading.RLock()


def _github_api_headers():
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "sglang-dashboard",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = _github_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _github_run_date_cst(created_at):
    """GitHub run 的 UTC created_at 转北京时间 YYYYMMDD（CI 输出目录按北京时间按天命名）。"""
    try:
        s = str(created_at or "").strip().replace("Z", "+00:00")
        dt = datetime.datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        cst = datetime.timezone(datetime.timedelta(hours=8))
        return dt.astimezone(cst).strftime("%Y%m%d")
    except Exception:
        return ""


def _fetch_workflow_schedule_runs(repo, workflow_file, branch="main", per_page=100):
    """拉取指定 workflow 的 schedule 触发 runs（创建时间倒序），带缓存与失败退避。"""
    key = (repo, workflow_file, branch)
    now = time.time()
    with _ci_runs_lock:
        cached = _ci_runs_cache.get(key)
        if cached is not None and now - _ci_runs_cache_ts.get(key, 0) < CI_RUNS_CACHE_TTL:
            return cached
        if now - _ci_runs_failed_ts.get(key, 0) < CI_RUNS_RETRY_INTERVAL:
            # 退避期内沿用上次成功的 runs 列表：返回空列表会让无上传数据的日期
            # （如整天 CI 失败、未产出任何指标文件）整日从看板消失
            return list(cached or [])
    params = {"event": "schedule", "per_page": str(per_page)}
    if branch:
        params["branch"] = branch
    url = (
        f"https://api.github.com/repos/{repo}/actions/workflows/"
        f"{urllib.parse.quote(workflow_file)}/runs?{urllib.parse.urlencode(params)}"
    )
    try:
        req = urllib.request.Request(url, headers=_github_api_headers())
        with urllib.request.urlopen(req, timeout=CI_RUNS_API_TIMEOUT) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        runs = []
        for r in data.get("workflow_runs", []) or []:
            rid = r.get("id")
            if rid is None:
                continue
            runs.append({
                "id": str(rid),
                "head_branch": str(r.get("head_branch", "") or ""),
                "created_at": str(r.get("created_at", "") or ""),
            })
        with _ci_runs_lock:
            _ci_runs_cache[key] = runs
            _ci_runs_cache_ts[key] = now
            _ci_runs_failed_ts.pop(key, None)
        return runs
    except Exception as e:
        with _ci_runs_lock:
            _ci_runs_failed_ts[key] = now
            stale = _ci_runs_cache.get(key)
        print(f"[ci-runs] fetch failed for {repo}/{workflow_file}: {e}")
        # 抓取失败时沿用上次成功的 runs 列表（stale-while-error），避免看板整日消失
        return list(stale or [])


def collect_ci_fallback_contexts():
    """枚举最近 CI schedule runs，返回 [{branch, date, run_id, run_workflow}, ...]。
    仅作为上传数据兜底：调用方只为缺失或无 run_id 的 (branch, date) 补上下文。
    """
    if not CI_RUNS_FALLBACK_ENABLED:
        return []
    today = datetime.date.today()
    days = max(int(CI_RUNS_FALLBACK_DAYS or 1), 1)
    cutoff = (today - datetime.timedelta(days=days - 1)).strftime("%Y%m%d")
    today_str = today.strftime("%Y%m%d")
    contexts = {}
    # nightly 优先，避免同日多 workflow 时兜底上下文被其它来源抢占
    source_names = sorted(SOURCES.keys(), key=lambda s: (0 if s == "nightly" else 1, s))
    for src_name in source_names:
        src_cfg = SOURCES.get(src_name, {})
        repo_url = src_cfg.get("repo_url", "")
        yaml_path = src_cfg.get("yaml_config", "")
        branch = str(src_cfg.get("branch", "") or "main").strip()
        if not repo_url or not yaml_path:
            continue
        repo = _web_base_to_repo(_normalize_web_url(repo_url))
        workflow_file = os.path.basename(yaml_path)
        if not repo or not workflow_file:
            continue
        for run in _fetch_workflow_schedule_runs(repo, workflow_file, branch):
            date = _github_run_date_cst(run.get("created_at"))
            if not date or date < cutoff or date > today_str:
                continue
            run_branch = run.get("head_branch") or branch
            run_id = run.get("id") or ""
            if not run_branch or not run_id:
                continue
            key = (run_branch, date)
            if key not in contexts:
                contexts[key] = {
                    "branch": run_branch,
                    "date": date,
                    "run_id": run_id,
                    "run_workflow": src_name,
                }
    return list(contexts.values())


def _fetch_run_jobs(repo, run_id):
    """调用 GitHub API 获取指定 run 的 jobs 列表，返回 {case_name: {job_id, name}}。
    调用失败（网络/限流/token 无效）时返回 None。
    """
    if not repo or not run_id:
        return None
    token = _github_token()
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "sglang-dashboard",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    result = {}
    raw_jobs = []
    # GitHub API 单页上限 100 且默认返回第一页；run 的 job 数可能超过 100
    # （大规模 nightly 全套测试），需按 page 循环抓取避免数据丢失。
    per_page = 100
    max_pages = 20  # 上限 2000 个 job，足够覆盖所有真实场景，防止异常死循环
    try:
        for page in range(1, max_pages + 1):
            url = (
                f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/jobs"
                f"?per_page={per_page}&page={page}"
            )
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=JOBS_API_TIMEOUT) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            jobs = data.get("jobs", [])
            raw_jobs.extend(jobs)
            for job in jobs:
                name = job.get("name", "")
                job_id = job.get("id")
                if not name or job_id is None:
                    continue
                # 保存 status/conclusion，用于区分「已执行但失败」与「尚未执行」
                job_info = {
                    "job_id": str(job_id),
                    "name": name,
                    "status": str(job.get("status", "") or ""),
                    "conclusion": str(job.get("conclusion", "") or ""),
                }
                for case in _extract_case_names(name):
                    result[case] = job_info
            # 本页未满 100 个说明没有下一页，提前退出
            if len(jobs) < per_page:
                break
    except Exception as e:
        key = (repo, run_id)
        if _jobs_fetch_logged.get(key) != str(e):
            _jobs_fetch_logged[key] = str(e)
            print(f"[jobs] fetch failed for {repo}/{run_id}: {e}")
        return None
    with _jobs_lock:
        _run_jobs_raw[(repo, run_id)] = raw_jobs
    return result


def _extract_case_names(job_name):
    """从 job name 中提取候选用例名（去重保序）。
    实际格式：single-node-poc (qwen3_6_35b_a3b_1p_aime26, runner, test/... / qwen3_6_35b_a3b_1p_aime26
    提取括号内第一个字段与末尾 / 后的字段，并去掉 test_npu_ 前缀。
    聚合 suite job 名形如 "nightly-1-npu-a3 / run (0)" 或
    "nightly-perf-2-npu-a3 / nightly-perf-2-npu-a3"：额外提取 " / " 前的
    suite 名作为候选 key，供 _match_job_for_case_with_suite 按 suite 匹配。
    """
    cases = []
    m = re.search(r"\(\s*([^,()]+?)\s*,", job_name)
    if m:
        c = m.group(1).strip()
        if c:
            cases.append(c)
    m = re.search(r"/\s*([^\s/()]+)\s*$", job_name)
    if m:
        c = m.group(1).strip()
        if c:
            cases.append(c)
    # 聚合 suite job：" / " 分隔的两段中，干净标识符（无括号/逗号）均提取为候选 key。
    # 实际命名变体：前后一致（nightly-perf-16-npu-a3 / nightly-perf-16-npu-a3）、
    # 尾段为 suite（nightly-acc-2-npu-a3 (part 0/3) / nightly-acc-2-npu-a3）、
    # 首段为展示名/尾段为 suite（single-node-mix-a2 / nightly-mix-1-npu-a2）。
    if " / " in job_name:
        for part in job_name.split(" / "):
            part = part.strip()
            if part and not any(ch in part for ch in "(),"):
                cases.append(part)
    result = []
    for c in cases:
        c = re.sub(r"^test_npu_", "", c)
        if c and c not in result:
            result.append(c)
    return result


def _match_job_for_case(case_key, jobs):
    """按用例名匹配 job。jobs 形如 {case_name: {job_id, name}}。
    兼容 yaml_name 带/不带 test_npu_ 前缀、带/不带 _a2/_a5 后缀。
    """
    if not jobs:
        return None
    candidates = []
    if case_key:
        candidates.append(case_key)
        if case_key.startswith("test_npu_"):
            candidates.append(case_key[len("test_npu_"):])
        else:
            candidates.append("test_npu_" + case_key)
    # 末尾 _a2/_a5 芯片标记差异容错
    for c in list(candidates):
        for suffix in ("_a2", "_a5"):
            if c.endswith(suffix):
                candidates.append(c[: -len(suffix)])
            else:
                candidates.append(c + suffix)
    for c in candidates:
        if c in jobs:
            return jobs[c]
    return None


def fetch_run_jobs_for_items(items):
    """读取 jobs 缓存；将数据中未缓存或需刷新/重试的 (repo, run_id) 提交到后台线程，不阻塞当前请求。
    返回缓存字典 {(repo, run_id): {case_name: {job_id, name}}}。
    调度规则：
      - 未缓存且距上次失败超过退避间隔 → 加入抓取队列
      - 已缓存但存在非终态 job（queued/in_progress）且超过刷新间隔 → 重新抓取以更新状态
      - 已缓存且全部为终态 → 不再重复请求（避免浪费 API 配额）
    """
    global _jobs_cache
    now = time.time()
    pairs = {}
    for item in items:
        run_id = str(item.get("run_id", "") or "")
        run_url = item.get("run_url", "")
        if not run_id or not run_url:
            continue
        repo = _web_base_to_repo(run_url)
        if repo and run_id:
            pairs[(repo, run_id)] = True
    # 加锁保护缓存的读取与任务入队，避免与后台抓取线程产生竞态
    with _jobs_lock:
        for p in pairs:
            cached = _jobs_cache.get(p)
            if cached is None:
                # 未缓存：失败退避后重试
                last_fail = _jobs_failed_ts.get(p, 0)
                if now - last_fail >= JOBS_RETRY_INTERVAL:
                    _jobs_pending.add(p)
            elif _has_incomplete_jobs(cached):
                # 存在执行中的 job：超过刷新间隔后重新抓取，保证状态更新
                # 同时尊重失败退避，避免持续失败导致高频重试
                last_ts = _jobs_cache_ts.get(p, 0)
                last_fail = _jobs_failed_ts.get(p, 0)
                if now - last_ts >= JOBS_REFRESH_INTERVAL and now - last_fail >= JOBS_RETRY_INTERVAL:
                    _jobs_pending.add(p)
            # 全部终态：保持缓存，不重复请求
    _ensure_jobs_thread()
    # 返回快照，避免外部调用方在后台线程更新缓存时遍历被修改的字典
    with _jobs_lock:
        return {k: dict(v) for k, v in _jobs_cache.items()}


def _has_incomplete_jobs(jobs):
    """判断缓存中的 jobs 是否存在非终态（queued/in_progress/waiting 等）条目。"""
    for info in jobs.values():
        status = str(info.get("status", "") or "")
        if status and status != "completed":
            return True
    return False


def _ensure_jobs_thread():
    """确保后台 jobs 刷新线程已启动（单次）。"""
    global _jobs_refresh_started
    with _jobs_lock:
        if _jobs_refresh_started:
            return
        _jobs_refresh_started = True
    t = threading.Thread(target=_jobs_refresh_worker, daemon=True)
    t.start()


def _jobs_refresh_worker():
    """后台线程：抓取待处理 (repo, run_id) 的 jobs 并写入缓存。
    并行抓取多个 run（JOBS_CONCURRENCY），避免 run 多时串行排队拖慢 job 链接/状态填充。
    记录成功/失败时间戳，供调度逻辑（刷新间隔 / 退避重试）使用。
    周期性淘汰超过 TTL 且已终态的缓存条目，防止长期运行内存无限增长。
    """
    global _jobs_cache
    while True:
        try:
            batch = []
            # 锁内取任务，锁外执行网络请求，避免长时间持锁
            with _jobs_lock:
                while _jobs_pending and len(batch) < JOBS_CONCURRENCY:
                    batch.append(_jobs_pending.pop())
            if batch:
                def _fetch_one(p):
                    return p, _fetch_run_jobs(p[0], p[1])
                if len(batch) == 1:
                    jobs = [_fetch_one(batch[0])]
                else:
                    with ThreadPoolExecutor(max_workers=len(batch)) as ex:
                        jobs = list(ex.map(_fetch_one, batch))
                with _jobs_lock:
                    for p, fetched in jobs:
                        if fetched is not None:
                            _jobs_cache[p] = fetched
                            _jobs_cache_ts[p] = time.time()
                            _jobs_failed_ts.pop(p, None)
                        else:
                            _jobs_failed_ts[p] = time.time()
            # 淘汰过期缓存：仅淘汰超过 TTL 且全部为终态（completed）的条目，
            # 避免淘汰仍在执行中、需要持续刷新的 job
            with _jobs_lock:
                now = time.time()
                stale = [
                    k for k, ts in _jobs_cache_ts.items()
                    if now - ts > JOBS_CACHE_TTL and not _has_incomplete_jobs(_jobs_cache.get(k))
                ]
                for k in stale:
                    _jobs_cache.pop(k, None)
                    _jobs_cache_ts.pop(k, None)
                    _jobs_failed_ts.pop(k, None)
                    _jobs_pending.discard(k)
        except Exception as e:
            print(f"[jobs] worker error: {e}")
        time.sleep(2)


def force_refresh_jobs():
    """启动时清空 jobs 缓存，让后台线程对当前数据重新抓取。"""
    global _jobs_cache
    with _jobs_lock:
        _jobs_cache = {}
        _jobs_cache_ts.clear()
        _jobs_failed_ts.clear()
    return _jobs_cache


# ============================================================
# 功能用例 per-case 状态：解析聚合 suite job 日志
# 聚合 suite job（如 nightly-1-npu-a3）一次运行多个功能用例，其 conclusion 是
# suite 级（一个用例失败整套失败），不能代表单个功能用例的实际结果。
# 需下载该 suite job 日志，解析 JSON 行 {"file": "...", "passed": ...}
# 得到每个功能用例的真实通过/失败。重试 job（run (N)）取最高 attempt 日志。
# ============================================================
FUNC_LOG_CACHE_TTL = 12 * 3600      # 秒：已完成 suite job 日志缓存时长（终态日志不变）
FUNC_LOG_REFRESH_INTERVAL = 120     # 秒：suite job 仍在执行中时的刷新间隔
FUNC_LOG_RETRY_INTERVAL = 600       # 秒：日志下载失败后的退避重试间隔
FUNC_LOG_API_TIMEOUT = 90           # 秒：日志下载超时（日志较大）
FUNC_LOG_CONCURRENCY = 4            # 后台并行抓取的 suite 数（日志下载走对象存储重定向，不占 GitHub API 配额）
FUNC_LOG_MAX_DAYS = 7               # 只解析最近 N 天日期的 job 日志（与前端默认历史天数窗口一致），超出范围不再下载解析

# CI 环境无法上传指标到平台的用例（如 a5 机器无外网访问）：
# 直接解析其 suite job 日志（[METRIC] 行 + per-case JSON 行）得到执行结果。
# {yaml_name: suite job 名}；注册表 case_suite_map 命中时优先用注册表。
JOB_LOG_METRIC_FALLBACK_SUITES = {
    "test_npu_deepseek_v4_flash_fp8_4p_gpqa_a5": "nightly-acc-4-npu-a5",
    # multi-node mix 用例：CI 不产出 bench_serving_metrics.txt（aisbench 工具链），
    # 平台直接解析 matrix job（"multi-node-mix-poc (case, ...)"，一个 job 对应一个
    # 用例）的 GitHub 日志得到执行结果与性能指标
    "test_npu_kimi_k3_w4a8_32p_mix_in128k_out1_prefill": "multi-node-mix-poc",
    "test_npu_kimi_k3_w4a8_32p_mix_in128k_out1k_decode_prefix": "multi-node-mix-poc",
    "test_npu_deepseek_v4_pro_w4a8_16p_in128k_out1k_prefix90_20ms": "multi-node-mix-poc",
    # multi-node poc 用例（1p1d/2p2d 大模型精度与性能，同样仅以 matrix job 形式存在）
    "test_npu_deepseek_v4_flash_0731_w8a8_1p1d_16p_gpqa": "multi-node-poc",
    "test_npu_deepseek_v4_flash_w8a8_1p1d_16p_in128k_out1k_prefix90_20ms": "multi-node-poc",
    "test_npu_deepseek_v4_pro_0813_w4a8_1p1d_32p_gpqa": "multi-node-poc",
    "test_npu_glm_5_3_w8a8_1p1d_32p_dcp_gpqa": "multi-node-poc",
    "test_npu_glm_5_3_w8a8_1p1d_32p_pcp_gpqa": "multi-node-poc",
    "test_npu_glm_5_3_w8a8_1p1d_32p_in128k_out1k_prefix90_20ms": "multi-node-poc",
    # deepseek_v4 off_cp/off_dspark 变体（dspark/dp/cp 存在冲突，CI 暂停基础版、改跑 off 变体）
    "test_npu_deepseek_v4_flash_0731_w8a8_1p1d_16p_gpqa_off_cp": "multi-node-poc",
    "test_npu_deepseek_v4_flash_0731_w8a8_1p1d_16p_gpqa_off_dspark": "multi-node-poc",
    "test_npu_deepseek_v4_flash_w8a8_1p1d_16p_in128k_out1k_prefix90_20ms_off_cp": "multi-node-poc",
    "test_npu_deepseek_v4_pro_0813_w4a8_1p1d_32p_gpqa_off_cp": "multi-node-poc",
    "test_npu_deepseek_v4_pro_0813_w4a8_1p1d_32p_gpqa_off_dspark": "multi-node-poc",
}

_func_log_cache = {}       # {(repo, run_id, suite, is_function): {"map": {case: {...}}, "metrics": {case: {metric: value}}}}，缺失=日志中未找到该用例
_func_log_running = {}     # {(repo, run_id, suite, is_function): bool}  该 suite 是否有 job 仍在执行中
_func_log_ts = {}          # {(repo, run_id, suite, is_function): 最近成功抓取时间}
_func_log_failed_ts = {}   # {(repo, run_id, suite, is_function): 最近失败时间（退避用）}
_func_log_pending = set()  # 待后台抓取的 (repo, run_id, suite, is_function)
_func_log_started = False
_func_log_lock = threading.RLock()  # 保护 func-log 缓存系列变量的并发读写


class _NoAuthRedirect(urllib.request.HTTPRedirectHandler):
    """GitHub 日志下载会 302 重定向到带签名的对象存储 URL，
    重定向时需剥离 Authorization 头，否则签名 URL 校验失败返回 401。"""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        newreq = super().redirect_request(req, fp, code, msg, headers, newurl)
        if newreq is not None:
            newreq.headers.pop("Authorization", None)
        return newreq


def _download_job_log(repo, job_id):
    """下载 GitHub Actions job 日志文本；失败返回 None。"""
    if not repo or not job_id:
        return None
    token = _github_token()
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "sglang-dashboard",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    url = f"https://api.github.com/repos/{repo}/actions/jobs/{job_id}/logs"
    try:
        req = urllib.request.Request(url, headers=headers)
        opener = urllib.request.build_opener(_NoAuthRedirect())
        with opener.open(req, timeout=FUNC_LOG_API_TIMEOUT) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"[func-log] download failed {repo}/{job_id}: {e}")
        return None


def _parse_func_log(log_text):
    """从 job 日志解析 per-case 结果：{"file": "...", "passed": ...} 行 → {case_name: passed}。"""
    result = {}
    if not log_text:
        return result
    for line in log_text.splitlines():
        ln = re.sub(r"^.*?Z ", "", line).strip()
        if ln.startswith('{"file"') and '"passed"' in ln and '"elapsed"' in ln:
            try:
                obj = json.loads(ln)
                fname = obj.get("file", "")
                base = os.path.basename(fname).replace(".py", "")
                c = re.sub(r"^test_npu_", "", base)
                if c:
                    result[c] = bool(obj.get("passed"))
            except Exception:
                pass
    return result


def _norm_case_token(s):
    """用例名/类名归一化：去非字母数字、去 test_npu_/TestNPU 前缀，用于模糊匹配。"""
    n = re.sub(r"[^a-z0-9]", "", (s or "").lower())
    if n.startswith("testnpu"):
        n = n[len("testnpu"):]
    return n


def _normalize_accuracy(v):
    """精度归一化到 0-1：兼容日志里直接输出百分比数值（如 53、89.9）的情况。"""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    if v > 1.0:
        v /= 100.0
    return v if 0.0 <= v <= 1.0 else None


def _parse_job_log_metrics(log_text, case_map):
    """从 job 日志解析 [METRIC] 行，归属到用例。

    行格式：[METRIC] accuracy=0.859 labels={"test_case": "TestNPUXxxYyy", "type": "accuracy"}
    归属规则（a5 等 CI 无法上传指标的用例，直接从 suite job 日志取指标）：
      1) labels.test_case 类名与 per-case 用例名做归一化前缀匹配
         （类名 TestNPUDeepSeekV4FlashFP84PGPQA ↔ 用例 deepseek_v4_flash_fp8_4p_gpqa_a5，
         芯片后缀 _a5 不出现在类名中，前缀匹配容掉）；
      2) 日志中仅一个用例时直接归属。
    返回 {case_name: {metric_name: value}}。
    """
    result = {}
    if not log_text or not case_map:
        return result
    case_norms = {_norm_case_token(c): c for c in case_map}
    for line in log_text.splitlines():
        m = re.search(r"\[METRIC\]\s*(\w+)=(-?[\d.]+(?:[eE][-+]?\d+)?)", line)
        if not m:
            continue
        name, val = m.group(1), float(m.group(2))
        target = None
        lm = re.search(r'"test_case":\s*"([^"]+)"', line)
        if lm:
            cn = _norm_case_token(lm.group(1))
            if len(cn) >= 8:
                for n, c in case_norms.items():
                    if n.startswith(cn) or cn.startswith(n):
                        target = c
                        break
        if target is None and len(case_map) == 1:
            target = next(iter(case_map))
        if target:
            # 后写覆盖：用例内 @retry 重跑时日志会有多组 [METRIC] 行，
            # 最终（决定 job 结论）attempt 的指标在日志中靠后，应取后者
            result.setdefault(target, {})[name] = val
    return result


def _attempt_of(job_name):
    """从聚合 job 名提取重试序号："nightly-1-npu-a3 / run (2)" → 2；无重试 → 0。"""
    m = re.search(r"/ run\s*\(\s*(\d+)\s*\)", job_name or "")
    return int(m.group(1)) if m else 0


def _ensure_func_log_thread():
    global _func_log_started
    with _func_log_lock:
        if _func_log_started:
            return
        _func_log_started = True
    t = threading.Thread(target=_func_log_worker, daemon=True)
    t.start()


def _func_log_worker():
    """后台线程：抓取待处理 (repo, run_id, suite) 的 per-case 日志结果并写入缓存。
    并行抓取多个 suite（FUNC_LOG_CONCURRENCY），避免慢网下一个 suite 一个 suite
    串行下载日志导致功能用例 per-case 状态填充过慢。
    周期性淘汰超过 TTL 且已终态（无运行中 job）的缓存条目。
    """
    while True:
        try:
            batch = []
            with _func_log_lock:
                while _func_log_pending and len(batch) < FUNC_LOG_CONCURRENCY:
                    batch.append(_func_log_pending.pop())
            if batch:
                if len(batch) == 1:
                    _fetch_func_log(batch[0])
                else:
                    with ThreadPoolExecutor(max_workers=len(batch)) as ex:
                        list(ex.map(_fetch_func_log, batch))
            with _func_log_lock:
                now = time.time()
                stale = [
                    k for k, ts in _func_log_ts.items()
                    if now - ts > FUNC_LOG_CACHE_TTL and not _func_log_running.get(k)
                ]
                for k in stale:
                    _func_log_cache.pop(k, None)
                    _func_log_running.pop(k, None)
                    _func_log_ts.pop(k, None)
                    _func_log_failed_ts.pop(k, None)
                    _func_log_pending.discard(k)
        except Exception as e:
            print(f"[func-log] worker error: {e}")
        time.sleep(2)


def _fetch_func_log(key):
    """抓取一个 (repo, run_id, suite, is_function) 的 per-case 日志结果写入缓存。
    取该 run 原始 job 列表中匹配该 suite 的全部 job（含重试与并行分区），
    任一 job 仍在执行中则标记 running（稍后刷新）；否则按 attempt 从高到低
    下载已完成 job 的日志解析 per-case 状态与真实 job_id。
    无论功能/性能/精度套件均下载日志解析 per-case 结果，保证单用例状态
    与 GitHub 实际执行结果一致（套件级 job 结论只能代表整个 suite）。
    """
    repo, run_id, suite, is_function = key
    with _jobs_lock:
        raw = list(_run_jobs_raw.get((repo, run_id), []))
    if not raw:
        # 原始 job 列表未缓存：先抓取一次 jobs（同时填充 _run_jobs_raw）
        _fetch_run_jobs(repo, run_id)
        with _jobs_lock:
            raw = list(_run_jobs_raw.get((repo, run_id), []))
        if not raw:
            with _func_log_lock:
                _func_log_failed_ts[key] = time.time()
            return
    matches = []
    for j in raw:
        name = str(j.get("name", "") or "")
        if name == suite or name.startswith(suite + " /") or name.startswith(suite + "/"):
            matches.append((_attempt_of(name), j))
        elif name.startswith(suite + " (") and re.search(r"\(\s*[^,()]+?,", name):
            # matrix job（job 名形如 "suite (case, ...)"，一个 job 对应一个用例，
            # 如 multi-node-mix-poc）：用 run_attempt 排序，重跑取最高 attempt。
            # 要求 " (case," 逗号形式，与聚合 suite 的 "(part 0/3)" 分区名区分。
            try:
                ra = int(j.get("run_attempt") or 1)
            except (TypeError, ValueError):
                ra = 1
            matches.append((ra, j))
    if not matches:
        # 该 run 未执行此 suite → 该 suite 全部用例无结果
        with _func_log_lock:
            _func_log_cache[key] = {"map": {}, "metrics": {}}
            _func_log_running[key] = False
            _func_log_ts[key] = time.time()
        return
    has_running = any(str(j.get("status", "") or "") != "completed" for _, j in matches)
    with _func_log_lock:
        _func_log_running[key] = has_running
        _func_log_ts[key] = time.time()
    # 有执行中的 job 时仍继续解析已完成 job 的结果（matrix suite 部分用例
    # 已完成时应及时展示），running 标记由调度按刷新间隔重抓；执行中的
    # 用例无结论、不入 map，enrichment 按 running 显示。
    # 合并所有已完成 attempt 的 per-case 结果：重试 job（run (N)）与并行分区
    # 可能运行不同的用例子集，需解析全部日志补齐缺口。
    # 同一用例多个 attempt 都有结果时，高 attempt（最终状态）优先。
    # 并行下载同一套件的多个 job 日志，避免服务器到 GitHub 慢网下串行排队
    # 拖慢整个套件的 per-case 状态填充（一个套件含并行分区/重试多个 job）。
    completed_jobs = [j for _, j in sorted(matches, key=lambda x: x[0], reverse=True)
                      if str(j.get("status", "") or "") == "completed"]
    # 并行下载同一套件的多个 job 日志（服务器到 GitHub 慢网下可显著缩短
    # 单个套件的填充耗时；下载量小，用线程池并发安全）。
    logs = {}

    def _dl(j):
        return j, _download_job_log(repo, j.get("id"))

    if len(completed_jobs) > 1:
        with ThreadPoolExecutor(max_workers=min(4, len(completed_jobs))) as ex:
            for j, log_text in ex.map(_dl, completed_jobs):
                logs[str(j.get("id"))] = log_text
    else:
        for j, log_text in map(_dl, completed_jobs):
            logs[str(j.get("id"))] = log_text

    merged = {}
    merged_metrics = {}
    for j in completed_jobs:
        log_text = logs.get(str(j.get("id")))
        if log_text is None:
            continue
        case_map = _parse_func_log(log_text)
        if not case_map:
            # multi-node matrix job 日志无 per-case JSON 行：一个 job 对应一个
            # 用例，per-case 结果 = 该 job 的最终结论（重跑时高 attempt 排前、
            # 先占坑，保证最终状态优先）
            jname = str(j.get("name", "") or "")
            mm = re.search(r"\(\s*([^,()]+?)\s*,", jname) if jname.startswith(suite + " (") else None
            if mm:
                case_map = {
                    mm.group(1).strip():
                        str(j.get("conclusion", "") or "").lower() == "success"
                }
        for c, passed in case_map.items():
            if c not in merged:
                merged[c] = {
                    "passed": passed,
                    "job_id": str(j.get("id")),
                    "status": str(j.get("status", "") or ""),
                    "conclusion": str(j.get("conclusion", "") or ""),
                }
        # [METRIC] 指标行（CI 无法上传指标的用例，从 job 日志直接取 eval 结果）
        for c, mvals in _parse_job_log_metrics(log_text, case_map).items():
            if c not in merged_metrics:
                merged_metrics[c] = mvals
    if merged:
        with _func_log_lock:
            _func_log_cache[key] = {"map": merged, "metrics": merged_metrics}
            _func_log_ts[key] = time.time()
            _func_log_failed_ts.pop(key, None)
        return
    with _func_log_lock:
        if has_running:
            # 无已完成用例结果但 suite 仍在执行：缓存空 map 保留 running 标记，
            # 让行状态显示「执行中」而非回退为解析失败
            _func_log_cache[key] = {"map": {}, "metrics": {}}
        else:
            _func_log_failed_ts[key] = time.time()


def fetch_func_logs_for_items(items):
    """调度聚合 suite job 日志抓取（后台线程，不阻塞请求），返回缓存快照。
    返回 {(repo, run_id, suite, is_function): {"map": {case: {passed, job_id, ...}}, "running": bool}}。
    调度范围：
      - 功能用例：始终调度（用于 func_status per-case 状态）
      - 非功能用例：也调度，由后台线程下载该 suite job 日志解析 per-case 真实
        通过/失败与所在 job，保证性能/精度单用例状态与 GitHub 实际执行结果一致。
      - 仅处理最近 FUNC_LOG_MAX_DAYS 天日期的条目：更早的历史 run 日志不再
        下载解析（与前端历史天数窗口一致，避免大量归档日志拖慢填充）。
    调度规则：
      - 未缓存且距上次失败超过退避间隔 → 加入抓取队列
      - 已缓存但 suite job 仍在执行中且超过刷新间隔 → 重新抓取
      - 已缓存且已终态 → 不再重复请求
    """
    now = time.time()
    # 与前端 getDateCutoff 口径一致：最近 N 天 = 今天往前推 (N-1) 天（如 7 天 = 今天+前6天）
    cutoff = (datetime.date.today() - datetime.timedelta(days=FUNC_LOG_MAX_DAYS - 1)).strftime("%Y%m%d")
    pairs = {}
    case_suite_map = get_case_suite_map()
    for item in items:
        d = str(item.get("date", "") or "")
        if d and d < cutoff:
            continue
        run_id = str(item.get("run_id", "") or "")
        run_url = item.get("run_url", "")
        if not run_id or not run_url:
            continue
        repo = _web_base_to_repo(run_url)
        if not repo:
            continue
        is_function = item.get("case_type") == "function"
        yaml_name = str(item.get("yaml_name", "") or "")
        base = re.sub(r"^test_npu_", "", yaml_name)
        suite = None
        for c in (yaml_name, base, "test_npu_" + base):
            if c in case_suite_map:
                suite = case_suite_map[c]
                break
        if not suite:
            # CI 无法上传指标的用例（如 a5）：直接解析指定 suite job 的日志
            suite = JOB_LOG_METRIC_FALLBACK_SUITES.get(yaml_name)
        if not suite:
            continue
        # cann9.1.0 镜像的 suite job 名带 -cann910 后缀（如 nightly-acc-16-npu-a3-cann910），
        # 两个变体都调度抓取：run 中不存在的变体在 _fetch_func_log 中短路
        # （无匹配 job，直接缓存空结果，不下载日志），保证 cann9.1.0 行的
        # per-case 状态与 cann9.0.0 行分开解析、互不混淆
        pairs[(repo, run_id, suite, is_function)] = True
        pairs[(repo, run_id, suite + IMAGE_CANN910_SUITE_SUFFIX, is_function)] = True
    with _func_log_lock:
        for k in pairs:
            cached = _func_log_cache.get(k)
            if cached is not None:
                if _func_log_running.get(k) and now - _func_log_ts.get(k, 0) >= FUNC_LOG_REFRESH_INTERVAL:
                    _func_log_pending.add(k)
                continue
            last_fail = _func_log_failed_ts.get(k, 0)
            if now - last_fail >= FUNC_LOG_RETRY_INTERVAL:
                _func_log_pending.add(k)
    _ensure_func_log_thread()
    with _func_log_lock:
        return {
            k: {
                "map": dict(v.get("map", {})),
                "metrics": dict(v.get("metrics", {})),
                "running": bool(_func_log_running.get(k, False)),
            }
            for k, v in _func_log_cache.items()
        }


_nnodes_cache = {}
_nnodes_lock = threading.RLock()  # 保护 nnodes 缓存


def _get_nnodes_from_script(yaml_name):
    """Read the test script for a given yaml_name and return the nnodes value.
    Returns 1 if not found or not configured."""
    with _nnodes_lock:
        if yaml_name in _nnodes_cache:
            return _nnodes_cache[yaml_name]
    # yaml_name 可能带/不带 test_npu_ 前缀（配置键已统一为脚本文件名），
    # 构建脚本路径前先去除前缀，避免双重前缀。
    base = re.sub(r"^test_npu_", "", yaml_name)
    test_file = "test_npu_" + base + ".py"
    for test_scripts_root in TEST_SCRIPTS_ROOTS:
        for root, _, files in os.walk(test_scripts_root):
            if test_file in files:
                filepath = os.path.join(root, test_file)
                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        content = f.read()
                    # 兼容实际脚本的多种写法："--nnodes",\n"1" / --nnodes 1 / --nnodes=1 /
                    # --nnodes\n1（旧正则 `--nnodes\s*\n\s*(\d+)` 无法匹配带引号/逗号的格式）
                    nnodes_vals = []
                    for m in re.finditer(r"--nnodes[^\d]*?(\d+)", content):
                        nnodes_vals.append(int(m.group(1)))
                    if nnodes_vals:
                        # 取最小 nnodes：任一阶段为单节点即按单机处理（PD 分离常见 prefill 单节点）
                        val = min(nnodes_vals)
                    else:
                        val = 1  # Not configured, default to 1
                    with _nnodes_lock:
                        _nnodes_cache[yaml_name] = val
                    return val
                except Exception:
                    pass
                break
    with _nnodes_lock:
        _nnodes_cache[yaml_name] = 1
    return 1

def compute_topology_info(yaml_name):
    """Compute topology, card count, and sequence length from yaml_name.
    Returns (topology, card_count, seq_length) tuple."""
    # 组网: check PD分离 first
    pd_match = re.search(r'_(\d+p\d+d)', yaml_name)
    if pd_match:
        topology = f"PD分离/{pd_match.group(1)}"
    else:
        nnodes = _get_nnodes_from_script(yaml_name)
        topology = "单机混部" if nnodes <= 1 else "多机混部"

    # 卡数: extract xxp from parallelism section (skip xpxd PD patterns)
    card_count = ""
    p_match = re.search(r'_(\d+p\d*d?(?:_\d+p)?)(?=_|$)', yaml_name)
    if p_match:
        parallelism = p_match.group(1)
        total = 0
        for part in parallelism.split('_'):
            # Skip PD separation patterns like 1p1d, 2p1d
            if re.search(r'\d+p\d+d', part):
                continue
            n = re.search(r'(\d+)p', part)
            if n:
                total += int(n.group(1))
        if total > 0:
            card_count = f"{total}卡"

    # 序列长度: extract in/out
    # 多模态用例（如 in1024x1024、in1080p）不显示序列长度，返回空 → 前端显示 "--"
    seq_length = ""
    multimodal = bool(re.search(r'1024x1024|1080p', yaml_name))
    if not multimodal:
        in_match = re.search(r'_in(\d+k?\d*)', yaml_name)
        out_match = re.search(r'_out(\d+k?\d*)', yaml_name)
        if in_match and out_match:
            seq_length = f"in{in_match.group(1)}_out{out_match.group(1)}"
        elif in_match:
            seq_length = f"in{in_match.group(1)}"
        elif out_match:
            seq_length = f"out{out_match.group(1)}"

    return topology, card_count, seq_length

# ============================================================
# 前端页面模板（自包含部署：不再内嵌 HTML/CSS/JS，改从独立模板文件读取）
# dashboard.html 独立成文件后，前端代码可获得编辑器语法高亮、lint 与
# 单元测试支持；模板中的 __CHART_JS_SRC__ / __XLSX_SRC__ 占位符在
# do_GET 中替换为实际资源地址（本地 static/ 优先，缺失回退 CDN）。
# ============================================================
TEMPLATE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
_dashboard_html_cache = None  # 模板文件内容缓存（进程内只读一次，与原先模块级常量行为一致）


def _load_dashboard_html():
    """读取前端模板文件并缓存，避免每请求磁盘 I/O。

    模板文件缺失时打印错误并返回 None，由调用方（do_GET）返回 503 明确提示，
    而不是静默 500。
    """
    global _dashboard_html_cache
    if _dashboard_html_cache is not None:
        return _dashboard_html_cache
    template_path = os.path.join(TEMPLATE_DIR, "dashboard.html")
    try:
        with open(template_path, "r", encoding="utf-8") as f:
            _dashboard_html_cache = f.read()
    except FileNotFoundError:
        print(f"[web] 前端模板文件缺失: {template_path}")
        return None
    return _dashboard_html_cache


def normalize_image_label(raw_image, yaml_name=""):
    """将 CI 目录携带的原始镜像标签归一化为标准镜像版本（与前端 fmtImage 规则一致）。

    例：main-cann9.0.0-a3 → a3-cann9.0.0；cann9.1.0-a3-nightly → a3-cann9.1.0；xxx-a5 → a5
    历史数据无镜像标签（raw_image 为空）时按优先级兜底：
      1) 用例名末尾芯片后缀（_a5/_a2）推断；
      2) 默认 a3-cann9.0.0。
    """
    if raw_image:
        m = re.search(r"a(?:2|3|5)(?=[_-]|$)", raw_image, re.IGNORECASE)
        chip = m.group(0).lower() if m else ""
        m = re.search(r"cann[\d.]+", raw_image, re.IGNORECASE)
        cann = m.group(0).lower() if m else ""
        if chip and cann:
            return f"{chip}-{cann}"
        return chip or cann or raw_image
    name = yaml_name or ""
    m = re.search(r"_(a2|a5)$", name, re.IGNORECASE)
    if m:
        return m.group(1).lower()
    return DEFAULT_IMAGE_VERSION


def _default_images_for(yaml_name):
    """未配置 images 时的默认允许镜像列表。

    与历史空 image 行的归一化兜底规则保持一致：用例名末尾芯片后缀
    （_a5/_a2）推断对应镜像，否则默认 a3-cann9.1.0（DEFAULT_CASE_IMAGE），
    避免 _a5 等芯片用例被默认允许集误过滤。
    """
    m = re.search(r"_(a2|a5)$", yaml_name or "", re.IGNORECASE)
    if m:
        return [m.group(1).lower()]
    return [DEFAULT_CASE_IMAGE]


def _parse_config_images(raw_images, yaml_name):
    """解析配置文件中的 images 字段，返回归一化镜像版本列表。

    未配置 → 按用例名后缀推断（_a5/_a2），否则默认 [a3-cann9.1.0]；
    非法值告警并忽略；全部非法时回退默认。
    """
    if raw_images is None:
        return _default_images_for(yaml_name)
    if isinstance(raw_images, str):
        raw_images = [raw_images]
    if not isinstance(raw_images, list):
        print(f"[testcases-config] Warning: {yaml_name} 的 images 字段格式异常（应为列表），忽略")
        return _default_images_for(yaml_name)
    result = []
    for img in raw_images:
        norm = normalize_image_label(str(img).strip())
        if norm in VALID_IMAGE_VERSIONS:
            if norm not in result:
                result.append(norm)
        else:
            print(f"[testcases-config] Warning: {yaml_name} 配置了非法镜像版本 {img!r}，忽略")
    return result or _default_images_for(yaml_name)


def _case_images(case_info, yaml_name=""):
    """获取用例允许的镜像版本列表（配置缺失时按用例名后缀/默认值兜底）。"""
    images = (case_info or {}).get("images")
    if images:
        return images
    return _default_images_for(yaml_name)


def parse_yaml_test_name(name):
    """Convert a YAML test config name to dashboard labels using parse_filename.
    Example: qwen3_6_35b_a3b_2p_in984k_out1k -> {model, parallelism, input_len, output_len, ...}
    """
    # Strip test_npu_ prefix if present
    if name.startswith("test_npu_"):
        name = name[len("test_npu_"):]
    # Strip chip marker suffix (A2/A5 chip)
    name = re.sub(r"_(a2|a5)$", "", name)
    # Use parse_filename by feeding it as if it were a filename
    labels = parse_filename("test_npu_" + name + ".txt")
    return labels


def build_test_case_id(labels):
    """Build a dashboard test case ID from labels dict."""
    parts = [
        labels.get("model", ""),
        labels.get("quantization", ""),
        labels.get("parallelism", ""),
        labels.get("input_len", ""),
        labels.get("output_len", ""),
        labels.get("request_rate", ""),
        labels.get("dataset", ""),
        labels.get("prefix", ""),
    ]
    return "|".join(p for p in parts if p)


def filename_to_yaml_name(filename):
    """Convert a benchmark/test filename to YAML test case name.
    e.g., 'test_npu_qwen3_6_35b_a3b_2p_in984k_out1k.txt' -> 'qwen3_6_35b_a3b_2p_in984k_out1k'
          'test_npu_qwen3_32b_w8a8_2p_in3k5_out1k5_50ms_a2.txt' -> 'qwen3_32b_w8a8_2p_in3k5_out1k5_50ms_a2'
          'test_npu_qwen3_32b_w8a8_2p_in3k5_out1k5_50ms__20260726.txt' -> 'qwen3_32b_w8a8_2p_in3k5_out1k5_50ms'
    """
    name = filename
    # Strip __YYYYmmdd source date suffix (added by collect_metrics.sh)
    name = re.sub(r"__\d{8}", "", name)
    # Strip -HHMMSS CI timestamp suffix (from CI directory naming)
    name = re.sub(r"-\d{6}(?=_.*|\.)", "", name)
    if name.endswith(".txt"):
        name = name[:-4]
    if name.startswith("test_npu_"):
        name = name[len("test_npu_"):]
    return name


def _is_nightly_registered(content):
    """判断测试脚本是否通过 register_npu_ci(nightly=True) 注册到 nightly 流水线。
    通过括号配对提取每个 register_npu_ci(...) 调用的参数块后匹配 nightly=True。
    """
    for m in re.finditer(r"register_npu_ci\s*\(", content):
        depth = 0
        start = m.end() - 1
        end = start
        for i in range(start, len(content)):
            if content[i] == "(":
                depth += 1
            elif content[i] == ")":
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
        args_block = content[m.end() - 1:end]
        if re.search(r"nightly\s*=\s*True", args_block):
            return True
    return False


def _nightly_suite_of(content):
    """返回 content 中 register_npu_ci(nightly=True) 注册对应的 suite 值。

    仅统计 nightly=True 的注册调用；同一脚本可能注册到多个 suite，
    优先返回以 nightly- 开头的 suite（与 _build_suite_maps_from_registry 的
    聚合 job 命名规则一致）；无 nightly 注册或无 suite 时返回空字符串。
    """
    suite = ""
    for m in re.finditer(r"register_npu_ci\s*\(", content):
        depth = 0
        start = m.end() - 1
        end = start
        for i in range(start, len(content)):
            if content[i] == "(":
                depth += 1
            elif content[i] == ")":
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
        args_block = content[m.end() - 1:end]
        if not re.search(r"nightly\s*=\s*True", args_block):
            continue
        suite_match = re.search(
            r"suite\s*=\s*([\"']?)(.*?)\1\s*(,|$)", args_block
        )
        if suite_match and suite_match.group(2).strip():
            s = suite_match.group(2).strip()
            if s.startswith("nightly-"):
                return s
            if not suite:
                suite = s
    return suite


# 功能用例仅接受的标准聚合 suite 模式（nightly-<n>-npu-a3 / nightly-acc-* /
# nightly-perf-* / full-*）；非标准 suite（如 test_npu_api 的 nightly-npu-a3-merged）
# 对应的聚合 job 无逐用例执行证据，属于无实际用例的注册器，需排除显示。
_STANDARD_NPU_SUITE_RE = re.compile(
    r"^(?:nightly-\d+-npu-a\d|nightly-acc-\d+-npu-a\d|nightly-perf-\d+-npu-a\d|full-\d+-npu-a\d)$"
)


def _is_standard_suite(suite):
    """判断 suite 是否为标准聚合 suite，返回 bool。"""
    return bool(suite and _STANDARD_NPU_SUITE_RE.match(suite))


def _nightly_registration_blocks(content):
    """提取 content 中所有 register_npu_ci(nightly=True) 调用的参数块列表。"""
    blocks = []
    for m in re.finditer(r"register_npu_ci\s*\(", content):
        depth = 0
        start = m.end() - 1
        end = start
        for i in range(start, len(content)):
            if content[i] == "(":
                depth += 1
            elif content[i] == ")":
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
        args_block = content[m.end() - 1:end]
        if re.search(r"nightly\s*=\s*True", args_block):
            blocks.append(args_block)
    return blocks


def _disabled_is_set(args_block):
    """判断 register_npu_ci 参数块是否设置了 disabled（非空值即视为禁用）。"""
    m = re.search(r"disabled\s*=\s*([\"']?)(.*?)\1\s*(?:,|\))", args_block)
    if not m:
        return False
    v = m.group(2).strip()
    return v.lower() not in ("", "none", "false", "0")


def _card_count_from_name(yaml_name):
    """从用例名提取总卡数（与 compute_topology_info 的卡数逻辑一致，跳过 PD 模式）。
    无法识别时返回 0。"""
    p_match = re.search(r'_(\d+p\d*d?(?:_\d+p)?)(?=_|$)', yaml_name)
    if not p_match:
        return 0
    parallelism = p_match.group(1)
    total = 0
    for part in parallelism.split('_'):
        if re.search(r'\d+p\d+d', part):
            continue
        n = re.search(r'(\d+)p', part)
        if n:
            total += int(n.group(1))
    return total


def _is_disabled_single_node(content, case_name):
    """判断用例是否为「已禁用且单机」的注册器用例。

    单机用例只能通过注册器（register_npu_ci(nightly=True)）执行；其注册器一旦
    开启 disabled 即不会在 nightly 流水线运行，应排除。多机 disabled 用例仍会通过
    nightly-test-npu.yml 的 test_config 执行，需保留（只排除单机 disabled 用例）。
    """
    blocks = _nightly_registration_blocks(content)
    if not blocks:
        return False
    # 存在任一未禁用的 nightly 注册 → 用例仍会执行，不排除
    if any(not _disabled_is_set(b) for b in blocks):
        return False
    return _card_count_from_name(case_name) <= 8


def _collect_registry_expected_test_cases():
    """扫描各 source 仓库的 test/registered/npu 目录，
    收集 register_npu_ci(nightly=True) 注册的 nightly 单机用例。

    新测试框架下，单机用例通过注册器注册到 nightly 流水线（不再全部写在
    nightly-test-npu.yml 的 test_config 中）；多机用例仍在 YAML 中单独配置
    （由 collect_expected_test_cases 的 YAML 解析负责）。

    用例类型按所在子目录区分：accuracy/performance 目录 → accuracy/performance；
    其余目录（basic_function/llm_models/interface/embedding_models/rerank_models/
    reward_models/vlm_models 等功能用例）及根级散文件 → function。

    功能用例仅从 nightly 来源收集：功能用例是 nightly 流水线由注册器创建运行的，
    fulltest 来源仓虽也含同名功能用例文件，但不在 nightly 流水线执行，纳入平台
    列表会形成永远无执行结果的噪音用例；accuracy/performance 仍收集全部来源
    （与既有行为一致）。

    返回 {yaml_name: {"labels": ..., "source": ..., "yaml_name": ..., "type": ...}}，
    其中 type 根据所在子目录取 accuracy/performance/function。
    """
    # 子目录 → 用例类型；不在映射中的目录及根级文件一律视为功能用例（function）
    type_map = {
        "accuracy": "accuracy",
        "performance": "performance",
    }
    # 功能用例仅收集 nightly 来源（见函数 docstring 说明）
    function_only_sources = {"nightly"}
    found = {}
    # 扫描根目录：npu 子树按一级子目录判断类型；unit/accuracy 子树仅出现在
    # nightly 来源（社区 main），其用例同样可注册到 NPU nightly suite
    # （如 nightly-1 的 unit 功能用例、nightly-acc-4-npu-a5 的 accuracy/models 用例）
    scan_roots = [
        ("npu", None),        # None = 按一级子目录 accuracy/performance 判断，其余 function
        ("unit", "function"),
        ("accuracy", "accuracy"),
    ]
    for src_name, src_cfg in SOURCES.items():
        repo_root = src_cfg.get("repo_root", "")
        if not repo_root:
            continue
        for subdir, fixed_type in scan_roots:
            if subdir != "npu" and src_name != "nightly":
                continue
            scan_root = os.path.join(repo_root, "test", "registered", subdir)
            if not os.path.isdir(scan_root):
                continue
            for root, _, files in os.walk(scan_root):
                rel = os.path.relpath(root, scan_root)
                top_dir = rel.split(os.sep)[0] if rel != "." else ""
                case_type = fixed_type or type_map.get(top_dir, "function")
                if case_type == "function" and src_name not in function_only_sources:
                    continue
                for fname in sorted(files):
                    if not fname.endswith(".py"):
                        continue
                    case_name = fname[:-3]  # 去掉 .py，如 test_npu_xxx
                    yaml_name = case_name  # 保留 test_npu_ 前缀，与 python 文件名（及配置文件 key）一致
                    # EXCLUDED_TEST_CASES 中同时含裸名与带前缀两种形式，均需匹配
                    bare_name = case_name[len("test_npu_"):] if case_name.startswith("test_npu_") else case_name
                    if case_name in EXCLUDED_TEST_CASES or bare_name in EXCLUDED_TEST_CASES:
                        continue
                    filepath = os.path.join(root, fname)
                    try:
                        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                            content = f.read()
                    except OSError:
                        continue
                    if not _is_nightly_registered(content):
                        continue
                    # 排除已禁用(disabled)的单机用例：单机用例只能通过注册器执行，
                    # 注册器一旦 disabled 即不会在 nightly 流水线运行；多机 disabled
                    # 用例仍会通过 nightly-test-npu.yml 执行，予以保留。
                    if _is_disabled_single_node(content, case_name):
                        continue
                    # 功能用例需额外筛选：suite 以 nightly- 开头（仅收集 nightly 流水线执行的
                    # 功能用例，排除 full-* 等 fulltest 流水线用例）且为标准聚合 suite
                    # （排除 test_npu_api 的 nightly-npu-a3-merged 等无实际用例的非标准 suite）
                    if case_type == "function":
                        suite = _nightly_suite_of(content)
                        if not suite.startswith("nightly-") or not _is_standard_suite(suite):
                            continue
                    labels = parse_yaml_test_name(yaml_name)
                    if yaml_name not in found:
                        found[yaml_name] = {
                            "labels": labels,
                            "source": src_name,
                            "yaml_name": yaml_name,
                            "type": case_type,
                        }
                    else:
                        existing = found[yaml_name]
                        if src_name not in existing["source"].split(","):
                            existing["source"] = existing["source"] + "," + src_name
                        if existing.get("type") == "unknown":
                            existing["type"] = case_type
    if found:
        print(f"[registry] 识别到 {len(found)} 个 register_npu_ci(nightly=True) 注册用例")
    return found


def _load_testcases_config():
    """从本地配置文件加载需展示的用例列表（权威来源）。

    配置文件中每条仅保留 {source, type}：key 即 yaml_name，
    labels 由 parse_yaml_test_name(yaml_name) 动态推导，避免冗余存储。
    返回 dict 或 None（文件不存在/解析失败时返回 None，由调用方回退到动态扫描）。
    """
    if not os.path.isfile(TESTCASES_CONFIG_FILE):
        return None
    try:
        with open(TESTCASES_CONFIG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            print(f"[testcases-config] Warning: {TESTCASES_CONFIG_FILE} 格式异常（应为对象），忽略")
            return None
        # 补全动态推导字段，供 collect_all_data / 占位符逻辑使用
        # 功能用例仅在 nightly 流水线执行，source 不含 nightly 的功能用例
        # 在平台上永远拿不到执行数据，直接排除，不在界面上展示
        filtered = {}
        skipped_func = 0
        for name, info in data.items():
            if not isinstance(info, dict):
                continue
            srcs = [s.strip() for s in str(info.get("source", "")).split(",") if s.strip()]
            if info.get("type") == "function" and "nightly" not in srcs:
                skipped_func += 1
                continue
            info["labels"] = parse_yaml_test_name(name)
            info["yaml_name"] = name
            # 镜像版本：未配置默认 [a3-cann9.0.0]，非法值告警忽略
            info["images"] = _parse_config_images(info.get("images"), name)
            filtered[name] = info
        print(f"[testcases-config] 从本地配置文件加载 {len(filtered)} 个需展示用例: {TESTCASES_CONFIG_FILE}")
        if skipped_func:
            print(f"[testcases-config] 已排除 {skipped_func} 个非 nightly 来源的功能用例（不展示）")
        return filtered
    except Exception as e:
        print(f"[testcases-config] Warning: 加载配置文件失败 {e}，回退到动态扫描")
        return None


def regenerate_testcases_config():
    """基于最新代码仓内容（YAML test_config + 注册器用例）重新生成本地配置文件。

    调用前需先执行 sync_repos() 拉取最新代码；采用临时文件 + os.replace 原子写入。
    简化存储：key 即 yaml_name，labels 由 parse_yaml_test_name(yaml_name) 动态推导，
    故每条仅保存 {source, type}，减小文件体积并避免冗余。
    """
    expected = collect_expected_test_cases(use_local_config=False)
    # 保留既有配置中手工维护的 images 字段（动态扫描无法感知镜像配置，
    # 直接覆盖会丢失，与此前覆盖手工 test_npu_ 前缀是同类问题）
    existing_images = {}
    if os.path.isfile(TESTCASES_CONFIG_FILE):
        try:
            with open(TESTCASES_CONFIG_FILE, "r", encoding="utf-8") as f:
                old = json.load(f)
            if isinstance(old, dict):
                existing_images = {
                    name: info.get("images")
                    for name, info in old.items()
                    if isinstance(info, dict) and info.get("images")
                }
        except Exception as e:
            print(f"[testcases-config] Warning: 读取旧配置失败，images 字段将丢失: {e}")
    simplified = {
        name: {
            "source": info.get("source", ""),
            "type": info.get("type", "unknown"),
        }
        for name, info in expected.items()
    }
    for name, images in existing_images.items():
        if name in simplified:
            simplified[name]["images"] = images
    tmp = TESTCASES_CONFIG_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(simplified, f, ensure_ascii=False, indent=2)
    os.replace(tmp, TESTCASES_CONFIG_FILE)
    n_type = {}
    for v in simplified.values():
        t = v.get("type", "unknown")
        n_type[t] = n_type.get(t, 0) + 1
    print(f"[testcases-config] 已生成 {len(simplified)} 个用例配置文件: {TESTCASES_CONFIG_FILE}")
    print(f"[testcases-config] 类型分布: {n_type}")


def collect_expected_test_cases(use_local_config=True):
    """获取平台需展示的期望用例列表。

    优先从本地配置文件 testcases_config.json 加载（权威来源），避免 GitHub
    社区仓中用例被他人删除/修改导致平台展示列表漂移；仅当配置文件不存在时，
    才回退到动态扫描（YAML test_config + 注册器用例，见 _collect_registry_expected_test_cases），
    并提示使用 python dashboard.py --update-testcases-config 生成配置文件。

    use_local_config=False 时跳过本地配置，强制动态扫描（用于重新生成配置文件）。
    Returns a dict: {test_case_id: {"labels": labels, "source": "fulltest"|"nightly"|..., "type": ...}}
    """
    if use_local_config:
        cfg = _load_testcases_config()
        if cfg is not None:
            return cfg
        print("[testcases-config] 配置文件不存在，回退到动态扫描"
              "（可用 python dashboard.py --update-testcases-config 生成本地配置）")
    if not YAML_CONFIGS:
        print("[yaml] No YAML configs available (skip collecting expected test cases)")
        return {}

    expected = {}
    yaml_source_map = {}
    for src_name, src_cfg in SOURCES.items():
        yaml_source_map[src_cfg["yaml_config"]] = src_name

    for yaml_path in YAML_CONFIGS:
        if not os.path.isfile(yaml_path):
            print(f"[yaml] Config not found: {yaml_path}")
            continue
        try:
            with open(yaml_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
        except Exception as e:
            print(f"[yaml] Error reading {yaml_path}: {e}")
            continue

        source = yaml_source_map.get(yaml_path, "unknown")
        in_test_config = False
        test_config_indent = 0
        current_name = None

        for line in lines:
            stripped = line.strip()
            current_indent = len(line) - len(line.lstrip())

            # Detect test_config: line (e.g., "        test_config:")
            if re.match(r'^\s*test_config:\s*$', line):
                in_test_config = True
                test_config_indent = current_indent
                continue

            if in_test_config:
                # Skip comment lines (avoid false block exit when # starts at column 0)
                if stripped.startswith('#'):
                    continue

                # Exit block when we hit a non-empty line at or before test_config indent
                if stripped and current_indent <= test_config_indent:
                    in_test_config = False
                    current_name = None
                    continue

                # Only match - name: entries that are indented deeper than test_config
                if current_indent > test_config_indent:
                    name_match = re.match(r'- name:\s*(\S+)', stripped)
                    if name_match:
                        current_name = name_match.group(1)
                        # 统一为带 test_npu_ 前缀的 python 文件名（与注册器 / 配置文件 key 命名一致）
                        if not current_name.startswith("test_npu_"):
                            current_name = "test_npu_" + current_name
                        labels = parse_yaml_test_name(current_name)
                        model = labels.get("model", "")
                        if " " in model or not model:
                            current_name = None
                            continue
                        # Skip excluded test cases（EXCLUDED 中同时含裸名与带前缀两种形式）
                        bare_name = current_name[len("test_npu_"):] if current_name.startswith("test_npu_") else current_name
                        if current_name in EXCLUDED_TEST_CASES or bare_name in EXCLUDED_TEST_CASES:
                            current_name = None
                            continue
                        # Use prefixed python filename as test case ID
                        if current_name not in expected:
                            expected[current_name] = {"labels": labels, "source": source, "yaml_name": current_name, "type": "unknown"}
                        else:
                            # 同一用例可能同时存在于多个 workflow（如 fulltest + nightly），合并 source
                            existing = expected[current_name]
                            if source not in existing["source"].split(","):
                                existing["source"] = existing["source"] + "," + source
                    else:
                        # 解析 test_case 路径，判断用例类型（accuracy/performance）
                        tc_match = re.match(r'test_case:\s*(\S+)', stripped)
                        if tc_match and current_name and current_name in expected:
                            tc_path = tc_match.group(1)
                            if "/accuracy/" in tc_path or tc_path.startswith("accuracy"):
                                case_type = "accuracy"
                            elif "/performance/" in tc_path or tc_path.startswith("performance"):
                                case_type = "performance"
                            else:
                                case_type = "unknown"
                            if expected[current_name].get("type") == "unknown":
                                expected[current_name]["type"] = case_type

    # 合并注册器用例（新测试框架）：单机用例通过 register_npu_ci(nightly=True)
    # 注册到 nightly 流水线，仅筛选 test/registered/npu/{accuracy,performance}
    # 目录（排除 basic_function 等功能用例）；多机用例仍在 YAML test_config 中配置。
    registry = _collect_registry_expected_test_cases()
    for name, info in registry.items():
        srcs = [s for s in info["source"].split(",") if s]
        case_type = info.get("type", "unknown")
        target_key = name
        if target_key in expected:
            existing = expected[target_key]
            for s in srcs:
                if s and s not in existing["source"].split(","):
                    existing["source"] = existing["source"] + "," + s if existing["source"] else s
            if existing.get("type") == "unknown":
                existing["type"] = case_type
        else:
            expected[target_key] = {
                "labels": info["labels"],
                "source": ",".join(srcs),
                "yaml_name": target_key,
                "type": case_type,
            }

    return expected


def _match_baselines_for_item(item, baselines):
    """Match and attach baselines to an accuracy-only item.
    First tries direct key lookup via yaml_name, then falls back to label matching.
    """
    item["baselines"] = {}
    yaml_name = item.get("yaml_name", "")
    # Try direct key lookup: test_npu_ + yaml_name
    if yaml_name:
        if yaml_name.startswith("test_npu_"):
            direct_key = yaml_name
        else:
            direct_key = "test_npu_" + yaml_name
        if direct_key in baselines:
            item["baselines"] = baselines[direct_key]
            return
    # Fall back to label matching (all key fields must match)
    for tc_key, tc_baseline in baselines.items():
        tc_parsed = parse_filename(tc_key + ".txt")
        if (tc_parsed.get("model") == item.get("model") and
            tc_parsed.get("dataset") == item.get("dataset") and
            tc_parsed.get("quantization") == item.get("quantization") and
            tc_parsed.get("parallelism") == item.get("parallelism") and
            tc_parsed.get("input_len") == item.get("input_len") and
            tc_parsed.get("output_len") == item.get("output_len") and
            tc_parsed.get("request_rate") == item.get("request_rate") and
            tc_parsed.get("prefix") == item.get("prefix")):
            item["baselines"] = tc_baseline
            break


def split_date_label(date_label):
    """拆分 date_label 为 (date, branch, run_id, run_workflow, image)。

    新格式（CI 目录新增时间/序号段）:
            {branch}-{date}-{time}-{run_id}-{attempt}/{workflow}
            例如 pllimax-pllimax-outputlogdirstructure-20260813-2002-31698149241-1/Nightly_Test_NPU
            → (20260813, pllimax-pllimax-outputlogdirstructure, 31698149241, Nightly_Test_NPU, "")
            # 中间 -2002- 为 CI 时间/序号段（2-4 位），跳过；run_id 剥离本地去重后缀 -N。
    镜像标签（PR #39585）: workflow 段可携带 --{image_label} 后缀，如
            {branch}-.../{workflow}--{image_label}（Nightly_Test_NPU--main-cann9.0.0-a3）
            → run_workflow 保持纯净值（供 BRANCH_REPO_MAP 等映射），image 单独返回。
    旧格式（分支模式）:
            {branch}-{date}-{run_id}-{attempt}/{workflow}
    旧格式: YYYYMMDD → (YYYYMMDD, "", "", "", "")
    """
    if not date_label:
        return date_label, "", "", "", ""
    # 新格式：{branch}-{date}-{time}-{run_id}-{attempt}/{workflow}[-{image_label}]
    # run_id 至少 5 位（GitHub Actions run_id 实际 9-11 位），time 段 2-4 位
    m = re.match(r"^(.+)-(\d{8})-(\d{2,4})-(\d{5,})(?:-(\d+))?/(.+)$", date_label)
    if m:
        run_id = re.sub(r"-\d+$", "", m.group(4))
        wf, sep, image = m.group(6).rpartition("--")
        if not sep or not wf:
            wf, image = m.group(6), ""
        return m.group(2), m.group(1), run_id, wf, image
    # 旧格式（分支模式）：{branch}-{date}-{run_id}-{attempt}/{workflow}
    m = re.match(r"^(.+)-(\d{8})-(\d{5,})(?:-(\d+))?/(.+)$", date_label)
    if m:
        run_id = re.sub(r"-\d+$", "", m.group(3))
        wf, sep, image = m.group(5).rpartition("--")
        if not sep or not wf:
            wf, image = m.group(5), ""
        return m.group(2), m.group(1), run_id, wf, image
    return date_label, "", "", "", ""


def collect_all_data(eval_data=None, accuracy_data=None):
    """Collect all benchmark data into a list of dicts.
    Only includes test cases defined in YAML workflow configs.

    可选参数 eval_data / accuracy_data 用于复用长 TTL 缓存的子集合
    （见 _get_eval_data_cached），避免每次重建重扫数千个 eval 日志文件。
    """
    results = []
    metrics_dir = get_metrics_dir()
    if not os.path.isdir(metrics_dir) and not CI_RUNS_FALLBACK_ENABLED:
        return results

    # Get expected test cases from YAML configs (with source info)
    expected = collect_expected_test_cases()
    expected_tc_ids = set(expected.keys())

    # Collect eval scores: {(test_case_name, date): max_score}
    if eval_data is None:
        eval_data = collect_eval_data()

    # Collect baselines from test scripts
    baselines = collect_baselines()

    # Track which eval keys were consumed by benchmark results
    consumed_eval_keys = set()

    for date_folder, filepath in _iter_metrics_files(metrics_dir, ".txt"):
        filename = os.path.basename(filepath)
        parsed = parse_benchmark_file(filepath)
        if parsed is None:
            continue

        labels = parse_filename(filename)
        date_part, branch_part, run_id, run_workflow, image_label = split_date_label(date_folder)
        labels["date"] = date_part
        labels["branch"] = branch_part
        labels["run_id"] = run_id
        labels["run_workflow"] = run_workflow
        labels["image"] = image_label
        labels["yaml_name"] = filename_to_yaml_name(filename)
        # Fallback: if stripped name not in expected, try with test_npu_ prefix
        if labels["yaml_name"] not in expected_tc_ids:
            alt = "test_npu_" + labels["yaml_name"]
            if alt in expected_tc_ids:
                labels["yaml_name"] = alt
        labels.update(parsed)
        # 执行时长（秒）：优先 benchmark 输出的总时长，无则回退 eval 日志时长
        labels["exec_duration"] = parsed.get("bench_duration")

        # Strip __YYYYmmdd source date suffix for eval/baseline lookups
        base_name = filename[:-4]  # strip .txt
        base_name = re.sub(r"__\d{8}$", "", base_name)
        test_case_name = base_name

        # Attach eval score: key is (test_case_name, date)
        eval_key = (test_case_name, date_folder)
        ev = eval_data.get(eval_key)
        if isinstance(ev, dict):
            labels["eval_score"] = ev.get("score")
            if labels["exec_duration"] is None:
                labels["exec_duration"] = ev.get("exec_duration")
        else:
            labels["eval_score"] = ev
        consumed_eval_keys.add(eval_key)

        # Attach baselines
        labels["baselines"] = baselines.get(test_case_name, {})

        results.append(labels)

    # Append accuracy-only test results from accuracy/ directory (no performance metrics)
    if accuracy_data is None:
        accuracy_data = collect_accuracy_only_data()
    for item in accuracy_data:
        _match_baselines_for_item(item, baselines)
        date_part, branch_part, run_id, run_workflow, image_label = split_date_label(item.get("date", ""))
        item["date"] = date_part
        item["branch"] = branch_part
        item["run_id"] = run_id
        item["run_workflow"] = run_workflow
        item["image"] = image_label
    results.extend(accuracy_data)

    # Append accuracy-only entries for eval/ scores not matched to benchmark results
    # (e.g., accuracy-only tests like qwen3_vl_8b_thinking_1p_mmmu whose results
    #  are in eval/ but have no matching .txt benchmark file)
    for (test_case_name, date), ev in eval_data.items():
        if (test_case_name, date) not in consumed_eval_keys:
            labels = parse_filename(test_case_name + ".txt")
            date_part, branch_part, run_id, run_workflow, image_label = split_date_label(date)
            labels["date"] = date_part
            labels["branch"] = branch_part
            labels["run_id"] = run_id
            labels["run_workflow"] = run_workflow
            labels["image"] = image_label
            labels["yaml_name"] = filename_to_yaml_name(test_case_name)
            if labels["yaml_name"] not in expected_tc_ids:
                alt = "test_npu_" + labels["yaml_name"]
                if alt in expected_tc_ids:
                    labels["yaml_name"] = alt
            labels["eval_score"] = ev.get("score") if isinstance(ev, dict) else ev
            if isinstance(ev, dict):
                labels["exec_duration"] = ev.get("exec_duration")
            labels.update({k: None for k in PERF_ONLY_FIELDS})
            _match_baselines_for_item(labels, baselines)
            results.append(labels)

    # Apply yaml_name fallback for all items (handle test_npu_ prefix in YAML names)
    for r in results:
        yaml_name = r.get("yaml_name", "")
        if yaml_name not in expected_tc_ids and yaml_name:
            alt = "test_npu_" + yaml_name
            if alt in expected_tc_ids:
                r["yaml_name"] = alt

    # 归一化镜像版本（目录 image 标签 > 用例名 _a2/_a5 后缀 > 默认 a3-cann9.0.0），
    # 供镜像过滤 / 合并去重 / 占位符与前端分行显示使用
    for r in results:
        r["image_norm"] = normalize_image_label(r.get("image", ""), r.get("yaml_name", ""))

    # Filter: only keep results whose yaml_name is in expected YAML scope
    filtered = []
    for r in results:
        yaml_name = r.get("yaml_name", "")
        if yaml_name in expected_tc_ids:
            # 真实结果行的镜像以 CI 目录标签为准（CI 会把套件拆分到不同镜像执行，
            # 如 20260916 nightly：deepseek 在 cann9.1.0、qwen 在 cann9.0.0），
            # 不能按用例 images 配置白名单过滤——未配置 images 的用例其 cann9.1.0
            # 结果会被误丢；仅要求归一化镜像是合法版本。
            # images 配置仍用于生成"未执行"占位符（见下方占位符逻辑）。
            if r.get("image_norm") not in VALID_IMAGE_VERSIONS:
                continue
            r["source"] = expected[yaml_name]["source"]
            # 用例类型（accuracy/performance/unknown）用于前端基线显示与状态判定
            r["case_type"] = expected[yaml_name].get("type", "unknown")
            # 功能用例不解析模型名：模型列统一显示为"功能用例"
            if r["case_type"] == "function":
                r["model"] = "功能用例"
            # 纯精度用例（YAML 定义为 accuracy 测试）只显示精度结果：
            # 丢弃因同名 perf 脚本或历史数据混入的性能字段
            if r["case_type"] == "accuracy":
                for k in PERF_ONLY_FIELDS:
                    r[k] = None
            filtered.append(r)

    # Add placeholder entries for expected test cases that have no data
    # 为每个 (分支, 日期) 组合补充占位符条目：
    # 选中具体分支或日期时，无结果的用例也显示（FAILED(无结果)）

    # Collect all (branch, date) pairs that appear in results
    # 同时记录每个 (branch, date) 对应的 run 上下文（run_id / run_workflow），
    # 使占位符条目也能解析 GitHub Actions 任务链接与 job 状态
    branch_dates = {}
    run_context = {}  # (branch, date) -> (run_id, run_workflow)
    for r in filtered:
        b = r.get("branch", "")
        d = r.get("date", "")
        if d:
            branch_dates.setdefault(b, set()).add(d)
            rid = r.get("run_id", "") or ""
            rwf = r.get("run_workflow", "") or ""
            if rid:
                run_context[(b, d)] = (rid, rwf)
    # 上传数据缺失的日期兜底：枚举 GitHub schedule runs 生成 (branch, date, run_id) 上下文。
    # 仅在当日无上传数据或上传数据未携带 run_id 时补充，不覆盖已有真实上传的 run 上下文。
    for ctx in collect_ci_fallback_contexts():
        b = ctx.get("branch", "")
        d = ctx.get("date", "")
        if not b or not d:
            continue
        branch_dates.setdefault(b, set()).add(d)
        cur = run_context.get((b, d))
        if not cur or not cur[0]:
            run_context[(b, d)] = (ctx.get("run_id", ""), ctx.get("run_workflow", ""))
    if not branch_dates:
        # No data at all: use a placeholder pair so expected cases still render
        branch_dates = {"": {""}}

    # 同一 (用例, 分支, 日期) 可能来自多个数据源（.txt / accuracy 子目录 / eval 兜底），
    # 合并去重：保留所有非 None 字段（字段级合并）。
    # key 必须包含 run_id / run_workflow：同一分支同一天可能有多个 CI run（不同 run_id），
    # 若只用 (yaml_name, branch, date) 合并，后遍历的 run 会被先遍历的 run 覆盖而完全丢失。
    # 同一 run 下同用例不同镜像的行也不能互相合并，故 key 需包含归一化镜像版本。
    merged = {}
    for r in filtered:
        key = (r.get("yaml_name", ""), r.get("branch", ""), r.get("date", ""),
               r.get("run_id", ""), r.get("run_workflow", ""), r.get("image_norm", ""))
        if key in merged:
            for k, v in r.items():
                if v is not None and merged[key].get(k) is None:
                    merged[key][k] = v
        else:
            merged[key] = r
    filtered = list(merged.values())

    # Existing (yaml_name, branch, date, image) tuples to avoid duplicating real results
    existing_pairs = set(
        (r.get("yaml_name", ""), r.get("branch", ""), r.get("date", ""), r.get("image_norm", ""))
        for r in filtered
    )

    # 占位行时间窗：仅生成近 PLACEHOLDER_HISTORY_DAYS 天 + 各分支最新一天的占位符。
    # 前端历史窗口（默认 7 天，最大 365 天）之外的"未执行"行没有展示价值，
    # 全量历史占位行使 payload 与 GitHub job 解析队列随历史数据无限膨胀。
    _ph_cutoff = (datetime.datetime.now() - datetime.timedelta(days=PLACEHOLDER_HISTORY_DAYS)).strftime("%Y%m%d")
    branch_latest = {b: max(dates) for b, dates in branch_dates.items() if dates}

    for branch, dates in branch_dates.items():
        for date in sorted(dates):
            if date < _ph_cutoff and date != branch_latest.get(branch):
                continue
            rid, rwf = run_context.get((branch, date), ("", ""))
            for yaml_name, info in expected.items():
                labels = info["labels"]
                # Derive baseline key from yaml_name: prefix with "test_npu_" if not already
                if yaml_name.startswith("test_npu_"):
                    baseline_key = yaml_name
                else:
                    baseline_key = "test_npu_" + yaml_name
                placeholder_baselines = baselines.get(baseline_key, {})
                # 按用例配置的镜像版本逐一生成占位符：配置了但当日无数据的镜像
                # 也显示一行（未执行），多镜像用例在看板上各占一行
                for image_norm in _case_images(info, yaml_name):
                    if (yaml_name, branch, date, image_norm) in existing_pairs:
                        continue
                    placeholder = {
                        "model": labels.get("model", ""),
                        "quantization": labels.get("quantization", ""),
                        "parallelism": labels.get("parallelism", ""),
                        "input_len": labels.get("input_len", ""),
                        "output_len": labels.get("output_len", ""),
                        "request_rate": labels.get("request_rate", ""),
                        "dataset": labels.get("dataset", ""),
                        "prefix": labels.get("prefix", ""),
                        "date": date,
                        "branch": branch,
                        "run_id": rid,
                        "run_workflow": rwf,
                        "yaml_name": yaml_name,
                        "case_type": info.get("type", "unknown"),
                        "eval_score": None,
                        "baselines": placeholder_baselines,
                        "source": info["source"],
                        # 占位行无原始镜像标签，直接写归一化版本（fmtImage 幂等可正常显示）
                        "image": image_norm,
                        "image_norm": image_norm,
                        # 占位标记：该用例该镜像当日无真实数据，
                        # 不继承 run 的 job 结论/per-case 状态（避免误显示已执行）
                        "placeholder": True,
                    }
                    # 占位符无性能数据，清空全部性能字段
                    placeholder.update({k: None for k in PERF_ONLY_FIELDS})
                    # 功能用例占位符同样统一模型列显示
                    if info.get("type", "unknown") == "function":
                        placeholder["model"] = "功能用例"
                    filtered.append(placeholder)

    # Attach topology info to all items
    for item in filtered:
        yaml_name = item.get("yaml_name", "")
        topology, card_count, seq_length = compute_topology_info(yaml_name)
        item["topology"] = topology
        item["card_count"] = card_count
        item["seq_length"] = seq_length

    # Attach git platform script links for each test case
    _attach_script_urls(filtered)

    return filtered


# ============================================================
# /api/data 结果缓存
# 1) eval/accuracy 子集合数据更新频率低（跟随 nightly/fulltest 跑完才变），
#    单独长 TTL 缓存，避免每次重建都重扫数千个 eval 日志文件。
# 2) /api/data 采用 stale-while-revalidate：TTL 到期先返回旧缓存，
#    后台线程重建，重建期间所有请求均不阻塞。
# ============================================================
DATA_CACHE_TTL = 30  # 秒，控制前台数据新鲜度
EVAL_CACHE_TTL = 600  # 秒，eval/accuracy 子集合缓存 TTL
_data_cache = {"ts": 0, "payload": None, "body": None}
# body: /api/data 的序列化 JSON bytes。与 payload 一起缓存，备注保存/清理或
# 后台重建时才重新生成，常规请求直接回写 bytes，避免每请求 json.dumps 的
# GIL 串行化开销（并发下延迟随 json 序列化时长线性增长）。
_data_lock = threading.RLock()  # 保护 /api/data 结果缓存的并发读写
_rebuild_lock = threading.Lock()  # 串行化后台重建，避免多线程同时重建
_rebuilding = False  # 是否有后台重建在进行（仅在 _data_lock 下读写）
_eval_cache = {"ts": 0, "eval": None, "acc": None}
_eval_lock = threading.RLock()  # 保护 eval/accuracy 子集合缓存


def _get_eval_data_cached():
    """返回 (eval_data, accuracy_data)，带长 TTL 缓存。

    eval 精度数据随 CI 跑完才更新，600s 内复用即可；
    避免每个 /api/data 请求（30s TTL）都重扫 5000+ 个 eval 日志。
    """
    with _eval_lock:
        now = time.time()
        if _eval_cache["eval"] is None or now - _eval_cache["ts"] >= EVAL_CACHE_TTL:
            _eval_cache["eval"] = collect_eval_data()
            _eval_cache["acc"] = collect_accuracy_only_data()
            _eval_cache["ts"] = now
        return _eval_cache["eval"], _eval_cache["acc"]


def _collect_all_data_cached():
    """使用长 TTL 缓存的 eval/accuracy 子集合构建完整数据。"""
    eval_data, accuracy_data = _get_eval_data_cached()
    return collect_all_data(eval_data=eval_data, accuracy_data=accuracy_data)


def _revalidate_data():
    """后台重建 /api/data 缓存；重建期间继续提供旧缓存（stale-while-revalidate）。

    重建在 _rebuild_lock 下串行执行，不持有 _data_lock，因此
    不阻塞任何正在进行的 /api/data 请求。
    """
    global _rebuilding
    with _rebuild_lock:
        try:
            # 重建前同步 Gitee 数据仓（内部 60s 节流），避免平台长期停留在旧数据
            if GIT_PULL_ENABLED:
                git_pull()
            payload = _collect_all_data_cached()
            attach_notes(payload)
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            with _data_lock:
                _data_cache["payload"] = payload
                _data_cache["body"] = body
                _data_cache["ts"] = time.time()
                _rebuilding = False
        except Exception:
            # 重建失败时清空重建标记，下次请求可再次触发重建
            with _data_lock:
                _rebuilding = False
            raise


def _get_data():
    """返回 /api/data 的序列化 JSON bytes。

    序列化结果与 payload 一起缓存：仅后台重建或备注保存/清理（body 被清空）时
    重新生成，常规请求直接回写缓存 bytes，避免每请求 json.dumps 的 GIL 串行化开销。
    """
    global _rebuilding
    with _data_lock:
        now = time.time()
        payload = _data_cache["payload"]
        if payload is None:
            # 冷启动：无旧缓存可复用，同步重建并序列化
            payload = _collect_all_data_cached()
            attach_notes(payload)
            _data_cache["payload"] = payload
            _data_cache["body"] = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            _data_cache["ts"] = now
        elif now - _data_cache["ts"] >= DATA_CACHE_TTL:
            # 缓存过期：返回旧缓存，后台异步重建（stale-while-revalidate），请求不阻塞
            if not _rebuilding:
                _rebuilding = True
                threading.Thread(target=_revalidate_data, daemon=True).start()
        if _data_cache["body"] is None:
            # 序列化缓存被备注变更清空：重新附加备注并序列化
            attach_notes(payload)
            _data_cache["body"] = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        return _data_cache["body"]


def _invalidate_data_body():
    """备注保存/清理后使序列化缓存失效，保证下次请求返回最新备注。

    仅在 POST 处理器（不持有任何锁）中调用，避免 _notes_lock / _data_lock
    的锁顺序死锁（save_note 持有 _notes_lock，而 _get_data 持有 _data_lock）。
    """
    with _data_lock:
        _data_cache["body"] = None


# ============================================================
# 前端静态资源：优先本地 vendored 文件（内网可用），缺失时回退 CDN。
# vendor 文件位于本文件同目录的 static/ 下（chart.js / xlsx）。
# ============================================================
STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
CDN_CHART_JS = "https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"
CDN_XLSX = "https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"
# 允许通过静态服务提供的白名单文件（防路径穿越）
STATIC_ALLOWLIST = {
    "chart.umd.min.js",
    "xlsx.full.min.js",
}


def _asset_url(filename, cdn_url):
    """返回资源 URL：本地 static/ 存在则用相对路径，否则回退到 CDN。"""
    if filename in STATIC_ALLOWLIST and os.path.isfile(os.path.join(STATIC_DIR, filename)):
        return f"/static/{filename}"
    return cdn_url


class DashboardHandler(http.server.BaseHTTPRequestHandler):
    def _send_json(self, obj, status=200):
        if isinstance(obj, bytes):
            # 已序列化的响应体（/api/data 复用缓存 bytes，跳过 json.dumps）
            body = obj
        else:
            body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        if DASHBOARD_CORS_ORIGIN:
            self.send_header("Access-Control-Allow-Origin", DASHBOARD_CORS_ORIGIN)
        self.end_headers()
        self.wfile.write(body)

    def _serve_static(self, filename):
        """安全地提供 static/ 下的白名单静态资源（防目录穿越）。"""
        filename = os.path.basename(filename or "")
        if filename not in STATIC_ALLOWLIST:
            self.send_response(404)
            self.end_headers()
            return
        path = os.path.join(STATIC_DIR, filename)
        if not os.path.isfile(path):
            self.send_response(404)
            self.end_headers()
            return
        content_type = "application/javascript; charset=utf-8"
        with open(path, "rb") as f:
            body = f.read()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "public, max-age=3600")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        # 剥离 query 串（如 /api/data?x=1），避免带参数请求被 404
        path = urllib.parse.urlsplit(self.path).path
        if path == "/" or path == "/index.html":
            template = _load_dashboard_html()
            if template is None:
                # 模板文件缺失：明确 503 提示，而非静默 500
                self.send_response(503)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write("Dashboard template missing: templates/dashboard.html".encode("utf-8"))
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            # 页面为动态渲染（模板/资源地址可能更新），禁止浏览器缓存旧页面
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            html = template.replace(
                "__CHART_JS_SRC__", _asset_url("chart.umd.min.js", CDN_CHART_JS)
            ).replace(
                "__XLSX_SRC__", _asset_url("xlsx.full.min.js", CDN_XLSX)
            )
            self.wfile.write(html.encode("utf-8"))
        elif path.startswith("/static/"):
            self._serve_static(path[len("/static/"):])
        elif path == "/api/data":
            data = _get_data()
            self._send_json(data)
        elif path == "/api/status":
            # 根据实际生效的指标目录判断数据来源（git 克隆 / 本地文件）
            source = "git克隆" if GIT_PULL_ENABLED and get_metrics_dir() == GIT_METRICS_DIR else "本地文件"
            self._send_json({"source": source, "git_enabled": GIT_PULL_ENABLED})
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        """保存/清理执行结果备注。
        支持:
          POST /api/note            保存一条备注 {"yaml_name","date","branch","run_id","note"}
          POST /api/notes/clear     清理某用例的所有历史备注 {"yaml_name"}
        """
        path = urllib.parse.urlsplit(self.path).path
        # 可选鉴权：配置 NOTE_API_TOKEN 环境变量后，请求需在头 X-API-Token
        # 携带匹配 token；未配置时保持向后兼容（不校验）
        if path in ("/api/note", "/api/notes/clear"):
            expected_token = os.environ.get("NOTE_API_TOKEN", "")
            if expected_token and self.headers.get("X-API-Token") != expected_token:
                self._send_json({"ok": False, "error": "unauthorized"}, status=401)
                return
        if path == "/api/note":
            try:
                length = int(self.headers.get("Content-Length", 0) or 0)
                body = self.rfile.read(length).decode("utf-8") if length else "{}"
                data = json.loads(body)
                yaml_name = str(data.get("yaml_name", "") or "").strip()
                note = str(data.get("note", "") or "")
                date = str(data.get("date", "") or "").strip()
                branch = str(data.get("branch", "") or "").strip()
                run_id = str(data.get("run_id", "") or "").strip()
                if not yaml_name:
                    self._send_json({"ok": False, "error": "yaml_name is required"}, status=400)
                    return
                key = note_key_for(yaml_name, date, branch, run_id)
                ok = save_note(key, note)
                if ok:
                    # 备注已写盘：使序列化缓存失效，下次 /api/data 返回最新备注
                    _invalidate_data_body()
                self._send_json({"ok": ok, "key": key})
            except Exception as e:
                self._send_json({"ok": False, "error": str(e)}, status=400)
        elif path == "/api/notes/clear":
            try:
                length = int(self.headers.get("Content-Length", 0) or 0)
                body = self.rfile.read(length).decode("utf-8") if length else "{}"
                data = json.loads(body)
                yaml_name = str(data.get("yaml_name", "") or "").strip()
                if not yaml_name:
                    self._send_json({"ok": False, "error": "yaml_name is required"}, status=400)
                    return
                removed = clear_notes_for_case(yaml_name)
                if removed:
                    # 已删除备注：使序列化缓存失效，下次 /api/data 反映清理结果
                    _invalidate_data_body()
                self._send_json({"ok": True, "removed": removed})
            except Exception as e:
                self._send_json({"ok": False, "error": str(e)}, status=400)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass


def _sync_managed_repo(src_name, repo_root, repo_url, branch):
    """受管模式（方案A）：在 TESTCASES_CACHE_DIR 下稀疏克隆/更新源码仓缓存。
    只检出 workflows YAML 与测试脚本目录，避免全量克隆。
    检测半初始化残留（有 .git 但非 sparse 检出）时重新完整克隆。
    """
    branch = branch or "main"
    if os.path.isdir(os.path.join(repo_root, ".git")):
        # 历史残留：.git 存在但未启用 sparse-checkout（或未检出任何文件），
        # 增量更新无法修复，直接删除后重新稀疏克隆。
        if not _is_sparse_worktree(repo_root):
            print(f"[sync] {src_name}: 检测到未完成/损坏的受管目录，重新克隆 {repo_root}")
            _remove_dir_force(repo_root)
            _clone_managed_repo(src_name, repo_root, repo_url, branch)
        else:
            _update_managed_repo(src_name, repo_root, repo_url, branch)
    else:
        _clone_managed_repo(src_name, repo_root, repo_url, branch)


def _is_sparse_worktree(repo_root):
    """判断仓库是否已启用 sparse-checkout（受管目录正常状态）。"""
    try:
        result = _run(
            ["git", "sparse-checkout", "list"],
            cwd=repo_root, capture_output=True, text=True, timeout=30,
        )
        return result.returncode == 0 and bool(result.stdout.strip())
    except Exception:
        return False


def _clear_stale_git_lock(repo_root, max_age=600):
    """清理上次 fetch/reset 超时被强制中断时遗留的 git 锁文件（超过 max_age 秒视为陈旧）。
    仅清理明显的陈锁，返回是否清理过，供调用方重试一次。"""
    git_dir = os.path.join(repo_root, ".git")
    if not os.path.isdir(git_dir):
        return False
    now = time.time()
    cleared = False
    for name in ("shallow.lock", "index.lock", "FETCH_HEAD.lock"):
        p = os.path.join(git_dir, name)
        try:
            if os.path.isfile(p) and now - os.path.getmtime(p) > max_age:
                os.remove(p)
                cleared = True
        except OSError:
            pass
    return cleared


def _remove_dir_force(path):
    """可靠删除目录：Windows 上 .git 文件常带只读属性，shutil.rmtree 会失败，
    先解除只读再删除。返回是否成功。"""
    if not os.path.exists(path):
        return True
    try:
        # 递归解除只读属性（git 对象/索引文件常见只读）
        for root, dirs, files in os.walk(path, topdown=False):
            for name in files:
                p = os.path.join(root, name)
                try:
                    os.chmod(p, 0o777)
                except OSError:
                    pass
            for name in dirs:
                p = os.path.join(root, name)
                try:
                    os.chmod(p, 0o777)
                except OSError:
                    pass
        shutil.rmtree(path, ignore_errors=True)
    except Exception:
        pass
    return not os.path.exists(path)


def _clone_managed_repo(src_name, repo_root, repo_url, branch):
    """稀疏克隆源码仓到缓存目录（首次）。"""
    parent_dir = os.path.dirname(repo_root)
    os.makedirs(parent_dir, exist_ok=True)
    if os.path.exists(repo_root):
        _remove_dir_force(repo_root)
    print(f"[sync] {src_name}: 稀疏克隆 {repo_url} ({branch}) -> {repo_root}")
    try:
        result = _run(
            ["git", "clone", "--depth=1", "--no-checkout", "--branch", branch, repo_url, repo_root],
            capture_output=True, text=True, timeout=120,
        )
        if result.returncode != 0:
            print(f"[sync] {src_name}: clone failed: {result.stderr.strip()}")
            return
        result = _run(
            ["git", "sparse-checkout", "init", "--cone"],
            cwd=repo_root, capture_output=True, text=True, timeout=30,
        )
        if result.returncode != 0:
            print(f"[sync] {src_name}: sparse-checkout init failed: {result.stderr.strip()}")
            return
        result = _run(
            ["git", "sparse-checkout", "set"] + SPARSE_CHECKOUT_PATHS,
            cwd=repo_root, capture_output=True, text=True, timeout=30,
        )
        if result.returncode != 0:
            print(f"[sync] {src_name}: sparse-checkout set failed: {result.stderr.strip()}")
            return
        result = _run(
            ["git", "checkout", branch],
            cwd=repo_root, capture_output=True, text=True, timeout=60,
        )
        if result.returncode != 0:
            print(f"[sync] {src_name}: checkout failed: {result.stderr.strip()}")
            return
        print(f"[sync] {src_name}: 稀疏克隆完成")
    except Exception as e:
        print(f"[sync] {src_name}: clone error: {e}")


def _update_managed_repo(src_name, repo_root, repo_url, branch):
    """受管模式增量更新：fetch + reset 到远端分支；失败则重新克隆。"""
    branch = branch or "main"
    print(f"[sync] {src_name}: 增量更新 {repo_root} ({branch})")
    try:
        result = _run(
            ["git", "fetch", "origin", branch, "--depth=1"],
            cwd=repo_root, capture_output=True, text=True, timeout=60,
        )
        if result.returncode != 0:
            # 增量更新失败（如远程 force push 导致历史不相关），重新克隆
            print(f"[sync] {src_name}: fetch 失败 ({result.stderr.strip()})，重新克隆")
            _remove_dir_force(repo_root)
            _clone_managed_repo(src_name, repo_root, repo_url, branch)
            return
        # reset --hard 在 cone 稀疏检出下仅物化稀疏路径内的文件
        result = _run(
            ["git", "reset", "--hard", f"origin/{branch}"],
            cwd=repo_root, capture_output=True, text=True, timeout=60,
        )
        if result.returncode != 0:
            print(f"[sync] {src_name}: reset failed: {result.stderr.strip()}")
            return
        print(f"[sync] {src_name}: 更新完成")
    except Exception as e:
        print(f"[sync] {src_name}: update error: {e}")


def _sync_local_repo(src_name, repo_root):
    """回退模式：repo_url 为空时，对本地路径执行原 git pull 逻辑。"""
    if not os.path.isdir(repo_root):
        print(f"[sync] {src_name}: repo not found at {repo_root} and no repo_url to clone")
        return

    print(f"[sync] {src_name}: pulling latest from {repo_root}")
    stashed = False
    try:
        # 检查是否有本地未提交改动，避免 reset --hard 清空用户改动
        status = _run(
            ["git", "status", "--porcelain"],
            capture_output=True, text=True, timeout=30,
            cwd=repo_root,
        )
        has_local_changes = bool(status.stdout.strip())
        if has_local_changes:
            print(f"[sync] {src_name}: 检测到本地未提交改动，使用 stash 暂存后再更新（保留用户改动）")
            stash = _run(
                ["git", "stash", "push", "-u", "-m", "dashboard-sync"],
                capture_output=True, text=True, timeout=30,
                cwd=repo_root,
            )
            stashed = stash.returncode == 0
            if not stashed:
                print(f"[sync] {src_name}: stash 失败，跳过更新: {stash.stderr.strip()}")

        result = _run(
            ["git", "pull", "--ff-only"],
            capture_output=True, text=True, timeout=60,
            cwd=repo_root,
        )
        if result.returncode == 0:
            print(f"[sync] {src_name}: pull OK")
            if "Already up to date" not in (result.stdout + result.stderr):
                print(f"[sync] {src_name}: updated to latest")
        else:
            print(f"[sync] {src_name}: pull failed: {result.stderr.strip()}")

        # 恢复被暂存的本地改动
        if stashed:
            pop = _run(
                ["git", "stash", "pop"],
                capture_output=True, text=True, timeout=30,
                cwd=repo_root,
            )
            if pop.returncode != 0:
                # pop 失败（冲突）时改动仍在 stash 中，不丢失，仅提示
                print(f"[sync] {src_name}: stash pop 冲突，改动保留在 stash 中，请手动处理: {pop.stderr.strip()}")
            else:
                print(f"[sync] {src_name}: 本地改动已恢复")
    except subprocess.TimeoutExpired:
        print(f"[sync] {src_name}: pull timed out")
    except Exception as e:
        print(f"[sync] {src_name}: pull error: {e}")


def sync_repos():
    """同步所有配置的源码仓（用例列表 YAML + 测试脚本基线）。

    方案A（受管模式）：配置了 repo_url 的 source 在 TESTCASES_CACHE_DIR 下
    稀疏克隆/更新，只检出 workflows 与测试脚本目录，不依赖本地手动克隆。
    回退模式：repo_url 为空时沿用原逻辑，对本地路径执行 git pull。
    """
    for src_name, src_cfg in SOURCES.items():
        repo_root = src_cfg.get("repo_root", "")
        repo_url = src_cfg.get("repo_url", "")
        branch = src_cfg.get("branch", "")
        if not repo_root:
            print(f"[sync] {src_name}: no repo_root configured, skipping")
            continue

        if repo_url:
            _sync_managed_repo(src_name, repo_root, repo_url, branch)
        else:
            _sync_local_repo(src_name, repo_root)

    # 同步 suite→用例 注册信息（聚合 job 匹配用）
    sync_suite_registry()


def sync_suite_registry():
    """同步/构建 suite→用例 映射。

    新测试框架的聚合 suite job（如 nightly-perf-2-npu-a3）运行多个用例，
    job 名不含用例名。通过稀疏克隆 SUITE_REGISTRY_REPO_URL 分支的
    test/registered/npu 用例文件，解析 register_npu_ci(suite="X", nightly=True)
    注册信息，构建 {suite: [用例名]} / {用例名: suite} 映射。

    克隆/解析失败时仅打印错误，不影响平台其它功能（任务链接回退 run 级）。
    """
    global _suite_case_map, _case_suite_map, _suite_map_ts
    try:
        repo_root = SUITE_REGISTRY_CACHE_DIR
        if os.path.isdir(os.path.join(repo_root, ".git")):
            if not _is_sparse_worktree(repo_root):
                _remove_dir_force(repo_root)
            else:
                fetch_cmd = [
                    "git", "fetch", SUITE_REGISTRY_REPO_URL,
                    SUITE_REGISTRY_BRANCH, "--depth=1",
                ]
                result = _run(
                    fetch_cmd, cwd=repo_root, capture_output=True, text=True, timeout=180,
                )
                if result.returncode != 0 and _clear_stale_git_lock(repo_root):
                    # 上次 fetch 超时被中断会留下 .git/shallow.lock 等锁文件，
                    # 后续每次 fetch 都会失败并一直用陈旧映射（用例→suite 错配，
                    # 表现为用例实际通过却显示「未执行」）。清理陈锁后重试一次。
                    print(f"[suite] retry after clearing stale lock: {result.stderr.strip()}")
                    result = _run(
                        fetch_cmd, cwd=repo_root, capture_output=True, text=True, timeout=180,
                    )
                if result.returncode != 0:
                    print(f"[suite] fetch failed: {result.stderr.strip()}")
                else:
                    # 显式按 URL 抓取（避免缓存仓 origin 被改成镜像分支导致
                    # 映射停留在旧版本），并 reset 到 FETCH_HEAD：`git fetch
                    # origin <branch>` 不更新 origin/<branch> 引用，reset 到
                    # origin/main 会静默失败、工作区永远停留在旧提交。
                    _run(
                        ["git", "reset", "--hard", "FETCH_HEAD"],
                        cwd=repo_root, capture_output=True, text=True, timeout=60,
                    )
        if not os.path.isdir(os.path.join(repo_root, ".git")):
            # 首次：稀疏克隆仅 test/registered/npu
            parent = os.path.dirname(repo_root)
            os.makedirs(parent, exist_ok=True)
            _remove_dir_force(repo_root)
            result = _run(
                ["git", "clone", "--depth=1", "--no-checkout", "--branch",
                 SUITE_REGISTRY_BRANCH, SUITE_REGISTRY_REPO_URL, repo_root],
                capture_output=True, text=True, timeout=180,
            )
            if result.returncode != 0:
                print(f"[suite] clone failed: {result.stderr.strip()}")
                return
            # 与 _clone_managed_repo 保持一致：逐命令检查，任一失败则删除半初始化目录，
            # 下次同步重新克隆（避免留下只有 .git 而无检出文件的损坏目录）
            for cmd, step in [
                (["git", "sparse-checkout", "init", "--cone"], "sparse-checkout init"),
                (["git", "sparse-checkout", "set"] + SUITE_REGISTRY_SUBDIRS, "sparse-checkout set"),
                (["git", "checkout", SUITE_REGISTRY_BRANCH], "checkout"),
            ]:
                result = _run(
                    cmd, cwd=repo_root, capture_output=True, text=True, timeout=60,
                )
                if result.returncode != 0:
                    print(f"[suite] {step} failed: {result.stderr.strip()}")
                    _remove_dir_force(repo_root)
                    return

        with _suite_map_lock:
            _suite_case_map, _case_suite_map, _nightly_cases = _build_suite_maps_from_registry(repo_root)
            _suite_map_ts = time.time()
        n_suites = len(_suite_case_map) if _suite_case_map else 0
        print(f"[suite] 构建 suite→用例 映射完成: {n_suites} 个 suite")
    except Exception as e:
        print(f"[suite] sync error: {e}")


def _build_suite_maps_from_registry(repo_root):
    """扫描用例注册目录，解析 register_npu_ci 调用，返回 (suite_cases, case_suite, nightly_cases)。

    对每个 .py 文件解析所有 register_npu_ci(...) 调用参数，优先记录
    nightly=True 且 suite 非空的 suite（聚合 suite job 命名规则）；
    nightly_cases 收集所有标记 nightly=True 的用例（无论是否配置 suite）。
    """
    suite_cases = {}
    case_suite = {}
    nightly_cases = set()
    for subdir in SUITE_REGISTRY_SUBDIRS:
        scan_root = os.path.join(repo_root, subdir)
        if not os.path.isdir(scan_root):
            continue
        for root, _, files in os.walk(scan_root):
            for fname in sorted(files):
                if not fname.endswith(".py"):
                    continue
                filepath = os.path.join(root, fname)
                try:
                    with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                        content = f.read()
                except OSError:
                    continue
                case_name = fname[:-3]  # 去掉 .py，如 test_npu_xxx
                # 解析 register_npu_ci(...) 的 suite= 与 nightly= 参数
                # 简化处理：提取所有 suite="X" 与 nightly=True 出现位置，
                # 通过括号配对找到同一调用内的参数。
                for m in re.finditer(r"register_npu_ci\s*\(", content):
                    depth = 0
                    start = m.end() - 1
                    end = start
                    for i in range(start, len(content)):
                        if content[i] == "(":
                            depth += 1
                        elif content[i] == ")":
                            depth -= 1
                            if depth == 0:
                                end = i + 1
                                break
                    args_block = content[m.end() - 1:end]
                    suite_m = re.search(r"suite\s*=\s*['\"]([^'\"]+)['\"]", args_block)
                    nightly_m = re.search(r"nightly\s*=\s*True", args_block)
                    if nightly_m:
                        nightly_cases.add(case_name)
                    if suite_m and nightly_m:
                        suite = suite_m.group(1).strip()
                        if suite:
                            suite_cases.setdefault(suite, [])
                            if case_name not in suite_cases[suite]:
                                suite_cases[suite].append(case_name)
                            # 用例可能注册到多个 nightly suite（如 nightly-perf-2-npu-a3 与
                            # full-16-npu-a3）。聚合 job 名与 nightly- 前缀 suite 对应，
                            # 优先记录 nightly- 开头的 suite，保证匹配到正确的聚合 job。
                            if case_name not in case_suite or \
                               (suite.startswith("nightly-") and not case_suite[case_name].startswith("nightly-")):
                                case_suite[case_name] = suite
    return suite_cases, case_suite, nightly_cases


def get_case_suite_map():
    """返回用例 → suite 映射（懒构建，未同步时尝试本地已缓存映射）。"""
    global _suite_case_map, _case_suite_map, _nightly_cases, _suite_map_ts
    with _suite_map_lock:
        if _case_suite_map is None:
            # 尝试从本地缓存目录直接解析（无需网络）
            try:
                repo_root = SUITE_REGISTRY_CACHE_DIR
                if os.path.isdir(os.path.join(repo_root, ".git")):
                    _suite_case_map, _case_suite_map, _nightly_cases = _build_suite_maps_from_registry(repo_root)
                    _suite_map_ts = time.time()
            except Exception:
                _case_suite_map = {}
        return _case_suite_map or {}


def get_nightly_cases():
    """返回注册表标记 nightly=True 的用例名集合（随 suite 映射一同构建）。

    注册表不可用时返回 None，调用方应退回不限制行为（避免同步失败
    导致所有用例被误判为仅 fulltest）。
    """
    get_case_suite_map()
    with _suite_map_lock:
        return _nightly_cases


# cann9.1.0 镜像行的 suite job 名后缀（CI 矩阵对 cann9.1.0 镜像的 suite job
# 使用 -cann910 后缀命名，如 nightly-acc-16-npu-a3-cann910；cann9.0.0 无后缀）
IMAGE_CANN910_SUITE_SUFFIX = "-cann910"
IMAGE_CANN910_NORM = "a3-cann9.1.0"


def _suite_name_candidates(suite, image_norm=""):
    """按行的归一化镜像生成 suite job 名候选（优先匹配镜像一致的变体）。

    cann9.1.0 行优先 -cann910 后缀变体，其余（含 cann9.0.0/历史无镜像行）
    优先原套件名；双方兜底尝试另一变体，兼容 CI 只拆分部分套件的场景。
    """
    if image_norm == IMAGE_CANN910_NORM:
        return [suite + IMAGE_CANN910_SUITE_SUFFIX, suite]
    return [suite, suite + IMAGE_CANN910_SUITE_SUFFIX]


def _suite_has_jobs(suite_name, jobs):
    """判断 run 中是否存在该 suite 的 job：聚合 job 名直接命中，或 matrix
    job 名以 "suite (" 开头（如 "multi-node-mix-poc (kimi_..., 4, ...)"）。
    jobs 为 _extract_case_names 产出的 case 名 → job 索引，suite 名不是 key。
    """
    if not jobs:
        return False
    if suite_name in jobs:
        return True
    prefix = suite_name + " ("
    return any(
        str(v.get("name", "") or "").startswith(prefix) for v in jobs.values()
    )


def _match_matrix_suite_job(case_base, jobs, suite):
    """在 matrix suite job（job 名形如 "suite (case, ...)"，一个 job 对应一个
    用例）中定位本用例的 job；未命中返回 None。"""
    if not jobs or not suite:
        return None
    prefix = suite + " ("
    for info in jobs.values():
        name = str(info.get("name", "") or "")
        if not name.startswith(prefix):
            continue
        if case_base in _extract_case_names(name):
            return info
    return None


def _match_matrix_job_by_case(case_base, jobs):
    """在 matrix job（job 名形如 "suite (case, ...)"）中按用例名定位 job，
    不限定 suite 前缀；未命中返回 None。"""
    if not jobs or not case_base:
        return None
    for info in jobs.values():
        name = str(info.get("name", "") or "")
        if " (" not in name:
            continue
        if case_base in _extract_case_names(name):
            return info
    return None


def _match_job_for_case_with_suite(case_key, jobs, case_suite_map, image_norm=""):
    """增强匹配：先按用例名匹配（matrix job），失败后按用例所属 suite
    匹配聚合 job（新框架聚合 suite job 名 = suite 名）。
    镜像感知：cann9.1.0 行优先匹配 -cann910 后缀的 suite job 变体，
    避免错配到 cann9.0.0 的同 suite job。
    """
    job = _match_job_for_case(case_key, jobs)
    if job:
        return job
    # 用例名直接匹配失败 → 尝试 suite 聚合 job
    if case_suite_map and jobs:
        # case_suite_map 的 key 可能带/不带 test_npu_ 前缀，双向兼容
        candidates = []
        base = case_key
        candidates.append(base)
        if base.startswith("test_npu_"):
            candidates.append(base[len("test_npu_"):])
        else:
            candidates.append("test_npu_" + base)
        suite = None
        for c in candidates:
            if c in case_suite_map:
                suite = case_suite_map[c]
                break
        if suite:
            for name in _suite_name_candidates(suite, image_norm):
                if name in jobs:
                    return jobs[name]
    return None


_sync_thread_started = False
_sync_thread_lock = threading.RLock()  # 保护 sync 线程启动标志


def _ensure_sync_thread():
    """确保后台周期同步线程已启动（单次）。"""
    global _sync_thread_started
    with _sync_thread_lock:
        if _sync_thread_started:
            return
        _sync_thread_started = True
    t = threading.Thread(target=_sync_worker, daemon=True)
    t.start()


def _sync_worker():
    """后台线程：周期性同步源码仓并刷新基线/脚本链接缓存，
    保证平台长时间运行期间脚本仓新增/更新用例持续生效。
    """
    while True:
        time.sleep(SOURCE_SYNC_INTERVAL)
        try:
            sync_repos()
            collect_baselines(force=True)
            collect_script_urls(force=True)
        except Exception as e:
            print(f"[sync] periodic sync error: {e}")


# ============================================================
# 备注 git 持久化：定期将 notes.json commit + push 到当前 git 仓。
# 与 collect_metrics.sh 的上传模式一致，仅在存在变更时提交。
# 未配置 git / push 失败时静默跳过（本地 notes.json 始终已持久化）。
# ============================================================
_notes_git_thread_started = False
_notes_git_thread_lock = threading.RLock()  # 保护 notes git 线程启动标志


def _git_repo_root():
    """查找当前项目所在 git 仓根目录（向上遍历直到找到 .git）。"""
    d = os.path.dirname(os.path.abspath(__file__))
    while True:
        if os.path.isdir(os.path.join(d, ".git")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent


def _push_notes_to_git():
    """将 notes.json 提交并推送到当前 git 仓。成功返回 True。"""
    global _notes_dirty
    repo_root = _git_repo_root()
    if not repo_root:
        return False
    rel_path = os.path.relpath(_notes_path(), repo_root).replace("\\", "/")
    try:
        # 只提交 notes.json，避免把其他未跟踪/改动文件带入
        r = _run(
            ["git", "add", "--", rel_path], cwd=repo_root,
            capture_output=True, text=True, timeout=60,
        )
        if r.returncode != 0:
            print(f"[notes-git] add failed: {r.stderr.strip()[:200]}")
            return False
        r = _run(
            ["git", "commit", "-m", "dashboard: update test case notes", "--", rel_path],
            cwd=repo_root, capture_output=True, text=True, timeout=60,
        )
        if r.returncode != 0 and "nothing to commit" not in r.stdout + r.stderr:
            print(f"[notes-git] commit failed: {r.stderr.strip()[:200]}")
            return False
        # 推送前先追平远端（同事的备注提交），避免 push 因远端已推进被拒绝
        r = _run(
            ["git", "pull", "--rebase", "--autostash", "origin", "main"],
            cwd=repo_root, capture_output=True, text=True, timeout=120,
        )
        if r.returncode != 0:
            print(f"[notes-git] pull --rebase failed: {r.stderr.strip()[:200]}")
            return False
        r = _run(
            ["git", "push", "origin", "HEAD"], cwd=repo_root,
            capture_output=True, text=True, timeout=120,
        )
        if r.returncode != 0:
            print(f"[notes-git] push failed: {r.stderr.strip()[:200]}")
            return False
        _notes_dirty = False
        return True
    except Exception as e:
        print(f"[notes-git] error: {e}")
        return False


def _notes_git_worker():
    """后台线程：定期将变更的备注提交到 git 仓。"""
    while True:
        time.sleep(NOTES_GIT_INTERVAL)
        if not NOTES_GIT_PUSH_ENABLED:
            continue
        if _notes_dirty:
            _push_notes_to_git()


def _ensure_notes_git_thread():
    """确保备注 git 持久化线程已启动（单次）。"""
    global _notes_git_thread_started
    with _notes_git_thread_lock:
        if _notes_git_thread_started:
            return
        _notes_git_thread_started = True
    t = threading.Thread(target=_notes_git_worker, daemon=True)
    t.start()


def start_dashboard():
    print("=" * 60)
    # 启动时先从 Gitee 数据仓拉取最新 metrics（GIT_PULL_ENABLED 控制）
    print("[startup] Syncing metrics data from git...")
    if GIT_PULL_ENABLED:
        git_pull()
    print("[startup] Syncing test case repos...")
    sync_repos()
    # 启动时从两个代码仓的测试脚本刷新基线缓存
    print("[startup] Refreshing baselines from test scripts...")
    collect_baselines(force=True)
    # 启动时重建用例脚本在 Git 平台的链接映射（sync_repos 已拉取最新脚本）
    print("[startup] Refreshing test script git links...")
    collect_script_urls(force=True)
    # 清空 GitHub jobs 缓存，让首次数据加载时重新拉取每个 run 的 job 列表
    print("[startup] Resetting GitHub Actions jobs cache...")
    force_refresh_jobs()
    # 后台周期同步：持续拉取最新用例/基线
    _ensure_sync_thread()
    # 后台定期将用例备注持久化到 git 仓
    if NOTES_GIT_PUSH_ENABLED:
        print(f"[startup] Notes git persistence enabled (every {NOTES_GIT_INTERVAL}s)")
        _ensure_notes_git_thread()
    print("=" * 60)
    server = socketserver.ThreadingTCPServer((DASHBOARD_HOST, DASHBOARD_PORT), DashboardHandler)
    print(f"Dashboard running at http://{DASHBOARD_HOST}:{DASHBOARD_PORT}")
    server.serve_forever()


if __name__ == "__main__":
    if "--update-testcases-config" in sys.argv:
        # 先同步代码仓，再基于最新 YAML + 注册器扫描结果生成本地配置文件
        sync_repos()
        regenerate_testcases_config()
    else:
        start_dashboard()
