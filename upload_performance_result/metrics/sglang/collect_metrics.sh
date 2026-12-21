#!/bin/bash

# 用法:
#   指定日期: ./collect_metrics.sh 20260716
#   多个日期: ./collect_metrics.sh 20260716 20260717 20260718   (按先后顺序轮流执行)
#   （已取消自动模式：必须显式指定日期，或使用 --branch 分支模式）
#   自定义配置: SRC_BASE=/custom/path GIT_REPO=git@github.com:user/repo.git ./collect_metrics.sh 20260716
#   使用配置文件: ./collect_metrics.sh 20260716 --config /path/to/config.conf
#   命令行覆盖: ./collect_metrics.sh --src-base /custom/path --git-repo git@github.com:user/repo.git 20260716
#   分支模式:   ./collect_metrics.sh --branch pllimax            (按 CI 目录名 {branch}-{date}-{run_id}-{attempt} 归类)
#               多机用例完整日志默认不收集，需 COLLECT_LOGS=true 或 --collect-logs 显式开启
# 从指定目录下各子目录中收集性能指标文件（bench_serving_metrics.txt / server_traffic_metrics.txt）
# 与 eval_log.log（精度）文件。

# 新 CI 目录结构:
#   SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}[-{timestamp}]/{tc_name}/bench_serving_metrics.txt
#   SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}[-{timestamp}]/{tc_name}/server_traffic_metrics.txt
#   SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}[-{timestamp}]/{tc_name}/[eval_ts]/logs/eval_log.log
# 同时兼容旧结构（按日期目录存放，{tc_name}-{timestamp}）。

set -e

# ============================================================
# 配置项：优先使用环境变量，提供默认值
# ============================================================
# 源目录基础路径，支持冒号分隔的多根（新共享盘优先，旧共享盘兜底）：
#   新根: /mnt/sfs-local/ascend-ci-share/tests/output（2026-12 起单节点结果落在此处）
#   旧根: /data/ascend-ci-share-pkking-sglang/tests/output（多节点结果仍在此处）
# 单路径配置（无冒号）保持原行为。
SRC_BASE="${SRC_BASE:-/mnt/sfs-local/ascend-ci-share/tests/output:/data/ascend-ci-share-pkking-sglang/tests/output}"
# 多机用例完整日志目录基础路径（与 output 目录结构对应）：
#   output: SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/...
#   logs:   LOG_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/test_npu_*/
# 仅当指定 --branch 时拉取其中 test_npu_* 多机用例的完整日志
LOG_BASE="${LOG_BASE:-/mnt/sfs-local/ascend-ci-share/tests/logs/log:/data/ascend-ci-share-pkking-sglang/tests/logs/log}"
# 是否拉取多机用例完整日志（仅 --branch 时生效）。
# 20261016 起默认关闭：多机日志已占仓库容量 99%（>1GB），且 dashboard 不解析仓内 logs。
# 如需临时拉取，可设 COLLECT_LOGS=true 或 --collect-logs 显式开启。
COLLECT_LOGS="${COLLECT_LOGS:-false}"
# workflow 过滤（20261016 新增）：逗号分隔的 workflow 基础名白名单（前缀匹配，
# 兼容 {workflow}--{image_label} 目录名）。留空=不过滤（收集全部 workflow）。
# 示例：WF_FILTER="Nightly_Test_NPU"      只收集 nightly
#       WF_FILTER="Nightly_Test_NPU,Full_Test_NPU"  收集 nightly + fulltest
# 性能/精度收集与多机日志拉取均受此过滤约束。
WF_FILTER="${WF_FILTER:-}"
# 上传推送重试配置：git push 超时/失败时，等待 UPLOAD_RETRY_DELAY 秒后重试，最多重试 UPLOAD_RETRY 次。
# 可用环境变量/本地配置(collect_metrics.local.conf)覆盖。
UPLOAD_RETRY="${UPLOAD_RETRY:-5}"
UPLOAD_RETRY_DELAY="${UPLOAD_RETRY_DELAY:-10}"
UPLOAD_TIMEOUT="${UPLOAD_TIMEOUT:-300}"  # 单次推送超时（秒，需 coreutils timeout）
# 默认使用 HTTPS（与 prometheus_exporter.py 默认一致，公开仓可直接 clone）；
# 私有仓推送请通过 GIT_REPO 环境变量或 --git-repo 指定带凭据地址（如 git@github.com:org/repo.git）
GIT_REPO="${GIT_REPO:-https://github.com/pllimax/all_test_in.git}"
GIT_TARGET_PATH="${GIT_TARGET_PATH:-upload_performance_result/metrics/sglang}"
GIT_LOCAL_DIR="${GIT_LOCAL_DIR:-}"
BRANCH="${BRANCH:-}"
# 提交身份：固定为 pllimax（数据仓 pllimax/all_test_in），
# 避免 CI 机器全局 git 配置为其他账号导致提交作者不是 pllimax。
# 可用环境变量覆盖，但默认值固化 pllimax。
GIT_USER_NAME="${GIT_USER_NAME:-pllimax}"
GIT_USER_EMAIL="${GIT_USER_EMAIL:-pllimax2556769@163.com}"

# ============================================================
# 本地覆盖配置（git-ignored，不入库）
# 可在此文件设置 GIT_TOKEN 等敏感信息，避免在公开仓库提交 token。
# 在此设置的值覆盖内置默认；命令行/环境变量仍可覆盖。
# ============================================================
_LOCAL_CFG="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/collect_metrics.local.conf"
if [ -f "${_LOCAL_CFG}" ]; then
    source "${_LOCAL_CFG}"
    echo "已加载本地覆盖配置: ${_LOCAL_CFG}"
fi

# ============================================================
# 参数解析
# ============================================================
SPECIFIED_DATES=()

while [[ $# -gt 0 ]]; do
    case $1 in
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --src-base)
            SRC_BASE="$2"
            shift 2
            ;;
        --log-base)
            LOG_BASE="$2"
            shift 2
            ;;
        --git-repo)
            GIT_REPO="$2"
            shift 2
            ;;
        --git-target-path)
            GIT_TARGET_PATH="$2"
            shift 2
            ;;
        --branch)
            BRANCH="$2"
            shift 2
            ;;
        --collect-logs)
            COLLECT_LOGS=true
            shift
            ;;
        --no-collect-logs)
            COLLECT_LOGS=false
            shift
            ;;
        --wf-filter)
            WF_FILTER="$2"
            shift 2
            ;;
        --help|-h)
            echo "用法: $0 [选项] [日期...]"
            echo ""
            echo "参数:"
            echo "  日期...               收集数据的日期，格式如 20260716"
            echo "                        可指定多个日期，按先后顺序轮流执行"
            echo "                        未指定日期时必须使用 --branch 分支模式"
            echo "                        （分支模式下不指定日期则只收集一次，避免重复）"
            echo ""
            echo "选项:"
            echo "  --config FILE         配置文件路径"
            echo "  --src-base PATH       源目录基础路径（不包含日期部分）"
            echo "  --log-base PATH       多机用例日志源目录基础路径（仅 --branch 时拉取 test_npu_* 完整日志）"
            echo "  --git-repo REPO       Git仓库地址"
            echo "  --git-target-path PATH Git仓库中的目标路径"
            echo "  --branch NAME         按前缀筛选收集任务结果"
            echo "                        如 --branch pllimax 匹配所有以 pllimax 开头的目录"
            echo "                        (即 pllimax 仓下所有分支的 CI 任务)"
            echo "                        分支模式下结果按 CI 目录名({branch}-{date}-{run_id}-{attempt})/workflow目录 存放，不使用日期"
            echo "  --collect-logs        拉取多机用例完整日志（默认关闭，仅 --branch 时生效，临时开启用）"
            echo "  --no-collect-logs     不拉取多机用例完整日志（默认行为）"
            echo "  --wf-filter LIST      workflow 白名单过滤（逗号分隔基础名，前缀匹配；"
            echo "                        留空=不过滤；影响性能/精度收集与多机日志拉取）"
            echo "  --help, -h            显示此帮助信息"
            echo ""
            echo "收集内容:"
            echo "  1) 性能结果: bench_serving_metrics.txt / server_traffic_metrics.txt（存为 {用例名}__{日期}.txt）"
            echo "  2) 精度结果: eval_log.log（存为 {用例名}__{日期}.log，目录加 /eval）"
            echo "  3) 多机用例日志: 默认不收集（占仓库容量过大）；仅 --branch 模式下"
            echo "     通过 COLLECT_LOGS=true 或 --collect-logs 显式开启，从 LOG_BASE 拉取"
            echo "     test_npu_* 完整日志目录（目录加 /logs 区分）"
            echo "  兼容新旧 CI 目录结构（新结构含 suite/timestamp，旧结构按日期目录）"
            echo ""
            echo "环境变量:"
            echo "  SRC_BASE              源目录基础路径（支持冒号分隔多根，新根优先、旧根兜底）"
            echo "  LOG_BASE              多机用例日志源目录基础路径（支持冒号分隔多根）"
            echo "  GIT_REPO              Git仓库地址"
            echo "  GIT_TARGET_PATH       Git仓库中的目标路径"
            echo "  GIT_LOCAL_DIR         Git本地临时目录"
            echo "  BRANCH                仅收集指定分支"
            echo "  COLLECT_LOGS          是否拉取多机用例完整日志 (true/false，默认 false)"
            echo "  WF_FILTER             workflow 白名单（逗号分隔，前缀匹配，留空不过滤）"
            echo ""
            echo "示例:"
            echo "  $0 20260716               # 单个日期"
            echo "  $0 20260716 20260717 20260718   # 多个日期轮流执行"
            echo "  $0 --branch pllimax                      # 前缀匹配，收集 pllimax 仓所有分支任务"
            echo "  $0 --branch pllimax 20260727             # 前缀匹配 + 日期过滤"
            echo "  $0 --branch pllimax --no-collect-logs    # 分支模式但不拉取多机日志（防超时）"
            echo "  SRC_BASE=/custom/path $0 20260716"
            echo "  $0 --src-base /custom/path --git-repo git@github.com:user/repo.git 20260716"
            echo "  $0 --log-base /custom/logs --branch pllimax   # 分支模式并指定多机日志目录"
            echo "  $0 --config my_config.conf 20260716"
            exit 0
            ;;
        -*)
            echo "错误: 未知选项 $1"
            echo "使用 --help 查看帮助信息"
            exit 1
            ;;
        *)
            SPECIFIED_DATES+=("$1")
            shift
            ;;
    esac
done

# 加载配置文件（如果指定）
if [ -n "${CONFIG_FILE:-}" ]; then
    if [ -f "$CONFIG_FILE" ]; then
        source "$CONFIG_FILE"
        echo "已加载配置文件: $CONFIG_FILE"
    else
        echo "错误: 配置文件不存在: $CONFIG_FILE"
        exit 1
    fi
fi

# 已取消自动模式：必须显式指定日期，或使用 --branch 分支模式。
# 分支模式下未指定日期时，DATES 仅作占位驱动一次循环（文件名日期标记取各 CI 运行目录中的 run 日期）。
if [ ${#SPECIFIED_DATES[@]} -eq 0 ] && [ -z "${BRANCH:-}" ]; then
    echo "错误: 未指定日期且未指定 --branch。"
    echo "      日期模式: $0 20260818 [20260817 ...]"
    echo "      分支模式: $0 --branch pllimax"
    exit 1
fi
if [ ${#SPECIFIED_DATES[@]} -eq 0 ]; then
    DATES=("$(date +%Y%m%d)")
else
    DATES=("${SPECIFIED_DATES[@]}")
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# 设置 Git 本地目录默认值（依赖 SCRIPT_DIR）
if [ -z "$GIT_LOCAL_DIR" ]; then
    GIT_LOCAL_DIR="${SCRIPT_DIR}/.all_test_in_repo"
fi

# 入口互斥锁：防止 cron 与手动执行并发（并发 git fetch/reset 会互相踩踏，
# 且 NFS 上被占用文件 rm 后残留 .nfs* 导致仓库目录删不掉）。
# -n 非阻塞：拿不到锁立即退出，不会排队等上一个实例跑完。
LOCK_FILE="${TMPDIR:-/tmp}/collect_metrics.lock"
if command -v flock >/dev/null 2>&1; then
    exec 9>"${LOCK_FILE}" || { echo "错误: 无法创建锁文件 ${LOCK_FILE}"; exit 1; }
    if ! flock -n 9; then
        echo "错误: 另一个 collect_metrics 实例正在运行（锁: ${LOCK_FILE}），退出。"
        exit 1
    fi
else
    echo "警告: 系统缺少 flock 命令，跳过互斥锁（建议安装 util-linux），请勿并发执行本脚本。"
fi

# 本次收集文件清单：仅上传本次实际收集的用例文件，
# 避免 CI 机器上旧的/未收集的文件覆盖 git 仓库中他人刚提交的新内容。
# 清单放在系统临时目录，避免落入仓库目录被 git add 误提交。
UPLOAD_LIST="${TMPDIR:-/tmp}/upload_list_$$"
: > "${UPLOAD_LIST}"
trap 'rm -f "${UPLOAD_LIST}"' EXIT

# 提醒：脚本所在 checkout 若落后于远端，用旧代码/旧数据运行会有回退仓库新提交的风险
if git -C "${SCRIPT_DIR}" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    repo_root=$(git -C "${SCRIPT_DIR}" rev-parse --show-toplevel 2>/dev/null || true)
    if [ -n "${repo_root}" ]; then
        local_head=$(git -C "${repo_root}" rev-parse HEAD 2>/dev/null || true)
        remote_head=$(git -C "${repo_root}" ls-remote origin HEAD 2>/dev/null | awk '{print $1}')
        if [ -n "${local_head}" ] && [ -n "${remote_head}" ] && [ "${local_head}" != "${remote_head}" ]; then
            echo "警告: 脚本所在仓库落后于远端 (本地 ${local_head:0:8} vs 远端 ${remote_head:0:8})。"
            echo "      建议先在 CI 上同步最新代码再执行本脚本，否则可能用旧逻辑/旧数据覆盖仓库中的新提交。"
        fi
    fi
fi

# ============================================================
# 搜索根目录：支持按分支前缀筛选
# 前缀匹配，如 --branch pllimax 可匹配 pllimax 下所有分支目录
# 分支模式下排除仅以日期命名的旧结构目录（YYYYMMDD）
# ============================================================
# 多根路径拆分（冒号分隔，兼容单路径配置）
SRC_BASE_LIST=()
IFS=':' read -r -a _SRC_PARTS <<< "${SRC_BASE}" || true
for _p in "${_SRC_PARTS[@]:-}"; do
    [ -n "${_p}" ] && SRC_BASE_LIST+=("${_p}")
done
LOG_BASE_LIST=()
IFS=':' read -r -a _LOG_PARTS <<< "${LOG_BASE}" || true
for _p in "${_LOG_PARTS[@]:-}"; do
    [ -n "${_p}" ] && LOG_BASE_LIST+=("${_p}")
done

if [ -n "${BRANCH:-}" ]; then
    SEARCH_ROOTS=()
    for root in "${SRC_BASE_LIST[@]}"; do
        for d in "${root}"/"${BRANCH}"*; do
            if [ -d "$d" ]; then
                base_name=$(basename "$d")
                # 仅收集 CI 运行目录（如 {branch}-{date}-{run_id}-{attempt}），
                # 跳过仅以日期为文件夹名的目录（旧结构按日期存放的结果）
                if ! echo "${base_name}" | grep -qE '^[0-9]{8}$'; then
                    SEARCH_ROOTS+=("$d")
                fi
            fi
        done
    done
    if [ ${#SEARCH_ROOTS[@]} -eq 0 ]; then
        # 退出码语义：0=成功 1=真实错误 2=分支暂无可收集任务目录（空采集）
        # cron 层（collect_metrics_cron.sh）对 rc=2 记警告不计失败，
        # 避免分支 CI 尚未运行时定时日志持续报错淹没真实失败。
        echo "警告: 未找到匹配分支前缀 ${BRANCH} 的任务目录 (${SRC_BASE_LIST[*]}/${BRANCH}*，且排除日期目录)，本次跳过"
        exit 2
    fi
    echo "分支筛选: ${BRANCH} (前缀匹配, 排除日期目录) → 匹配 ${#SEARCH_ROOTS[@]} 个任务目录"
else
    SEARCH_ROOTS=()
    for root in "${SRC_BASE_LIST[@]}"; do
        if [ -d "${root}" ]; then
            SEARCH_ROOTS+=("${root}")
        else
            echo "警告: 源目录不存在，已跳过: ${root}"
        fi
    done
    if [ ${#SEARCH_ROOTS[@]} -eq 0 ]; then
        echo "错误: 所有源目录均不存在: ${SRC_BASE}" >&2
        exit 1
    fi
fi

# ============================================================
# 分支模式：未显式指定日期时仅收集一次（不按日期循环）
# 分支目录名已含任务创建日期（{branch}-{date}-{run_id}-{attempt}），
# 文件名日期标记取各 CI 运行目录中的 run 日期（而非"今天"），
# 保证同一运行结果多次定时收集时文件名不变（幂等）。
# 日期模式必须显式指定日期（上方已校验）。
# ============================================================

# 收集模式提示
if [ -n "${BRANCH:-}" ]; then
    if [ ${#SPECIFIED_DATES[@]} -eq 0 ]; then
        echo "分支模式: 未指定日期，仅收集一次（文件名日期标记取各 CI 运行目录中的 run 日期）"
    else
        echo "分支模式: 指定日期收集（文件名日期标记: ${DATES[*]}）"
    fi
else
    echo "指定日期: 收集 ${DATES[*]}"
fi

# ============================================================
# 配置验证
# ============================================================
echo "========== 配置信息 =========="
echo "源目录基础路径: ${SRC_BASE}"
if [ -n "${WF_FILTER}" ]; then
    echo "workflow 过滤:  ${WF_FILTER} (白名单前缀匹配)"
    if [ -z "${BRANCH:-}" ]; then
        echo "警告: WF_FILTER 与日期模式（无 --branch）同用时，按 SRC_BASE 下第二段目录名前缀匹配；"
        echo "      旧日期结构（{日期}/{用例名}-...）无 workflow 段，可能全部被过滤，建议仅分支模式使用。"
    fi
else
    echo "workflow 过滤:  无 (收集全部 workflow)"
fi
if [ -n "${BRANCH:-}" ]; then
    echo "分支筛选:       ${BRANCH} (${#SEARCH_ROOTS[@]} 个任务目录)"
    echo "多机日志基础:   ${LOG_BASE} (仅拉取 test_npu_* 完整日志)"
    if [ "${COLLECT_LOGS}" = true ]; then
        echo "多机日志收集:   开启"
    else
        echo "多机日志收集:   关闭 (--no-collect-logs 或 COLLECT_LOGS=false)"
    fi
fi
echo "Git仓库:        ${GIT_REPO}"
echo "Git目标路径:    ${GIT_TARGET_PATH}"
if [ -n "${BRANCH:-}" ]; then
    echo "日期列表:       分支模式（未指定日期时文件名标记取 CI run 日期）"
else
    echo "日期列表:       ${DATES[*]} (共 ${#DATES[@]} 个)"
fi
echo "=============================="
echo ""

# 全局计数
TOTAL_PERF_COUNT=0
TOTAL_EVAL_COUNT=0

# ============================================================
# 公共工具函数
# ============================================================

# 获取文件实际修改时间（秒级时间戳），兼容 Linux/macOS。
# 失败时输出空字符串，调用方据此跳过。
_file_mtime() {
    stat -c '%Y' "$1" 2>/dev/null || stat -f '%m' "$1" 2>/dev/null
}

# 确保文件以换行符结尾：CI 生成的源文件末尾可能缺换行，
# 直接 >> 追加元信息会贴在最后一行数据后面，影响解析与可读性。
# 末尾已无换行时补一个换行 + 空行；末尾本来就是换行结尾则补一个空行。
_ensure_trailing_blank_line() {
    local f="$1"
    [ -f "${f}" ] || return 0
    [ -s "${f}" ] || return 0
    local last_byte
    last_byte=$(tail -c 1 "${f}" | od -An -tu1 | tr -d '[:space:]')
    if [ "${last_byte}" = "10" ]; then
        echo "" >> "${f}"
    else
        printf '\n\n' >> "${f}"
    fi
}

# 剥离源根前缀（支持多根）：返回相对某个 SRC_BASE 根的路径；无匹配时原样返回。
_rel_to_src_base() {
    local p="$1" root
    for root in "${SRC_BASE_LIST[@]}"; do
        case "${p}" in
            "${root}"/*) echo "${p#${root}/}"; return 0 ;;
        esac
    done
    echo "${p}"
}

# workflow 白名单过滤：WF_FILTER 为空时恒通过。
# 参数: $1=workflow 基础名（已去掉 --{image_label} 后缀）或完整文件路径（含 / 即按路径解析），
#       也可将完整路径作为 $2 传入（$1 留空，兼容两种调用方式）。
# 与 WF_FILTER 中任一逗号分隔项做前缀匹配。返回 0=通过 1=被过滤。
_wf_allowed() {
    [ -z "${WF_FILTER}" ] && return 0
    local seg item p="${1:-}"
    [ -n "${2:-}" ] && p="$2"
    case "${p}" in
        */*)
            # 完整路径：剥源根前缀 → 跳过 CI 目录段 → 取 workflow 段并去掉 --{image_label} 后缀
            local rel="$(_rel_to_src_base "${p}")"
            rel="${rel#*/}"    # 跳过 CI 目录段（{branch}-{date}-{run_id}-{attempt}）
            seg="${rel%%/*}"
            seg="${seg%%--*}"
            ;;
        *) seg="${p}" ;;
    esac
    local IFS=','
    for item in ${WF_FILTER}; do
        item=$(echo "${item}" | xargs)   # 去首尾空白
        [ -z "${item}" ] && continue
        case "${seg}" in
            "${item}"*) return 0 ;;
        esac
    done
    return 1
}

# 将秒级时间戳格式化为 YYYYmmdd（日期模式归类用）。
# 失败时输出空字符串。
_mtime_date() {
    date -d "@$1" +%Y%m%d 2>/dev/null || date -r "$1" +%Y%m%d 2>/dev/null
}

# 将秒级时间戳格式化为 'YYYY-MM-DD HH:MM:SS'（文件末尾元信息用）。
_mtime_human() {
    date -d "@$1" '+%Y-%m-%d %H:%M:%S' 2>/dev/null || date -r "$1" '+%Y-%m-%d %H:%M:%S' 2>/dev/null
}

# 剥离可能的 CI 时间戳后缀（兼容旧结构 {tc_name}-{timestamp}），保留干净的用例名。
_strip_ci_ts() {
    echo "$1" | sed 's/-[0-9]\{6\}$//'
}

# 从源文件绝对路径中提取 CI 顶层目录名与 workflow 目录名。
# 新 CI 结构: SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/...
# 输出格式: "{ci_dir_name}|{wf_type}"
_ci_top_level() {
    local file="$1"
    local rel="$(_rel_to_src_base "${file}")"
    local ci_dir_name="${rel%%/*}"
    local tmp="${rel#*/}"
    local wf_type="${tmp%%/*}"
    echo "${ci_dir_name}|${wf_type}"
}

# 从 CI 顶层目录名中提取 run 日期（8 位数字），用于分支模式下文件名的日期标记。
# 兼容新格式 {branch}-{date}-{time}-{run_id}-{attempt} 与旧格式 {branch}-{date}-{run_id}-{attempt}；
# 优先匹配 "日期[-时间段]-run_id" 结构，避免误取分支名中的数字。
# 提取失败时回退输出整个目录名（仍保持确定性，满足幂等）。
_ci_run_date() {
    local ci_dir="$1"
    local d
    d=$(echo "${ci_dir}" | grep -oE '[0-9]{8}(-[0-9]{2,4})?-[0-9]{5,}' | head -n1 | cut -d- -f1)
    [ -n "${d}" ] && echo "${d}" || echo "${ci_dir}"
}

# 计算目标存放目录：
#   分支模式（--branch）→ 按 CI 顶层目录名（{branch}-{date}-{run_id}-{attempt}）保存，
#                         并在其中按 workflow 目录（如 Full_Test_NPU）区分
#   否则 → 按文件实际修改日期保存
# 参数: $1=源文件绝对路径  $2=mtime 秒级时间戳  $3=子目录（如 eval/，可空）
# 输出: 目标目录绝对路径；日期模式无法转换日期时输出空字符串
_collect_target_dir() {
    local file="$1" mtime="$2" subdir="$3"
    if [ -n "${BRANCH:-}" ]; then
        local top
        top=$(_ci_top_level "${file}")
        echo "${SCRIPT_DIR}/${top%%|*}/${top#*|}/${subdir}"
    else
        local actual_date
        actual_date=$(_mtime_date "${mtime}")
        [ -z "${actual_date}" ] && echo "" && return 1
        echo "${SCRIPT_DIR}/${actual_date}/${subdir}"
    fi
}

# 遍历每个日期进行收集
for CURRENT_DATE in "${DATES[@]}"; do
    echo ""
    echo "========== 处理日期: ${CURRENT_DATE} =========="

    # 新 CI 目录结构: SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}-{timestamp}/{tc_name}/bench_serving_metrics.txt
    # 不再有空目录检查 —— 用 find 递归搜索 SRC_BASE 全树，由 mtime 日期过滤

    echo "源目录: ${SEARCH_ROOTS[*]} (递归搜索，按 mtime 日期过滤: ${CURRENT_DATE})"
    echo "目标: 按文件实际修改时间归类到 SCRIPT_DIR/YYYYmmdd/"
    echo ""

    count=0
    # 递归查找所有 bench_serving_metrics.txt，根据文件实际修改时间归类到对应日期目录
    while IFS= read -r src_file; do
        [ -f "${src_file}" ] || continue
        _wf_allowed "${src_file}" || continue

        # 新结构: subdir = {suite}-{timestamp}/{tc_name}，subdir_name 即 {tc_name}
        # 旧结构: subdir = {tc_name}-{timestamp}
        subdir=$(dirname "${src_file}")
        subdir_name=$(basename "${subdir}")
        # 剥离可能的 CI 时间戳后缀（兼容旧结构 {tc_name}-{timestamp}），保留干净的用例名
        subdir_name_clean=$(_strip_ci_ts "${subdir_name}")
        # 新结构: 父目录为 {suite}-{timestamp}，用于日志展示与来源追溯
        suite_dir=$(dirname "${subdir}")
        suite_name=$(basename "${suite_dir}")

        # 获取文件实际修改时间（秒级时间戳），失败则跳过
        mtime_epoch=$(_file_mtime "${src_file}")
        if [ -z "${mtime_epoch}" ]; then
            echo "[WARN] ${subdir_name}: 无法获取文件修改时间，跳过"
            continue
        fi

        # 日期过滤与文件名日期标记：
        #   分支模式：文件名日期标记取 CI 运行目录中的 run 日期（幂等，重复收集不产生新文件）；
        #             显式指定日期时按 run 日期过滤（否则会扫到全树历史 CI 目录，
        #             且此前把历史文件统一按 CURRENT_DATE 命名，造成跨日期错标污染）。
        #   日期模式：仅收集实际修改日期与请求日期一致的文件，
        #             否则 find 会命中全树所有历史文件，导致指定单日收集偏多、
        #             同一文件被多个日期重复收集。
        top_info=$(_ci_top_level "${src_file}")
        if [ -n "${BRANCH:-}" ]; then
            run_date=$(_ci_run_date "${top_info%%|*}")
            if [ ${#SPECIFIED_DATES[@]} -gt 0 ] && [ "${run_date}" != "${CURRENT_DATE}" ]; then
                continue
            fi
            MARK_DATE="${run_date}"
        else
            actual_date=$(_mtime_date "${mtime_epoch}")
            if [ "${actual_date}" != "${CURRENT_DATE}" ]; then
                continue
            fi
            MARK_DATE="${CURRENT_DATE}"
        fi

        # 计算目标目录（分支模式按 CI 目录，否则按实际修改日期）
        PERF_TARGET_DIR=$(_collect_target_dir "${src_file}" "${mtime_epoch}" "")
        if [ -z "${PERF_TARGET_DIR}" ]; then
            echo "[WARN] ${subdir_name}: 无法转换修改时间，跳过"
            continue
        fi
        mkdir -p "${PERF_TARGET_DIR}"

        dst_file="${PERF_TARGET_DIR}/${subdir_name_clean}__${MARK_DATE}.txt"
        cp "${src_file}" "${dst_file}"

        # 在文件末尾追加原始修改时间描述（先保证与原数据间有空行分隔）
        mtime_human=$(_mtime_human "${mtime_epoch}")
        _ensure_trailing_blank_line "${dst_file}"
        {
            echo "# [collect_metrics] 文件原始修改时间: ${mtime_human}"
            echo "# [collect_metrics] 源目录日期: ${MARK_DATE}"
            echo "# [collect_metrics] CI运行目录: ${suite_name}/${subdir_name}"
        } >> "${dst_file}"

        # 记录本次收集的文件（上传时仅推送清单内文件，避免回退仓库新提交）
        echo "${dst_file}" >> "${UPLOAD_LIST}"

        if [ -n "${BRANCH:-}" ]; then
            echo "[OK] ${subdir_name_clean} (suite: ${suite_name}, 源目录: ${top_info%%|*}/${top_info#*|}, 源目录日期: ${MARK_DATE})"
        else
            echo "[OK] ${subdir_name_clean} (suite: ${suite_name}, 源目录日期: ${MARK_DATE}, 实际修改日期: $(_mtime_date "${mtime_epoch}"))"
        fi
        count=$((count + 1))
    done < <(find "${SEARCH_ROOTS[@]}" -type f \( -name 'bench_serving_metrics.txt' -o -name 'server_traffic_metrics.txt' \) -path '*/perf/*')

    echo ""
    if [ -n "${BRANCH:-}" ]; then
        echo "完成: 共收集 ${count} 个性能测试文件（按 ${SCRIPT_DIR}/{目录名}/{workflow目录}/ 归类）"
    else
        echo "完成: 共收集 ${count} 个性能测试文件（按实际修改时间归类）"
    fi
    TOTAL_PERF_COUNT=$((TOTAL_PERF_COUNT + count))

    # ============================================================
    # 收集精度测试结果 (eval_log.log)
    # 新 CI 结构: SRC_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}-{timestamp}/{tc_name}/[eval_ts]/logs/eval_log.log
    # 所有 perf 和 accuracy 类型的 eval 日志都在 SRC_BASE 下统一搜索
    # 存储: 默认 SCRIPT_DIR/实际日期/eval/，分支模式 SCRIPT_DIR/{目录名}/{workflow目录}/eval/
    # 命名: 按"用例名__源日期.log"
    # ============================================================

    eval_count=0
    while IFS= read -r eval_src; do
        [ -f "${eval_src}" ] || continue
        _wf_allowed "${eval_src}" || continue

        # 新结构路径: .../output/{branch}-{date}-{run_id}-{attempt}/{workflow}/{type}/{suite}-{timestamp}/{tc_name}/[eval_ts]/logs/eval_log.log
        # 注意 CI 中 {suite}-{timestamp}/{tc_name} 下可能还有一层 {eval_ts}（eval 执行时间戳目录）
        logs_dir=$(dirname "${eval_src}")         # .../{eval_ts}/logs 或 .../{tc_name}/logs
        ts_dir=$(dirname "${logs_dir}")           # .../{eval_ts} 或 .../{suite}-{timestamp}/{tc_name}
        ts_name=$(basename "${ts_dir}")           # {eval_ts} 或 {tc_name}
        # 兼容两种结构：ts_name 为 eval_ts（如 20260805_193018）时，再向上一级取 {tc_name}
        if echo "${ts_name}" | grep -qE '^[0-9]{8}_[0-9]{6}$'; then
            ts_dir=$(dirname "${ts_dir}")
            ts_name=$(basename "${ts_dir}")
        fi
        # 剥离可能的 CI 时间戳后缀（兼容旧结构 {tc_name}-{ci_ts}），保留干净的用例名
        ts_name_clean=$(_strip_ci_ts "${ts_name}")
        # 确定 test_type（perf / accuracy）：
        # 新结构: ts_dir 父目录为 {suite}-{timestamp}（带时间戳），再上一级才是 {type}
        # 旧结构: ts_dir 父目录即为 {test_type}
        suite_dir=$(dirname "${ts_dir}")
        suite_name=$(basename "${suite_dir}")
        if echo "${suite_name}" | grep -qE -- '-[0-9]{6}$'; then
            type_dir=$(dirname "${suite_dir}")
            test_type_name=$(basename "${type_dir}")
        else
            test_type_name="${suite_name}"
        fi

        # 获取文件实际修改时间（秒级时间戳），失败则跳过
        mtime_epoch=$(_file_mtime "${eval_src}")
        if [ -z "${mtime_epoch}" ]; then
            echo "[WARN-EVAL] ${test_type_name}__${ts_name}: 无法获取文件修改时间，跳过"
            continue
        fi

        # 日期过滤与文件名日期标记（与性能收集保持一致，详见 perf 循环同位置注释）：
        # 分支模式按 CI 目录 run 日期过滤并命名；日期模式按文件 mtime 过滤并以请求日期命名。
        top_info=$(_ci_top_level "${eval_src}")
        if [ -n "${BRANCH:-}" ]; then
            run_date=$(_ci_run_date "${top_info%%|*}")
            if [ ${#SPECIFIED_DATES[@]} -gt 0 ] && [ "${run_date}" != "${CURRENT_DATE}" ]; then
                continue
            fi
            MARK_DATE="${run_date}"
        else
            actual_date=$(_mtime_date "${mtime_epoch}")
            if [ "${actual_date}" != "${CURRENT_DATE}" ]; then
                continue
            fi
            MARK_DATE="${CURRENT_DATE}"
        fi

        # 计算目标目录（分支模式按 CI 目录 + /eval，否则按实际修改日期 + /eval）
        EVAL_TARGET_DIR=$(_collect_target_dir "${eval_src}" "${mtime_epoch}" "eval")
        if [ -z "${EVAL_TARGET_DIR}" ]; then
            echo "[WARN-EVAL] ${test_type_name}__${ts_name}: 无法转换修改时间，跳过"
            continue
        fi
        mkdir -p "${EVAL_TARGET_DIR}"

        # 命名: {tc_name_clean}__{源目录日期}.log
        eval_dst="${EVAL_TARGET_DIR}/${ts_name_clean}__${MARK_DATE}.log"
        # 若已存在同名文件：
        #   - 同一源运行（原始修改时间一致）→ 直接覆盖，保证重复收集幂等
        #   - 内容与已有副本相同（多次执行的相同尝试）→ 跳过，避免同内容多文件拷贝膨胀仓库
        #   - 不同源运行且内容不同（如不同 workflow 目录的同名用例）→ 追加序号后缀区分
        mtime_human=$(_mtime_human "${mtime_epoch}")
        if [ -f "${eval_dst}" ] && ! grep -qF "文件原始修改时间: ${mtime_human}" "${eval_dst}"; then
            # 与已有任一副本内容相同则跳过。
            # 注意副本尾部追加了元信息行（且前面带空行分隔），需剥离元信息行及尾随空行后再比较；
            # 源文件也可能含尾注（重复收集场景），同样剥离。
            dup=0
            strip_tail() { awk '{ if ($0 ~ /^# \[collect_metrics\] 文件原始修改时间:/) exit; buf[NR]=$0 } END{ last=NR; while(last>0 && buf[last]=="") last--; for(i=1;i<=last;i++) print buf[i] }' "$1" 2>/dev/null | md5sum | awk '{print $1}'; }
            src_sum=$(strip_tail "${eval_src}")
            for exist_f in "${EVAL_TARGET_DIR}/${ts_name_clean}__${MARK_DATE}"*.log; do
                [ -f "${exist_f}" ] || continue
                exist_sum=$(strip_tail "${exist_f}")
                if [ -n "${src_sum}" ] && [ "${src_sum}" = "${exist_sum}" ]; then
                    dup=1
                    break
                fi
            done
            if [ ${dup} -eq 1 ]; then
                echo "[EVAL-SKIP] ${ts_name_clean}__${MARK_DATE}: 与既有副本内容相同，跳过（$(basename "${exist_f}")）"
                continue
            fi
            suffix=1
            while [ -f "${EVAL_TARGET_DIR}/${ts_name_clean}__${MARK_DATE}-${suffix}.log" ]; do
                suffix=$((suffix + 1))
            done
            eval_dst="${EVAL_TARGET_DIR}/${ts_name_clean}__${MARK_DATE}-${suffix}.log"
        fi
        cp "${eval_src}" "${eval_dst}"

        # 在文件末尾追加原始修改时间描述（先保证与原数据间有空行分隔）
        _ensure_trailing_blank_line "${eval_dst}"
        {
            echo "# [collect_metrics] 文件原始修改时间: ${mtime_human}"
        } >> "${eval_dst}"

        # 记录本次收集的文件（上传时仅推送清单内文件，避免回退仓库新提交）
        echo "${eval_dst}" >> "${UPLOAD_LIST}"

        if [ -n "${BRANCH:-}" ]; then
            echo "[EVAL] ${ts_name_clean} (源目录: ${top_info%%|*}/${top_info#*|}, 源目录日期: ${MARK_DATE})"
        else
            echo "[EVAL] ${ts_name_clean} (源目录日期: ${MARK_DATE}, 实际修改日期: $(_mtime_date "${mtime_epoch}"))"
        fi
        eval_count=$((eval_count + 1))
    done < <(find "${SEARCH_ROOTS[@]}" -type f -name 'eval_log.log' -path '*/logs/eval_log.log')

    if [ ${eval_count} -gt 0 ]; then
        echo ""
        if [ -n "${BRANCH:-}" ]; then
            echo "完成: 共收集 ${eval_count} 个精度测试文件（按 ${SCRIPT_DIR}/{目录名}/{workflow目录}/eval/ 归类）"
        else
            echo "完成: 共收集 ${eval_count} 个精度测试文件（按实际修改时间归类）"
        fi
    fi
    TOTAL_EVAL_COUNT=$((TOTAL_EVAL_COUNT + eval_count))
done

# ============================================================
# 拉取多机用例完整日志（仅分支模式 --branch）
# 日志目录结构: LOG_BASE/{branch}-{date}-{run_id}-{attempt}/{workflow}/test_npu_*/
# 参考: /data/ascend-ci-share-pkking-sglang/tests/logs/log/pllimax-xxx-1/Nightly_Test_NPU
# 只拉取其中以 test_npu_ 开头的多机用例完整日志目录（含全部日志文件），
# 存储到: SCRIPT_DIR/{目录名}/{workflow}/logs/{test_npu_*}/（目录加 /logs 区分）
# ============================================================
TOTAL_LOG_COUNT=0

if [ -n "${BRANCH:-}" ] && [ "${COLLECT_LOGS}" = true ]; then
    echo ""
    echo "========== 拉取多机用例完整日志 (test_npu_*) =========="
    for ci_root in "${SEARCH_ROOTS[@]}"; do
        ci_dir_name=$(basename "${ci_root}")
        # 多根日志目录：按配置顺序取第一个存在的 {log_root}/{ci_dir_name}
        log_ci_dir=""
        for lb in "${LOG_BASE_LIST[@]}"; do
            if [ -d "${lb}/${ci_dir_name}" ]; then
                log_ci_dir="${lb}/${ci_dir_name}"
                break
            fi
        done
        if [ -z "${log_ci_dir}" ]; then
            echo "[LOG] 跳过: 日志目录不存在（已尝试 ${LOG_BASE_LIST[*]}，均无 ${ci_dir_name}）"
            continue
        fi
        # 遍历该 CI 目录下的 workflow 目录
        for wf_dir in "${log_ci_dir}"/*; do
            [ -d "${wf_dir}" ] || continue
            wf_name=$(basename "${wf_dir}")
            # workflow 白名单过滤（与性能/精度收集一致）；wf_name 去掉 --{image_label} 后缀后匹配
            _wf_allowed "${wf_name%%--*}" || continue
            # 只拉取 test_npu_ 开头的多机用例完整日志目录
            for case_dir in "${wf_dir}"/test_npu_*; do
                [ -d "${case_dir}" ] || continue
                case_name=$(basename "${case_dir}")
                # 目标目录: SCRIPT_DIR/{目录名}/{workflow}/logs/{test_npu_*}
                target_dir="${SCRIPT_DIR}/${ci_dir_name}/${wf_name}/logs/${case_name}"
                # 已存在同名日志目录时先清理，保证拉取的是最新完整日志
                if [ -d "${target_dir}" ]; then
                    rm -rf "${target_dir}"
                fi
                mkdir -p "$(dirname "${target_dir}")"
                cp -a "${case_dir}" "${target_dir}"
                # 记录本次拉取的所有日志文件（上传时仅推送清单内文件）
                while IFS= read -r log_file; do
                    echo "${log_file}" >> "${UPLOAD_LIST}"
                done < <(find "${target_dir}" -type f)
                TOTAL_LOG_COUNT=$((TOTAL_LOG_COUNT + 1))
                echo "[LOG] ${ci_dir_name}/${wf_name}/logs/${case_name} 已拉取"
            done
        done
    done
    if [ ${TOTAL_LOG_COUNT} -gt 0 ]; then
        echo "完成: 共拉取 ${TOTAL_LOG_COUNT} 个多机用例完整日志目录（按 ${SCRIPT_DIR}/{目录名}/{workflow}/logs/ 归类）"
    else
        echo "未找到 test_npu_* 多机用例日志目录 (${LOG_BASE_LIST[*]}/${BRANCH}*)"
    fi
fi

# 汇总
echo ""
echo "========== 收集汇总 =========="
echo "性能测试文件: ${TOTAL_PERF_COUNT} 个"
echo "精度测试文件: ${TOTAL_EVAL_COUNT} 个"
echo "多机用例日志: ${TOTAL_LOG_COUNT} 个"
echo "=============================="

# ============================================================
# 上传到 Git 仓库
# ============================================================

echo ""
echo "========== 开始上传到 Git =========="

# 构造带认证的克隆地址：配置了 GIT_TOKEN 时内嵌到 HTTPS URL（不回显 token）。
# 未配置 token 时 GIT_CLONE_URL 与 GIT_REPO 相同（公开仓可直接 clone）。
if [ -n "${GIT_TOKEN:-}" ]; then
    case "${GIT_REPO}" in
        https://*) GIT_CLONE_URL="https://oauth2:${GIT_TOKEN}@${GIT_REPO#https://}" ;;
        *)         GIT_CLONE_URL="${GIT_REPO}" ;;
    esac
else
    GIT_CLONE_URL="${GIT_REPO}"
fi

# 删除本地 git 仓库目录（带校验）：
# NFS 上若文件仍被其他进程持有，rm 后会残留 .nfs* 文件导致目录删不净，
# 带着"半删除"目录去 clone 会报 already exists and is not an empty directory。
# 因此删除后校验：失败重试一次（等 10s 让持有者关闭句柄），仍失败则报错退出。
# 注意：必须在克隆/更新逻辑之前定义（bash 按执行顺序解析函数）。
_rm_repo_dir() {
    [ ! -d "${GIT_LOCAL_DIR}" ] && return 0
    rm -rf "${GIT_LOCAL_DIR}" || true
    if [ -d "${GIT_LOCAL_DIR}" ]; then
        echo "警告: 首次删除 ${GIT_LOCAL_DIR} 未删净（可能有 .nfs* 残留或并发进程持有），10s 后重试..."
        sleep 10
        rm -rf "${GIT_LOCAL_DIR}" || true
        if [ -d "${GIT_LOCAL_DIR}" ]; then
            echo "错误: 无法删除 ${GIT_LOCAL_DIR}。请用 lsof +D 检查持有进程（NFS .nfs* 残留），处理后重跑。"
            exit 1
        fi
    fi
}

# 克隆或更新仓库
if [ -d "${GIT_LOCAL_DIR}/.git" ]; then
    echo "更新已有仓库..."
    cd "${GIT_LOCAL_DIR}"
    # 先尝试增量更新（fetch + reset）
    if git fetch origin --depth=1 2>/dev/null && \
       git reset --hard origin/main 2>/dev/null; then
        # reset --hard 不清理 untracked：上次推送失败残留的旧数据文件会被
        # 本次 git add 再次提交，把陈旧数据推回远端，故对目标路径做 clean
        git clean -fd "${GIT_TARGET_PATH}" 2>/dev/null || true
        echo "仓库更新成功"
    else
        # 增量更新失败（如远程被 force push 导致历史不相关），重新克隆
        echo "增量更新失败，正在重新克隆仓库..."
        cd /
        _rm_repo_dir
        git clone --depth=1 "${GIT_CLONE_URL}" "${GIT_LOCAL_DIR}"
        echo "重新克隆完成"
    fi
else
    echo "克隆仓库..."
    _rm_repo_dir
    git clone --depth=1 "${GIT_CLONE_URL}" "${GIT_LOCAL_DIR}"
fi

# 确保 origin 指向带认证地址（token 内嵌），使后续 fetch/push 不再要求输入账号。
# 兼容旧克隆：旧版本克隆/更新出来的 origin 可能是无 token 的 https 地址。
cd "${GIT_LOCAL_DIR}"
git remote set-url origin "${GIT_CLONE_URL}"

# 确保目标路径存在
mkdir -p "${GIT_LOCAL_DIR}/${GIT_TARGET_PATH}"

# 固化提交身份为 pllimax（仅作用于数据仓本地，不影响全局配置）。
# 必须在提交前设置：clone 出来的仓库会继承 CI 机器全局 user.name/email，
# 若不覆盖则提交作者可能是其他账号。
cd "${GIT_LOCAL_DIR}"
git config user.name "${GIT_USER_NAME}"
git config user.email "${GIT_USER_EMAIL}"
echo "提交身份: ${GIT_USER_NAME} <${GIT_USER_EMAIL}>"

# 仅上传本次实际收集的文件（清单驱动）：
# 1) 未在本次收集的旧文件不会推送，避免把 CI 机器上旧内容回退到 git 仓库的新提交上
# 2) 不使用 --delete，避免删除 Git 仓库中已存在但本地 SCRIPT_DIR 缺失的历史数据
#    （如换机器收集、或本地手动清理过某日期目录）
# 将本次收集文件清单拷贝到 git 工作目录（内部函数，正常与回退路径复用）。
# 清单 UPLOAD_LIST 保留到脚本退出（trap 清理），以便推送失败回退时重放。
_copy_upload_files() {
    if [ ! -s "${UPLOAD_LIST}" ]; then
        echo "警告: 本次未收集到任何文件，跳过拷贝。"
        return 0
    fi
    while IFS= read -r f; do
        [ -f "${f}" ] || continue
        rel="${f#${SCRIPT_DIR}/}"
        case "${rel}" in
            /*) continue ;;  # 不在 SCRIPT_DIR 下（理论不会发生），跳过
        esac
        dst="${GIT_LOCAL_DIR}/${GIT_TARGET_PATH}/${rel}"
        mkdir -p "$(dirname "${dst}")"
        cp -a "${f}" "${dst}"
    done < "${UPLOAD_LIST}"
}

# 带超时重试的推送：git push 超时/失败时，等待 UPLOAD_RETRY_DELAY 秒后重试，最多重试 UPLOAD_RETRY 次。
# 重试前会再次 fetch+rebase，处理重试期间远端并发更新（rebase 失败则中止，避免留下冲突状态）。
_push_with_retry() {
    local attempt=1
    local max_attempts=$((UPLOAD_RETRY + 1))
    while [ "${attempt}" -le "${max_attempts}" ]; do
        local rc=0
        if command -v timeout >/dev/null 2>&1; then
            timeout "${UPLOAD_TIMEOUT}" git push --force-with-lease origin HEAD 2>&1 || rc=$?
        else
            git push --force-with-lease origin HEAD 2>&1 || rc=$?
        fi
        if [ "${rc}" -eq 0 ]; then
            echo "上传成功!"
            return 0
        fi
        if [ "${attempt}" -ge "${max_attempts}" ]; then
            break
        fi
        echo "推送失败（第 ${attempt}/${max_attempts} 次），${UPLOAD_RETRY_DELAY} 秒后重试..."
        sleep "${UPLOAD_RETRY_DELAY}"
        if git fetch origin --depth=1 2>/dev/null; then
            git rebase origin/main 2>/dev/null || git rebase --abort 2>/dev/null || true
        fi
        attempt=$((attempt + 1))
    done
    echo "错误: 推送失败（已重试 ${UPLOAD_RETRY} 次）。本次数据保留在本地目录: ${GIT_LOCAL_DIR}"
    echo "      请稍后重试，或手动进入该目录执行: git pull --rebase && git push"
    return 1
}

echo "拷贝本次收集的文件到仓库..."
_copy_upload_files

# 提交并推送（并发安全）：
# 1) 提交基于最新远端（前面已 fetch + reset --hard origin/main）
# 2) 提交后推送前再次 fetch：若期间远端前进（他人并发推送），先 rebase 到最新，
#    避免推送被拒或覆盖；rebase 冲突时重新克隆并仅重放本次收集文件
# 3) 推送使用 --force-with-lease：仅当远端仍是本次 fetch 到的提交时才推送，
#    绝不 force 覆盖他人新提交（覆盖风险即在此被杜绝）
cd "${GIT_LOCAL_DIR}"
git add "${GIT_TARGET_PATH}/"

if git diff --cached --quiet; then
    echo "无变更，跳过提交。"
else
    git commit -m "update metrics data - ${DATES[0]}~${DATES[-1]}"

    # 推送前重取远端，检测并发推送；本地提交已是最新则 rebase 为 no-op
    if git fetch origin --depth=1 2>/dev/null; then
        git rebase origin/main 2>/dev/null || {
            # rebase 冲突（他人改动了本批次文件）：重新克隆，仅重放本次收集的文件
            echo "警告: rebase 冲突（远端存在并发更新），重新克隆后重放本次收集文件..."
            cd /
            _rm_repo_dir
            git clone --depth=1 "${GIT_CLONE_URL}" "${GIT_LOCAL_DIR}" || exit 1
            cd "${GIT_LOCAL_DIR}"
            # 重新克隆后需重新固化提交身份
            git config user.name "${GIT_USER_NAME}"
            git config user.email "${GIT_USER_EMAIL}"
            _copy_upload_files
            git add "${GIT_TARGET_PATH}/"
            git commit -m "update metrics data - ${DATES[0]}~${DATES[-1]}" || true
        }
    fi

    # 并发安全推送：fetch 之后他人若有新提交，--force-with-lease 会拒绝而非覆盖。
    # 上传超时/失败时自动重试（见 _push_with_retry）。
    _push_with_retry
fi

echo "========== 上传完成 =========="
