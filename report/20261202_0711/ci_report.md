# NPU CI 执行监控（2026-12-01）
**生成时间**: 2026-12-02 07:08
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-01 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 12

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 141 个 | 失败 4 个 | 成功 Job 平均耗时 14.2min
- **Run 执行情况**: 成功 8 个 | 失败 4 个 | 成功 Run 平均耗时 46.3min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 37.7min | #46645842521 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409010) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 35.7min | #46645842521 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017625) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.7min | #46641483937 | [job link](https://github.com/sgl-project/sglang/actions/runs/46641483937/job/142662710899) |
| multimodal-gen-test-4-npu-a3 (1) | 32.8min | #46645842521 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639408816) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.2min | #46571000867 | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487980635) |
| multimodal-gen-test-4-npu-a3 (1) | 32.0min | #46645989567 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940682) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 30.8min | #46645989567 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142663728631) |
| extra-b-test-2-npu-a3 / run (1) | 28.8min | #46571000867 | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487979385) |
| extra-b-test-2-npu-a3 / run (1) | 28.2min | #46603814351 | [job link](https://github.com/sgl-project/sglang/actions/runs/46603814351/job/142496673738) |
| multimodal-gen-test-1-npu-a3 (1) | 27.9min | #46645989567 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940578) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 35.6min | #46570814785 | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469499) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 33.6min | #46645842521 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017525) |
| multimodal-gen-test-4-npu-a3 (0) | 26.9min | #46645989567 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940586) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 9.2min | #46571000867 | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978388) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 12 | 9 | 2 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017525)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469499) |
| multimodal-gen-test-4-npu-a3 (0) | 6 | 5 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940586) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_moonlight_16b_a3b_bf16_1p_gsm8k.py` | 3 | 1 | 2 | [extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017525)<br>[extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469499) |
| `minimax_h3_t2va_2npu` | 3 | 2 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940586) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #46645989567<br>[#50330 [CI] [NPU] diffusion: Install MindIE-SD and switch the MiniMax-H3 T2VA test to RainFusion](https://github.com/sgl-project/sglang/pull/50330) | `feat/mindiesd-ci-integration` | 96.7min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46645989567) |
| #46645842521<br>[#48034 [Fix] function_call: Parse null and exponent numbers in Gemma4 tool calls](https://github.com/sgl-project/sglang/pull/48034) | `main` | 83.2min | 1 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46645842521) |
| #46570814785<br>[#53724 [Feat] [NPU] dsv4: Adapt to support the cache layer-split feature](https://github.com/sgl-project/sglang/pull/53724) | `dsv4_split` | 63.8min | 1 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46570814785) |
| #46571000867 | `sgl-kernel-npu-refactor` | 12.6min | 1 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46571000867) |

---


## [Run #46645989567](https://github.com/sgl-project/sglang/actions/runs/46645989567)
- **分支**: `feat/mindiesd-ci-integration`
- **总耗时**: 96.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46645989567

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 26.9min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 工件，但日志省略了真实错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940586) |

- **multimodal-gen-test-4-npu-a3 (0)**: 作业退出码5表示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。日志中段被省略，未见Traceback，仅见上传diffusion-failures-npu-2-part0-2.zip工件，需查看该工件确认具体错误。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940586

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142638799908) |
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142638800202) |
| multimodal-gen-test-1-npu-a3 (1) | 27.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940578) |
| multimodal-gen-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940623) |
| multimodal-gen-test-4-npu-a3 (1) | 32.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940682) |
| extra-b-test-2-npu-a3 / run (0) | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940802) |
| extra-b-test-4-npu-a3 / run (0) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940808) |
| extra-b-test-4-npu-a3 / run (1) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940823) |
| extra-b-test-1-npu-a3 / run (1) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940892) |
| extra-b-test-16-npu-a3 / run (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940893) |
| extra-b-test-8-npu-a3 / run (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640940902) |
| extra-b-test-2-npu-a3 / run (1) | 26.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640941007) |
| extra-b-test-1-npu-a3 / run (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142640941283) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142663728137) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142663728281) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 30.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142663728631) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142663728658) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142683470849) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645989567/job/142683470877) |


## [Run #46645842521](https://github.com/sgl-project/sglang/actions/runs/46645842521)
- **分支**: `main`
- **总耗时**: 83.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46645842521

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 33.6min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017525) |

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志中段被省略，未显示Traceback/RuntimeError。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL）。需查看artifact中selected-test-logs确认具体异常。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017525

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142636910196) |
| multimodal-gen-test-1-npu-a3 (1) | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639408675) |
| multimodal-gen-test-1-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639408731) |
| multimodal-gen-test-4-npu-a3 (1) | 32.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639408816) |
| multimodal-gen-test-4-npu-a3 (0) | 37.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409010) |
| extra-b-test-2-npu-a3 / run (0) | 26.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409106) |
| extra-b-test-16-npu-a3 / run (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409187) |
| extra-b-test-2-npu-a3 / run (1) | 26.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409206) |
| extra-b-test-8-npu-a3 / run (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409228) |
| extra-b-test-1-npu-a3 / run (1) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409272) |
| extra-b-test-4-npu-a3 / run (1) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409280) |
| extra-b-test-1-npu-a3 / run (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409307) |
| extra-b-test-4-npu-a3 / run (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142639409401) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017596) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 35.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017625) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46645842521/job/142664017682) |


## [Run #46571000867](https://github.com/sgl-project/sglang/actions/runs/46571000867)
- **分支**: `sgl-kernel-npu-refactor`
- **总耗时**: 12.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46571000867

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 9.2min | 环境问题 | 日志被截断，无法看到真实错误，但作业在测试阶段失败并上传了日志工件 | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978388) |

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 可见日志仅含 runner 初始化、action 下载、工件上传和清理，中间省略部分包含实际测试执行。退出码 5 提示 unittest 存在 errors，常见于 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看省略段 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978388

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487976582) |
| multimodal-gen-test-4-npu-a3 (0) | 25.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487977434) |
| multimodal-gen-test-1-npu-a3 (1) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487977516) |
| extra-b-test-16-npu-a3 / run (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487977822) |
| multimodal-gen-test-1-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978387) |
| extra-b-test-1-npu-a3 / run (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978412) |
| extra-b-test-1-npu-a3 / run (1) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978550) |
| extra-b-test-2-npu-a3 / run (0) | 24.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978586) |
| extra-b-test-8-npu-a3 / run (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978679) |
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978692) |
| extra-b-test-4-npu-a3 / run (1) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487978770) |
| multimodal-gen-test-4-npu-a3 (1) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487979178) |
| extra-b-test-4-npu-a3 / run (0) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487979309) |
| extra-b-test-2-npu-a3 / run (1) | 28.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487979385) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487980635) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 26.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487981126) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46571000867/job/142487981335) |


## [Run #46570814785](https://github.com/sgl-project/sglang/actions/runs/46570814785)
- **分支**: `dsv4_split`
- **总耗时**: 63.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46570814785

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 35.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469499) |

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 作业在artifact上传后正常清理，中间省略部分应含测试失败Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认具体异常。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469499

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142382669414) |
| Recommend tests from coverage | 2.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142382669467) |
| multimodal-gen-test-4-npu-a3 (1) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338044) |
| multimodal-gen-test-4-npu-a3 (0) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338068) |
| extra-b-test-4-npu-a3 / run (0) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338316) |
| extra-b-test-4-npu-a3 / run (1) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338350) |
| extra-b-test-16-npu-a3 / run (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338359) |
| extra-b-test-1-npu-a3 / run (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338390) |
| extra-b-test-1-npu-a3 / run (1) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338414) |
| extra-b-test-2-npu-a3 / run (1) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338440) |
| extra-b-test-8-npu-a3 / run (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338476) |
| extra-b-test-2-npu-a3 / run (0) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142384338519) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469482) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 26.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469500) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46570814785/job/142393469543) |


---
*Auto-generated by ci_monitor.py*