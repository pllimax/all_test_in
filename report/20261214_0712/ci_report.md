# NPU CI 执行监控（2026-12-13）
**生成时间**: 2026-12-14 07:12
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-13 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 122

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 576 个 | 失败 22 个 | 成功 Job 平均耗时 5.9min
- **Run 执行情况**: 成功 114 个 | 失败 8 个 | 成功 Run 平均耗时 11.8min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 31.9min | #49097648875 | [job link](https://github.com/sgl-project/sglang/actions/runs/49097648875/job/151043131858) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.4min | #49066584741 | [job link](https://github.com/sgl-project/sglang/actions/runs/49066584741/job/150930559632) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | #49097648875 | [job link](https://github.com/sgl-project/sglang/actions/runs/49097648875/job/151042084973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | #49009574231 | [job link](https://github.com/sgl-project/sglang/actions/runs/49009574231/job/150745606713) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | #48749844523 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102114392) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | #48993613127 | [job link](https://github.com/sgl-project/sglang/actions/runs/48993613127/job/150694025871) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | #49066584741 | [job link](https://github.com/sgl-project/sglang/actions/runs/49066584741/job/150930559646) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | #49053335405 | [job link](https://github.com/sgl-project/sglang/actions/runs/49053335405/job/150887631717) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | #49096901551 | [job link](https://github.com/sgl-project/sglang/actions/runs/49096901551/job/151026268082) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | #49081126653 | [job link](https://github.com/sgl-project/sglang/actions/runs/49081126653/job/150976471485) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | #49069858849 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992558) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | #49069858849 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992562) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.3min | #49069858849 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992594) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.2min | #49069858849 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992549) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.2min | #49069858849 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992553) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | #49069858849 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992595) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.0min | #49005150555 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291868) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | #49005150555 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291912) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | #49005148128 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251657) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.0min | #49005148128 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251690) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-a-test-npu | 122 | 118 | 4 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49064274305/job/150922970401)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723427049)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `dspark_npu_worker_lifecycle.py` | 7 | 5 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |
| `static-True-False-False-2` | 2 | 0 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |
| `compact-False-False-False-2` | 2 | 0 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |
| `compact-True-False-False-1` | 2 | 0 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |
| `compact-True-False-True-2` | 2 | 0 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |
| `compact-True-True-True-2` | 2 | 0 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |
| `npu_dcp.py` | 8 | 7 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49064274305/job/150922970401) |
| `dspark_npu_compact.py` | 5 | 4 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723427049) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #49064274305<br>[#44321 [Perf] [NPU] DSA: Enable token sharding with DCP KV gathering](https://github.com/sgl-project/sglang/pull/44321) | `npu-dcp-token-shard-kv-gather` | 14.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49064274305) |
| #48749844523<br>[#56617 Revert "[Perf] multimodal: Hash large feature leaves on all cores"](https://github.com/sgl-project/sglang/pull/56617) | `revert-55539-mick/mm-digest-parallel-blake3` | 14.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48749844523) |
| #49002802542<br>[#56519 [Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | `perf/dspark-host-cpu-and-bubbles` | 11.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49002802542) |
| #49069858849<br>[#57401 [Fix] deps: Replace orjson with meteorjson to avoid its unpatched RCE](https://github.com/sgl-project/sglang/pull/57401) | `mainline/orjson-to-meteorjson` | 9.2min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49069858849) |
| #49005150555<br>[#55543 [Feat] hicache: Store hybrid SWA models under unified L3 keys on Mooncake](https://github.com/sgl-project/sglang/pull/55543) | `feat/unified-l3-keys-hybrid-swa` | 8.8min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49005150555) |
| #49005148128<br>[#54989 [Fix] mamba: Preserve prompt-tail checkpoints after prefix forks](https://github.com/sgl-project/sglang/pull/54989) | `fix/mamba-branch-tail-checkpoint` | 8.8min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49005148128) |
| #49060201038<br>[#55301 [Feat] mem_cache: Size post-capture KV headroom from a measured worst-shape replay (1/6)](https://github.com/sgl-project/sglang/pull/55301) | `yuwei/kv-auto-1-post-capture-headroom` | 8.0min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49060201038) |
| #48750350674<br>[#55741 [Fix] mem_cache: Avoid evicting the nearest Mamba state above a stateless fork](https://github.com/sgl-project/sglang/pull/55741) | `fix/mamba-path-cap-unaligned-fork` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750350674) |

---


## [Run #49069858849](https://github.com/sgl-project/sglang/actions/runs/49069858849)
- **分支**: `mainline/orjson-to-meteorjson`
- **总耗时**: 9.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49069858849

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.2min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992549) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.2min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992553) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | 其他 | 日志被截断，未见真实错误，无法确定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992558) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | 环境问题 | 日志中未见明确错误，作业在清理阶段正常结束，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992562) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.3min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992594) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992595) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992549

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中间省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5多为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992553

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志仅显示 artifact 上传成功和 post job 清理，中间省略部分含实际测试输出；退出码5提示 unittest errors（可能 setUpClass 中 server 启动失败），但缺少 Traceback 证据，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992558

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅显示 artifact 上传成功和 post job cleanup，无 Traceback 或退出码信息；关键错误位于省略的中间部分，无法据此判定具体原因，建议查看完整日志中 unittest 退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992562

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志被省略，仅见artifact上传和清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992594

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940992595

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940753781) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49069858849/job/150940753794) |


## [Run #49064274305](https://github.com/sgl-project/sglang/actions/runs/49064274305)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 14.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49064274305

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | test_npu_dcp.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/49064274305/job/150922970401) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/attention/test_npu_dcp.py 的 passed 为 false（耗时 5 秒），其余 NPU 单测均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_dcp.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49064274305/job/150922970401

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49064274305/job/150922970398) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49064274305/job/150923166729) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49064274305/job/150923166738) |


## [Run #49060201038](https://github.com/sgl-project/sglang/actions/runs/49060201038)
- **分支**: `yuwei/kv-auto-1-post-capture-headroom`
- **总耗时**: 8.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49060201038

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.2min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035440) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.3min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035479) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.3min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035483) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.0min | 环境问题 | 日志中未见测试失败的具体错误，作业在清理阶段正常结束，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035561) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅覆盖作业初始化、artifact 上传和 post-job 清理，均正常结束；中间省略部分才可能含退出码5及setUpClass/server启动错误，需查看完整日志确认是否host OOM或进程被SIGKILL。
  链接: https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035440

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035479

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分显示 artifact 上传成功、post job cleanup 正常，无 Traceback。真实失败点在被省略的中间测试日志中，需结合退出码 5 与 selected-test-logs 产物确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035483

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅为 runner 初始化、artifact 上传和 post job cleanup，均正常完成，无 Traceback 或退出码信息。失败点位于省略的测试执行段，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150910035561

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150909833986) |
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49060201038/job/150909834044) |


## [Run #49005150555](https://github.com/sgl-project/sglang/actions/runs/49005150555)
- **分支**: `feat/unified-l3-keys-hybrid-swa`
- **总耗时**: 8.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49005150555

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291864) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.0min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291868) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291912) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.9min | 环境问题 | 日志中未见明确错误，但作业失败疑为测试阶段 server 启动失败导致 unittest errors | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291927) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志止于 Post job cleanup，测试执行段被省略，未见 Traceback/RuntimeError 或退出码 5 相关记录；需查看省略的中间日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291864

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291868

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM、进程被SIGKILL）。需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291912

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志被截断，仅见 artifact 上传与清理，无 Traceback。按退出码 5 推断为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题，需查看完整测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731291927

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731021601) |
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49005150555/job/150731021629) |


## [Run #49005148128](https://github.com/sgl-project/sglang/actions/runs/49005148128)
- **分支**: `fix/mamba-branch-tail-checkpoint`
- **总耗时**: 8.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49005148128

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | 环境问题 | 日志被截断，无法看到真实错误，但作业在测试阶段失败且退出码5提示setUpClass中sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251657) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.0min | 其他 | 日志被截断，未见真实错误，仅显示测试日志工件上传成功，无法判定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251690) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | 环境问题 | 日志中未见测试失败错误，作业实际正常完成并上传了测试日志产物 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251704) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.0min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传成功与清理，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251722) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中间省略，仅见artifact上传和清理，无Traceback。退出码5表明unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM、进程被SIGKILL）。需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251657

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分为 runner 初始化、action 下载、artifact 上传（873字节）及 post job 清理，均正常；中间省略段可能含退出码5与 Traceback，但未提供，无法确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251690

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示测试日志产物成功上传、Post job cleanup 正常执行，无 Traceback/RuntimeError/退出码5等失败证据；仅存在 Node.js 弃用警告。失败原因可能被中间省略部分隐藏，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251704

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，未出现 Traceback/RuntimeError 或退出码 5 的测试输出；中间省略部分可能含真实错误，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731251722

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731034206) |
| extra-a-test-npu | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49005148128/job/150731034359) |


## [Run #49002802542](https://github.com/sgl-project/sglang/actions/runs/49002802542)
- **分支**: `perf/dspark-host-cpu-and-bubbles`
- **总耗时**: 11.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49002802542

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.3min | 代码错误 | test_dspark_npu_compact.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723427049) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 6 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723427049

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723427099) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723719074) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723719089) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723719141) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49002802542/job/150723719194) |


## [Run #48750350674](https://github.com/sgl-project/sglang/actions/runs/48750350674)
- **分支**: `fix/mamba-path-cap-unaligned-fork`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750350674

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448513

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750350674/job/151014448492) |


## [Run #48749844523](https://github.com/sgl-project/sglang/actions/runs/48749844523)
- **分支**: `revert-55539-mick/mm-digest-parallel-blake3`
- **总耗时**: 14.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48749844523

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102113994

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102114371) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102114392) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102114393) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102114394) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749844523/job/151102116439) |


---
*Auto-generated by ci_monitor.py*