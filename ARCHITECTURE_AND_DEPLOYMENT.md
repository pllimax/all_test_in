# 架构与部署说明

本文档说明 `all_test_in_main` 项目的整体架构、核心模块、数据流与部署运维方式。项目是 SGLang Ascend NPU 性能/精度测试结果的**采集、汇总、可视化与 CI 治理平台**，同一仓库同时托管在 Gitee 与 GitHub 两个远端。

## 1. 仓库与远端分工

| 远端 | 地址 | 角色 |
|---|---|---|
| Gitee（数据/配置权威源） | `https://gitee.com/pllimax_admin/all_test_in.git` | CI 采集机器把性能/精度数据 push 到此；GitHub Actions 每日把新增 nightly 用例提交到此；服务器每 10 分钟从 Gitee 同步代码/配置 |
| GitHub（展示/协作源） | `https://github.com/pllimax/all_test_in.git` | Dashboard 从此拉取 metrics 数据；`notes.json` 备注定期 push 到此；CI 监控报告推送到 `pr_report_save` 分支 |

核心同步规则：

- **性能数据只写 Gitee**，由服务器上的 `sync_gitee_to_github.sh` 定期（默认每 10 分钟）将 `upload_performance_result/metrics/sglang` 同步到 GitHub。
- 同步脚本只回流 metrics 路径，GitHub 侧维护的 `notes.json` 不会被覆盖；Gitee 侧非 metrics 改动不会自动回流，脚本会打印差异告警，需人工提交到 GitHub。
- 两端均需保持代码改动同步（尤其 `dashboard.py`、`testcases_config.json` 等平台文件），不能只提交一端。

## 2. 总体架构

```
┌─────────────────────────────────────────────────────────────────────┐
│ Ascend CI 共享存储                                                   │
│  output/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/...     │
│    ├── .../bench_serving_metrics.txt   （性能结果）                  │
│    └── .../logs/eval_log.log           （精度结果）                  │
│  logs/log/.../test_npu_*               （多机完整日志，默认不采集）  │
└───────────────────────────┬─────────────────────────────────────────┘
                            │ collect_metrics_cron.sh（cron，每小时）
                            │   └── collect_metrics.sh（收集 + 幂等上传）
                            ▼
                ┌───────────────────────────┐
                │ Gitee 数据仓              │
                │ upload_performance_result │
                │   /metrics/sglang/...     │
                │   /testcases_config.json  │
                └───────┬───────────┬───────┘
                        │           ▲
      sync_gitee_to_github.sh       │ GitHub Actions 每日 12:00
      （服务器 cron，每 10 分钟）    │ sync_nightly_cases.py
                        ▼           │ （仅增不删，写回 Gitee）
                ┌───────────────────┴───────┐
                │ GitHub 数据仓 main        │
                │  metrics/sglang/...       │
                │  notes.json（备注）        │
                └───────────┬───────────────┘
                            │ git sparse clone/checkout（60s 节流）
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│ Dashboard 服务（dashboard.py，默认 127.0.0.1:8080）                  │
│  · 指标解析/聚合（复用 prometheus_exporter.py 解析函数）             │
│  · 源码仓稀疏克隆 .testcases_repo/{fulltest,nightly}                │
│    └── 用例 YAML、测试脚本基线、脚本链接、suite→用例 映射            │
│  · GitHub Actions API：job 链接/状态、job 日志 per-case 结果、       │
│    schedule runs 兜底                                                │
│  · testcases_config.json 作为展示用例权威清单                        │
│  · notes.json 备注 + 定期 push 回 GitHub                             │
│  · 持久化缓存 ci_case_results.json                                   │
└───────────────────────────┬─────────────────────────────────────────┘
                            ▼
                     浏览器单页前端
          templates/dashboard.html（Chart.js / SheetJS 本地静态资源）
```

旁路组件：

```
GitHub sgl-project/sglang (pr-test-npu.yml runs)
        │ GitHub API + 失败日志下载
        ▼
historical_pr_parsing/ci_monitor.py
        │ 规则归因 + DeepSeek AI 分析
        ▼
ci_report.md → GitHub 仓 pr_report_save 分支（每日 07:00）
```

## 3. 模块与文件职责

| 路径 | 职责 |
|---|---|
| `upload_performance_result/dashboard.py` | Web Dashboard 服务端：数据聚合、API、用例配置/基线/脚本链接、GitHub Actions 集成、备注持久化、多层缓存、后台同步线程 |
| `upload_performance_result/prometheus_exporter.py` | 性能文件名/基准文件解析、eval 精度日志解析、数据仓稀疏拉取；也可独立运行暴露 Prometheus 指标（默认 `9099`） |
| `upload_performance_result/templates/dashboard.html` | 单页前端（用例对比、筛选、图表、汇总看板、备注编辑、导出） |
| `upload_performance_result/static/` | 本地 vendored `chart.umd.min.js`、`xlsx.full.min.js`（缺失时回退 CDN） |
| `upload_performance_result/testcases_config.json` | 平台展示用例权威清单（`{yaml_name: {source, type, images?}}`） |
| `upload_performance_result/notes.json` | 按执行结果复合键保存的备注（`{yaml_name}|{date}|{branch}|{run_id}`） |
| `upload_performance_result/dashboard_config.json(.example)` | 本地配置：源码仓地址/分支/YAML 路径、`branch_repo_map`（git-ignored） |
| `upload_performance_result/check_testcases_drift.py` / `.sh` | 每日对比社区 nightly 用例注册与本地配置，只报告不落盘，报告写 `logs/testcases_drift/` |
| `upload_performance_result/sync_nightly_cases.py` | 增量同步社区 nightly 用例到 `testcases_config.json`（只增不删，单次新增超过阈值视为异常） |
| `upload_performance_result/metrics/sglang/collect_metrics.sh` | CI 机器收集性能/精度结果并上传到数据仓（支持日期模式/分支模式） |
| `upload_performance_result/metrics/sglang/collect_metrics_cron.sh` | 采集定时任务包装：多分支/日期调度、代码保鲜、日志轮转、防重叠、退出码处理 |
| `upload_performance_result/metrics/sglang/install_collect_metrics_cron.sh` | 一键注册/停止采集 cron（默认每小时第 0 分钟） |
| `upload_performance_result/metrics/sglang/collect_metrics.local.conf.example` | 采集环境与凭据配置模板（`SRC_BASE`/`LOG_BASE`/`WF_FILTER`/`GIT_REPO`/`GIT_TOKEN`） |
| `upload_performance_result/metrics/sglang/collect_metrics_cron.conf.example` | 采集调度行为配置模板（分支/日期/是否拉日志/是否同步代码） |
| `sync_gitee_to_github.sh` | Gitee→GitHub 文件级合并同步（兼容无共同祖先与冲突降级），非 metrics 差异告警 |
| `install_sync_cron.sh` | 在服务器注册上述同步脚本的 cron（默认每 10 分钟，`INTERVAL_MIN` 可调） |
| `sync_gitee_to_github.conf.example` | 同步配置模板（仓库地址、`SYNC_PATH`、token），真实配置 `*.conf` 不入库 |
| `historical_pr_parsing/ci_monitor.py` | NPU CI 流水线监控：拉取 `pr-test-npu.yml` 前一天运行，失败 job 规则+AI 归因，生成 `ci_report.md` 并推送 |
| `historical_pr_parsing/deploy.sh` / `run_ci_monitor.sh` | 监控 Agent 一键部署（venv + cron 07:00）与定时入口（flock、日志） |
| `tmp_save/cleanup_ci_storage.sh` | 清理 Ascend CI 共享盘历史产物（日志/plog/output/临时分支代码，默认保留 60/60/60/7 天） |
| `tmp_save/collect_multinode_logs.sh` | 按日期/分支/用例打包多机日志并上传 Gitee `tmp_save/`（单包默认 ≤100MB） |
| `.github/workflows/nightly-testcases-sync.yml` | 每日 12:00（CST）自动同步社区 nightly 用例并提交到 Gitee |

## 4. 数据格式与目录结构

### 4.1 数据仓内结构

Dashboard 同时兼容两种布局：

- **旧结构（日期目录）**：`metrics/sglang/{YYYYMMDD}/{用例名}__{日期}.txt`，精度日志在 `metrics/sglang/{YYYYMMDD}/eval/{用例名}__{日期}.log`
- **新结构（分支/运行目录）**：`metrics/sglang/{branch}-{date}-{run_id}-{attempt}/{workflow}/`，性能文件 `{用例名}__{日期}.txt`，精度日志在同目录 `eval/` 下；`{workflow}` 可能带 `--{image_label}` 镜像后缀

CI 原始目录约定（采集脚本的输入）：

```
SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}-{timestamp}/{tc_name}/bench_serving_metrics.txt
SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}-{timestamp}/{tc_name}/{eval_ts}/logs/eval_log.log
LOG_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/test_npu_*/...
```

- 用例名由文件名/目录名解析出 `模型 + 量化 + 并行度 + 输入长度 + 输出长度 + 请求速率 + 数据集` 等维度。
- 采集入库时在文件末尾追加 `# [collect_metrics]` 元信息（原始修改时间、源目录日期、CI 运行目录），用于追溯与幂等判断。
- 精度日志同名冲突时：同源修改时间覆盖、内容相同跳过、不同内容加 `-1/-2` 后缀去重。
- 镜像版本归一化后仅展示 `VALID_IMAGE_VERSIONS = {a3-cann9.1.0, a3-cann9.2.0, a5}`；历史无标签数据兜底为 `a3-cann9.0.0` 并被过滤。新增 CI 镜像版本时必须同步更新 `dashboard.py` 的白名单，否则对应数据会被静默过滤。

### 4.2 用例识别与配置治理

- `testcases_config.json` 是 Dashboard 展示用例的权威来源，每条记录 `{source, type, images?}`；`source` 可为 `fulltest`（Ascend/sglang `testcases` 分支）或 `nightly`（sgl-project/sglang `main`），`type` 为 `performance` / `accuracy` / `function`。
- 可通过 `python dashboard.py --update-testcases-config` 先同步源码仓再重新生成配置。
- 单机 nightly 用例来自 `register_npu_ci(nightly=True)` 注册器扫描；多机用例来自 `nightly-test-npu.yml` matrix 配置；已禁用的单机用例与 `EXCLUDED_TEST_CASES` 中的用例会被排除。
- 治理链路：
  1. 每日 08:30 cron 运行 `check_testcases_drift.sh` → `check_testcases_drift.py`，只产出漂移报告到 `logs/testcases_drift/`，不修改配置；
  2. GitHub Actions 每日 12:00 运行 `sync_nightly_cases.py`，将缺失用例追加到 Gitee 的 `testcases_config.json`（只增不删，单次新增 >30 视为上游异常并失败退出，不落盘）；
  3. 服务器每 10 分钟的代码同步 cron 以 `fetch + merge --ff-only` 方式把配置下发到线上。
- **禁止在服务器上直接修改 git 管理的配置文件**，否则会破坏 fast-forward 同步链路。

## 5. Dashboard 架构

### 5.1 启动流程（`start_dashboard`）

1. 若 `GIT_PULL_ENABLED=true`，调用 `prometheus_exporter.git_pull()` 稀疏克隆/更新 `.data_repo` 中 `metrics/` 数据（内部 60s 节流）。
2. `sync_repos()`：对配置了 `repo_url` 的源码仓（`fulltest`、`nightly`）稀疏克隆/更新到 `.testcases_repo/{source}`，仅检出 `.github/workflows`、`test/registered/ascend|npu|unit|accuracy`。
3. 强制刷新测试脚本基线（`ttft/tpot/e2e_latency/output_token_throughput/accuracy`）与脚本 Git 平台链接映射。
4. 清空 GitHub Actions jobs 缓存，首次请求时重新拉取。
5. 启动后台周期线程：源码仓同步（`SOURCE_SYNC_INTERVAL`，默认 7200s）、备注 git 持久化（`NOTES_GIT_INTERVAL`，默认 14400s，服务器侧建议 900s）。
6. 启动 `ThreadingTCPServer`，默认监听 `127.0.0.1:8080`。

### 5.2 HTTP 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/`、`/index.html` | 返回渲染后的前端页面（替换本地/回退 CDN 静态资源地址） |
| GET | `/static/<file>` | 提供白名单内的 `chart.umd.min.js`、`xlsx.full.min.js` |
| GET | `/api/data` | 主数据接口，返回全量聚合结果（带缓存） |
| GET | `/api/status` | 返回数据来源标识（`git克隆` / `本地文件`）与 `git_enabled` |
| POST | `/api/note` | 保存一条执行结果备注：`{yaml_name, date, branch, run_id, note}` |
| POST | `/api/notes/clear` | 清除某用例所有历史备注：`{yaml_name}` |

- 配置 `NOTE_API_TOKEN` 后，POST 接口需携带请求头 `X-API-Token`。
- 配置 `DASHBOARD_CORS_ORIGIN` 后才下发 CORS 头，默认同源访问。
- 默认只监听回环地址；对外提供服务时显式设置 `DASHBOARD_HOST=0.0.0.0`，建议配合反向代理与 `NOTE_API_TOKEN`。

### 5.3 数据聚合与缓存

- `/api/data`：**30s TTL + stale-while-revalidate**。到期先返回旧缓存，后台线程串行重建；重建期间不阻塞请求。序列化后的 JSON bytes 与 payload 一并缓存。
- eval/accuracy 子集合：**600s TTL** 单独缓存，避免每次重建重扫大量 `eval/*.log`。
- 基线、脚本链接：600s TTL，后台同步时强制刷新。
- 用例执行结果持久化：`ci_case_results.json`（git-ignored），记录 `job_url/job_status/job_conclusion/func_status`，服务重启或后台缓存淘汰后仍可立即展示上次状态，由后台继续刷新。
- 占位行：为缺失执行数据的期望用例生成“未执行”占位，仅生成最近 `PLACEHOLDER_HISTORY_DAYS`（默认 90 天）及各分支最新一天，避免 payload 膨胀。

### 5.4 GitHub Actions 集成

需要配置 `GH_TOKEN` 或 `GITHUB_TOKEN`（认证后 API 限额 5000 次/小时），未配置时仍可浏览已上传数据，但 job 链接/状态不可用。

- **job 链接解析**：按 `run_id` 拉取 run 下的 jobs 列表并匹配用例名，生成直达 job 的链接；兼容新框架的 matrix job 名与聚合 suite job（通过注册器构建 suite→用例映射匹配）。
- **per-case 结果解析**：下载聚合 suite job 日志，解析 `{"file": ..., "passed": ...}` 得到功能用例真实通过/失败；重试 job 取最高 attempt。缓存：终态 12 小时、执行中每 120s 刷新、失败退避 600s，仅解析最近 7 天。
- **job 日志指标兜底**：对 CI 无法上传指标的用例（如 a5、多机 `multi-node-mix-poc`/`multi-node-poc`），从 suite job 日志解析 `[METRIC]` 行获取 TTFT/TPOT/吞吐/精度等指标，并在 `JOB_LOG_METRIC_FALLBACK_SUITES` 登记 `{yaml_name: suite_job}`；重写覆盖取最终 attempt 值。
- **CI runs 兜底数据源**：当某天无上传数据时，按 `CI_RUNS_FALLBACK_DAYS`（默认 7 天）枚举 workflow 的 schedule runs，补出 `(branch, date, run_id)` 上下文，使占位行也能展示真实执行状态。可用 `CI_RUNS_FALLBACK_ENABLED=0` 关闭。

### 5.5 备注持久化

- 备注按执行结果复合键 `{yaml_name}|{date}|{branch}|{run_id}`（兼容 `test_npu_` 前缀/裸名变体）保存到 `notes.json`，写入使用临时文件 + `os.replace` 原子替换。
- 修改后使 `/api/data` 序列化缓存失效，下次请求立即生效。
- 启用 `NOTES_GIT_PUSH=1` 时，后台线程每 `NOTES_GIT_INTERVAL` 秒检测到变更后，仅 `git add/commit` `notes.json`，`pull --rebase --autostash origin main` 后 push 到当前仓库的 GitHub 远端。

### 5.6 前端

`templates/dashboard.html` 为单页应用，提供：模型/日期/来源/分支/镜像/状态筛选、历史天数窗口、当日 Nightly 执行总结、详情表格、用例跨日期指标对比图（Chart.js）、备注弹窗、Excel 导出（SheetJS）。页面数据全部来自 `/api/data` 与 `/api/status`。

### 5.7 可选：独立 Prometheus Exporter

`prometheus_exporter.py` 可单独运行（`python prometheus_exporter.py`），默认监听 `EXPORTER_PORT=9099` 暴露 Gauge 指标，每 300s 执行 `git_pull + collect_metrics`。`prometheus.yml` 是配套抓取配置模板。Dashboard 本身**不依赖** Prometheus/Grafana/Docker，仅复用其解析逻辑。

## 6. 环境变量

### 6.1 Dashboard / 数据读取

| 变量 | 默认值 | 说明 |
|---|---|---|
| `DASHBOARD_HOST` | `127.0.0.1` | 监听地址，对外需设为 `0.0.0.0` |
| `DASHBOARD_PORT` | `8080` | Web 端口 |
| `DASHBOARD_CORS_ORIGIN` | 空 | 允许跨域来源 |
| `NOTE_API_TOKEN` | 空 | 备注 POST 接口鉴权 token（`X-API-Token`） |
| `GIT_PULL_ENABLED` | `true` | 是否从 Git 数据仓同步 metrics |
| `GIT_REPO_URL` | `https://github.com/pllimax/all_test_in.git` | 指标数据仓地址 |
| `GIT_BRANCH` | `main` | 数据仓分支 |
| `GIT_SPARSE_PATH` | `upload_performance_result/metrics/` | 稀疏检出路径 |
| `GIT_TARGET_PATH` | `upload_performance_result/metrics/sglang` | 生效的指标目录 |
| `GIT_LOCAL_CLONE` | 同目录 `.data_repo` | 数据仓本地缓存目录 |
| `TESTCASES_CACHE_DIR` | 同目录 `.testcases_repo` | 受管源码仓缓存目录 |
| `TESTCASES_CONFIG_FILE` | 同目录 `testcases_config.json` | 用例权威配置路径 |
| `NOTES_FILE` | 同目录 `notes.json` | 备注文件路径 |
| `NOTES_GIT_PUSH` | `1` | 是否定期提交推送备注（`0` 关闭） |
| `NOTES_GIT_INTERVAL` | `14400` | 备注推送间隔（秒） |
| `SOURCE_SYNC_INTERVAL` | `7200` | 源码仓/基线/脚本链接同步间隔（秒） |
| `GH_TOKEN` / `GITHUB_TOKEN` | 空 | GitHub API token（两者取其一） |
| `CI_RUNS_FALLBACK_ENABLED` | `1` | GitHub Actions runs 兜底开关 |
| `CI_RUNS_FALLBACK_DAYS` | `7` | 兜底枚举天数 |
| `PLACEHOLDER_HISTORY_DAYS` | `90` | 占位行生成时间窗（天） |
| `CASE_RESULT_CACHE_FILE` | 同目录 `ci_case_results.json` | 用例执行结果持久化缓存路径 |
| `EXPORTER_PORT` | `9099` | 独立 Prometheus exporter 端口（仅独立运行时） |

### 6.2 采集脚本（`collect_metrics.sh` / `collect_metrics_cron.sh`）

| 变量 | 默认值 | 说明 |
|---|---|---|
| `SRC_BASE` | `/data/ascend-ci-share-pkking-sglang/tests/output` | CI 产物输出根目录 |
| `LOG_BASE` | `/data/ascend-ci-share-pkking-sglang/tests/logs/log` | 多机日志根目录（仅 `--collect-logs`） |
| `COLLECT_LOGS` | `false` | 是否拉取多机完整日志（体积巨大，默认关闭） |
| `WF_FILTER` | 空 | workflow 白名单（逗号分隔、前缀匹配；留空不过滤） |
| `GIT_REPO` | 脚本内置 GitHub 地址 | **部署必须显式设为 Gitee 数据仓**，本地配置中已设置 |
| `GIT_TOKEN` | 空 | Gitee 令牌，自动拼为 `https://oauth2:TOKEN@gitee.com/...` |
| `GIT_TARGET_PATH` | `upload_performance_result/metrics/sglang` | 数据仓内目标路径 |
| `GIT_LOCAL_DIR` | 脚本目录下 `.all_test_in_repo` | 临时 git 工作目录 |
| `GIT_USER_NAME` / `GIT_USER_EMAIL` | `pllimax` / `pllimax2556769@163.com` | 固定提交身份 |
| `UPLOAD_RETRY` / `UPLOAD_RETRY_DELAY` / `UPLOAD_TIMEOUT` | `5` / `10` / `300` | 推送重试次数、间隔、单次超时 |
| `COLLECT_BRANCHES` | 空（cron 默认模板为 `pllimax`） | `collect_metrics_cron.conf` 中要收集的分支前缀（空格分隔） |
| `COLLECT_DATES` | 空 | `auto`（今天及前 3 天）或显式日期列表 |
| `SYNC_CODE` | `true` | cron 执行前是否将脚本所在仓同步到 `origin/main` |
| `LOG_FILE` / `LOG_MAX_SIZE` | `~/collect_metrics_cron.log` / `20MB` | 采集 cron 日志与轮转阈值 |

### 6.3 其他

| 组件 | 变量/配置 | 说明 |
|---|---|---|
| `sync_gitee_to_github.sh` | `GITEE_REPO`、`GITHUB_REPO`、`BRANCH`、`WORK_DIR`、`SYNC_PATH`、`GITEE_TOKEN`、`GITHUB_TOKEN` | 也可写入 git-ignored 的 `sync_gitee_to_github.conf` |
| `ci_monitor.py` | `.env` 中 `GITHUB_TOKEN`、`AI_API_KEY`、`AI_API_BASE`（默认 DeepSeek）、`AI_MODEL`、`REPORT_REMOTE`、`HTTPS_PROXY` 等 | 报告默认推送 `https://github.com/pllimax/all_test_in.git` 的 `pr_report_save` 分支 |

## 7. 部署说明

### 7.1 机器角色与环境要求

| 角色 | 需要部署的组件 | 依赖 |
|---|---|---|
| 服务器（Linux 推荐） | Dashboard 服务、数据同步 cron、代码同步 cron、漂移检测 cron、`ci_monitor` cron | Python 3.8+（建议 3.12）、`git`、`crontab`、能访问 Gitee/GitHub；`pip install -r upload_performance_result/requirements.txt`（`prometheus_client>=0.19.0`）；`ci_monitor` 另需 `requests`、`urllib3` |
| CI 采集机器（Ascend CI 环境） | `collect_metrics_cron.sh` + `collect_metrics.sh` | `bash`、`git`、`flock`、`timeout`、`find/awk/md5sum`；能读取 CI 共享盘、能访问 Gitee |
| GitHub Actions | `.github/workflows/nightly-testcases-sync.yml` | 仓库 Secret `GITEE_TOKEN`（Gitee 推送权限） |

### 7.2 服务器部署步骤

1. **获取代码与双远端配置**

   ```bash
   git clone https://github.com/pllimax/all_test_in.git /opt/all_test_in
   cd /opt/all_test_in
   git remote add gitee https://gitee.com/pllimax_admin/all_test_in.git
   git remote -v   # origin=GitHub（供 notes 推送/展示数据），gitee=Gitee（供数据/配置同步）
   ```

   > 建议保持 `origin` 指向 GitHub，因为 Dashboard 的备注持久化固定 push 到 `origin main`；若服务器以 Gitee 为主仓，请同步调整远端命名与同步 cron。

2. **安装 Dashboard 依赖与配置**

   ```bash
   python3 -m pip install -r upload_performance_result/requirements.txt
   cd upload_performance_result
   cp dashboard_config.json.example dashboard_config.json
   # 编辑 dashboard_config.json：按实际仓库填写 sources.*.repo_url / branch / yaml_config 与 branch_repo_map
   ```

   生产环境建议通过环境变量提供 `GH_TOKEN`（或 `GITHUB_TOKEN`）、`DASHBOARD_HOST=0.0.0.0`、`NOTE_API_TOKEN`（若允许写备注）。

3. **托管 Dashboard 服务（Linux 推荐 systemd）**

   示例 `/etc/systemd/system/sglang-dashboard.service`：

   ```ini
   [Unit]
   Description=SGLang Ascend Benchmark Dashboard
   After=network-online.target

   [Service]
   Type=simple
   WorkingDirectory=/opt/all_test_in/upload_performance_result
   Environment=PYTHONUTF8=1
   Environment=DASHBOARD_HOST=0.0.0.0
   Environment=DASHBOARD_PORT=8080
   Environment=NOTES_GIT_INTERVAL=900
   EnvironmentFile=-/opt/all_test_in/upload_performance_result/.env
   ExecStart=/usr/bin/python3 -u dashboard.py
   Restart=always
   RestartSec=5

   [Install]
   WantedBy=multi-user.target
   ```

   ```bash
   systemctl daemon-reload
   systemctl enable --now sglang-dashboard
   journalctl -u sglang-dashboard -f
   ```

   - Windows 本地开发可使用 `upload_performance_result/restart_dashboard.bat` 一键重启（注意：其中 `GH_TOKEN` 必须仅本地填写，不要提交真实 token 到仓库）。
   - 启动后验证：`curl http://127.0.0.1:8080/api/status` 返回数据来源；浏览器打开 `/`。

4. **注册服务器 cron**

   | 周期（CST） | 任务 | 配置方式 |
   |---|---|---|
   | `*/10 * * * *` | Gitee 数据/配置变更同步到本地工作区 | 手工 crontab：`cd /opt/all_test_in && git fetch gitee main && git merge --ff-only FETCH_HEAD`（避免使用 `git pull --autostash`，`notes.json` 未提交时易产生冲突/损坏工作区） |
   | `*/10 * * * *` | Gitee metrics → GitHub | `cd /opt/all_test_in && bash install_sync_cron.sh`（默认每 10 分钟；`INTERVAL_MIN` 可调；日志 `/var/log/sync_gitee_to_github.log`） |
   | `30 8 * * *` | nightly 用例漂移检测 | `30 8 * * * /bin/bash /opt/all_test_in/upload_performance_result/check_testcases_drift.sh >> /opt/all_test_in/logs/testcases_drift/cron.log 2>&1` |
   | `0 7 * * *` | NPU CI 监控报告 | `cd /opt/all_test_in/historical_pr_parsing && bash deploy.sh`（自动创建 venv、装依赖、按服务器时区换算为北京时间 07:00 并注册 cron） |

   `install_sync_cron.sh` 使用前需准备 `sync_gitee_to_github.conf`（复制 `.example` 并填 token），该文件已被 `.gitignore` 忽略。

5. **验证清单**

   ```bash
   crontab -l                              # 确认各 cron 均已注册
   tail -f /var/log/sync_gitee_to_github.log
   tail -f ~/collect_metrics_cron.log      # 在 CI 采集机器上查看
   cat /opt/all_test_in/logs/testcases_drift/latest.txt
   curl -s http://127.0.0.1:8080/api/status
   ```

### 7.3 CI 采集机器部署步骤

在 Ascend CI 机器上（仓库已同步到本地，工作目录 `upload_performance_result/metrics/sglang`）：

1. **配置环境与凭据**：复制 `collect_metrics.local.conf.example` 为 git-ignored 的 `collect_metrics.local.conf`，至少配置：
   - `SRC_BASE`、`LOG_BASE`（按机器实际路径）
   - `WF_FILTER="Nightly_Test_NPU"`（只采集 nightly，避免混入其他 workflow）
   - `GIT_REPO="https://gitee.com/pllimax_admin/all_test_in.git"`（**必须显式指定**；脚本内置默认值为 GitHub 地址）
   - `GIT_TOKEN`（Gitee 个人访问令牌）
2. **配置调度行为**：复制 `collect_metrics_cron.conf.example` 为 `collect_metrics_cron.conf`，配置 `COLLECT_BRANCHES`（如 `"pllimax"`）、可选 `COLLECT_DATES`、`COLLECT_LOGS="false"`、`SYNC_CODE="true"`。
3. **注册定时任务**：

   ```bash
   bash install_collect_metrics_cron.sh                  # 默认每小时第0分钟，首次立即执行验证
   bash install_collect_metrics_cron.sh --interval '0 * * * *'
   bash install_collect_metrics_cron.sh --stop           # 停止并卸载
   ```

4. **手动执行示例**：

   ```bash
   # 分支模式（按 CI 目录名 {branch}-{date}-{run_id}-{attempt} 归类）
   bash collect_metrics.sh --branch pllimax --no-collect-logs
   # 日期模式（必须显式指定日期）
   bash collect_metrics.sh 20261217 20261216
   ```

采集脚本要点：

- 入口 `flock -n` 互斥，cron 与手动执行不会并发踩踏；`install_collect_metrics_cron.sh` 停止时会同时终止 cron 包装与子进程。
- 日期模式按文件 mtime 匹配请求日期；分支模式按 CI 顶目录中的 run 日期过滤/命名，重复执行保持幂等。
- 上传采用**清单驱动**（仅拷贝本次实际收集的文件），推送前 fetch+rebase 并使用 `--force-with-lease`，失败自动重试；绝不 force 覆盖他人提交。
- 退出码：`0` 成功；`1` 真实错误；`2` 分支暂无可收集任务目录（新分支/CI 尚未运行），cron 层识别 `rc=2` 记提示不计入失败。

### 7.4 GitHub Actions：nightly 用例自动同步

- 工作流：`.github/workflows/nightly-testcases-sync.yml`，每日 UTC 04:00（北京时间 12:00）及手动 `workflow_dispatch` 触发。
- 前置条件：在 GitHub 仓库 `Settings → Secrets and variables → Actions` 添加 `GITEE_TOKEN`。
- 流程：sparse 克隆 Gitee 平台配置 → sparse 克隆社区 `sgl-project/sglang` → 运行 `sync_nightly_cases.py --no-fetch` → 若有新增则提交并 push 到 Gitee `main`。
- 设计约束：只增不删；单次新增超过 `--max-add`（默认 30）直接失败不落盘；服务器 `fetch + merge --ff-only` cron 自动下发。

### 7.5 CI 监控 Agent 部署（`historical_pr_parsing`）

```bash
cd /opt/all_test_in/historical_pr_parsing
# 创建同目录 .env（git-ignored），填写 GITHUB_TOKEN / AI_API_KEY / REPORT_REMOTE 等
bash deploy.sh          # 创建 venv、安装 requests/urllib3、注册北京时间 07:00 cron、连通性自检
bash run_ci_monitor.sh  # 手动试跑，日志写入 logs/ci_monitor_YYYYMMDD.log
```

- `ci_monitor.py` 拉取 `sgl-project/sglang` 的 `pr-test-npu.yml` workflow runs，默认分析北京时间“前一天”完成的 run；状态记录在 `analyzed_ci_runs.json`，中断后按上次成功日期自动追补（有上限）。
- 对失败 job 下载日志，先规则归因，再调用 OpenAI 兼容接口（默认 DeepSeek `deepseek-chat`）做 AI 分析，生成 `npu_reports/ci_report.md` 并推送到 `REPORT_REMOTE` 的 `pr_report_save` 分支。
- 调度入口使用 `flock` 防止上次未结束又启动；`deploy.sh` 幂等，可重复执行。

### 7.6 运维工具（`tmp_save/`）

- **清理 CI 共享盘**：

  ```bash
  ./cleanup_ci_storage.sh --dry-run                 # 先统计
  ./cleanup_ci_storage.sh -y --limit 100            # 确认清理，单次最多 100 个目录
  ```

  默认根路径 `/mnt/sfs-local/ascend-ci-share/tests`，日志/plog/output 默认保留 60 天、临时分支代码保留 7 天；只删除符合 CI 命名规则的目录。

- **打包多机日志**：

  ```bash
  export GITEE_TOKEN=xxx
  ./collect_multinode_logs.sh --date 20261217 --branch main --case kimi_k2_6 --exclude-plog --dry-run
  ```

  默认推送到 Gitee 数据仓 `tmp_save/`，单包超过 `MAX_ARCHIVE_MB`（默认 100MB）会跳过。

## 8. 使用与排障

| 现象 | 排查方向 |
|---|---|
| 页面无最新数据 | 确认 CI 采集成功（`~/collect_metrics_cron.log`）→ Gitee 是否有新提交 → `sync_gitee_to_github.sh` 是否执行成功（`/var/log/sync_gitee_to_github.log`）→ Dashboard 是否触发 `git_pull`（60s 节流，可在日志看 `[git] Metrics data updated`） |
| 新镜像数据不展示 | 检查 `dashboard.py` 的 `VALID_IMAGE_VERSIONS` 是否包含新镜像版本，未包含会被静默过滤 |
| 用例执行状态缺失 | 检查 `GH_TOKEN`/`GITHUB_TOKEN` 是否配置或限流；确认用例在 `testcases_config.json` 中且 suite 映射/`JOB_LOG_METRIC_FALLBACK_SUITES` 覆盖；查看 `ci_case_results.json` 是否生成 |
| 用例列表与社区漂移 | 查看 `logs/testcases_drift/latest.txt`；按报告人工确认后更新 `testcases_config.json` 并提交，或等待每日 Actions 自动追加（仅新增） |
| 备注未同步到 GitHub | 检查 `NOTES_GIT_PUSH`、`NOTES_GIT_INTERVAL`、仓库 `origin` 是否指向 GitHub、认证是否有效；冲突时 `pull --rebase --autostash` 可能失败并打印 `[notes-git]` 日志 |
| Gitee→GitHub 同步提示非 metrics 差异 | 说明 Gitee 侧有平台代码/配置改动未回流，需人工提交到 GitHub，同步脚本不会越权覆盖 |
| 端口占用 / 首次启动慢 | `DASHBOARD_PORT=9090` 改端口；网络受限可设 `GIT_PULL_ENABLED=false` 使用本地 `metrics/` 数据 |

### 安全注意事项

- 所有 token（`GIT_TOKEN`、`GH_TOKEN`、`GITEE_TOKEN`、`AI_API_KEY`）只放在 git-ignored 的 `collect_metrics.local.conf`、`sync_gitee_to_github.conf`、`.env` 或环境变量/Secret 中，不提交仓库。
- Dashboard 默认仅监听 `127.0.0.1`；对外开放前配置反向代理、访问控制及 `NOTE_API_TOKEN`。
- 仓库地址中如内嵌凭据，日志打印时需脱敏（`prometheus_exporter._mask_repo_url` 已处理）。
