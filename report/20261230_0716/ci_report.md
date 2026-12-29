# NPU CI 执行监控（2026-12-29）
**生成时间**: 2026-12-30 07:16
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-29 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 145

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 918 个 | 失败 66 个 | 成功 Job 平均耗时 10.6min
- **Run 执行情况**: 成功 130 个 | 失败 15 个 | 成功 Run 平均耗时 17.6min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.4min | #52420370871 | [job link](https://github.com/sgl-project/sglang/actions/runs/52420370871/job/162160980383) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.1min | #52307231212 | [job link](https://github.com/sgl-project/sglang/actions/runs/52307231212/job/162179189574) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.8min | #52462914023 | [job link](https://github.com/sgl-project/sglang/actions/runs/52462914023/job/162296721902) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.7min | #52482280549 | [job link](https://github.com/sgl-project/sglang/actions/runs/52482280549/job/162366104837) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 30.8min | #52307231212 | [job link](https://github.com/sgl-project/sglang/actions/runs/52307231212/job/162181668359) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 30.3min | #52471034796 | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185881) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 29.3min | #52307231212 | [job link](https://github.com/sgl-project/sglang/actions/runs/52307231212/job/162179189504) |
| multimodal-gen-test-4-npu-a3 (0) | 29.2min | #52462914023 | [job link](https://github.com/sgl-project/sglang/actions/runs/52462914023/job/162299382600) |
| multimodal-gen-test-4-npu-a3 (0) | 28.9min | #52482280549 | [job link](https://github.com/sgl-project/sglang/actions/runs/52482280549/job/162368865510) |
| multimodal-gen-test-4-npu-a3 (0) | 28.8min | #52420370871 | [job link](https://github.com/sgl-project/sglang/actions/runs/52420370871/job/162163320640) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.5min | #52431056496 | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437906) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 16.5min | #52431056496 | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437939) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.0min | #52425172987 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171894018) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.9min | #52425172987 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893934) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.9min | #52425172987 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893950) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.9min | #52425172987 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893983) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.9min | #52425172987 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893995) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | #52425172987 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171894025) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.9min | #52276613365 | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140505) |
| extra-a-test-npu | 4.7min | #52376383262 | [job link](https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162005738221) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 99 | 90 | 6 | 2 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964168)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765927)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541703)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485564)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666152) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 99 | 92 | 4 | 2 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964210)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765929)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485645)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666103) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 101 | 91 | 5 | 1 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560963983)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765829)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541774)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485629)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666075) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 101 | 91 | 5 | 1 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964067)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765965)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541831)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485707)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666079) |
| extra-a-test-npu | 143 | 136 | 5 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162327798272)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162139641175)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093268406)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959302712)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162064552186) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 93 | 87 | 4 | 1 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964116)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541729)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485656)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666241) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 93 | 87 | 4 | 1 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964001)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541732)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485555)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666365) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11 | 9 | 1 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666153) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 11 | 9 | 1 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666208) |
| multimodal-gen-test-4-npu-a3 (1) | 10 | 9 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504449588) |
| multimodal-gen-test-4-npu-a3 (0) | 10 | 9 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504449511) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 11 | 10 | 0 | 1 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 9 | 8 | 0 | 1 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 9 | 8 | 0 | 1 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 10 | 9 | 0 | 1 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 12 | 11 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_ascend_backend.py` | 13 | 11 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959302712)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162064552186) |
| `npu_pool_configurator.py` | 11 | 10 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162139641175) |
| `npu_decode_resident_admission.py` | 10 | 9 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093268406) |
| `kimi_k31_prefill_cp.py` | 9 | 8 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162327798272) |
| `npu_pd_disaggregation.py` | 4 | 3 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140505) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #52471034796<br>[#61449 [Fix] [NPU] dsa: Prepare DSA prefill CP metadata on PP stages](https://github.com/sgl-project/sglang/pull/61449) | `codex/npu-dsa-pp-metadata` | 33.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52471034796) |
| #52442985100<br>[#61820 [Fix] [NPU] attention: Support long FP8 sparse KV tables and share PD decode capacity](https://github.com/sgl-project/sglang/pull/61820) | `fix/npu-fp8-long-source-budget` | 29.9min | 10 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52442985100) |
| #52535798966<br>[#62898 [Fix] disaggregation: Hold back each request's full window when decode has no retraction backup](https://github.com/sgl-project/sglang/pull/62898) | `oss-sync-88d345a5d3` | 22.6min | 5 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52535798966) |
| #52431056496 | `review/kv-c/static-canary-docs` | 22.1min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52431056496) |
| #52415926146 | `review/kv-c/static-canary-docs` | 21.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52415926146) |
| #52402126303<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 18.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52402126303) |
| #52276613365<br>[#45560 [Feat] elastic-ep: Support live serving and CUDA graph reuse during elastic EP scale-up](https://github.com/sgl-project/sglang/pull/45560) | `feat/elastic-ep-live-serving` | 18.0min | 2 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52276613365) |
| #52354868108<br>[#62127 [Fix] [NPU] attention: Refresh KV block tables across page boundaries in Ascend metadata glue graphs](https://github.com/sgl-project/sglang/pull/62127) | `wes/fix-npu-decode-page-table` | 17.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52354868108) |
| #52425172987 | `review/kv-c/static-canary-docs` | 13.4min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52425172987) |
| #52541447519<br>[#62898 [Fix] disaggregation: Hold back each request's full window when decode has no retraction backup](https://github.com/sgl-project/sglang/pull/62898) | `oss-sync-88d345a5d3` | 7.3min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52541447519) |
| #52472147587<br>[#55643 [Fix] startup: Commit overlap startup weights before FlashInfer autotune](https://github.com/sgl-project/sglang/pull/55643) | `devin/1796445435-startup-overlap-parity` | 7.2min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52472147587) |
| #52532844162<br>[#62586 [Feat] metrics: Split PD prefill engine wall time into forward, idle, resume, wrapup and other](https://github.com/sgl-project/sglang/pull/62586) | `oss-sync-782ba11ae3` | 7.1min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52532844162) |
| #52536381412<br>[#61820 [Fix] [NPU] attention: Support long FP8 sparse KV tables and share PD decode capacity](https://github.com/sgl-project/sglang/pull/61820) | `fix/npu-fp8-long-source-budget` | 6.3min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52536381412) |
| #52376383262<br>[#62448 [Refactor] speculative: Flatten EAGLE DraftWorker helpers onto ModelRunners](https://github.com/sgl-project/sglang/pull/62448) | `lsyin/flatten-eagle-draft-workers` | 5.6min | 3 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52376383262) |
| #52378414221<br>[#62471 [Fix] speculative: Fix EAGLE-family edge cases and clean up post-flatten helpers](https://github.com/sgl-project/sglang/pull/62471) | `lsyin/eagle-flatten-followups` | 5.5min | 3 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52378414221) |

---


## [Run #52541447519](https://github.com/sgl-project/sglang/actions/runs/52541447519)
- **分支**: `oss-sync-88d345a5d3`
- **总耗时**: 7.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52541447519

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.7min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/容器环境异常导致测试未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560963983) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.8min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964001) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.6min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行或提前退出，导致无日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964067) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.5min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/容器环境异常导致测试未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964116) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.9min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/容器环境异常导致测试未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964168) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.0min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/容器环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964210) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业直接进入 post cleanup，说明测试脚本未实际执行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560963983

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未实际运行或提前退出，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964001

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试执行输出或 Traceback；上传时提示 /tmp/test-logs/*.log 不存在，说明测试阶段未运行或未生成日志，属环境/流水线执行问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964067

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业直接进入 post cleanup，说明测试脚本未实际执行，属环境/runner 问题，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964116

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅有 runner 初始化与清理，未见测试脚本输出；上传产物时提示 /tmp/test-logs/*.log 不存在，说明测试未实际执行或提前退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964168

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅有 runner 初始化、action 下载与清理步骤，未见任何测试执行输出；上传产物时提示 /tmp/test-logs/*.log 不存在，说明测试脚本未产生日志，作业提前终止，属环境/基础设施问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560964210

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560404571) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52541447519/job/162560417091) |


## [Run #52536381412](https://github.com/sgl-project/sglang/actions/runs/52536381412)
- **分支**: `fix/npu-fp8-long-source-budget`
- **总耗时**: 6.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52536381412

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.0min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765829) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.6min | 环境问题 | 作业未产生测试日志，测试阶段疑似未正常执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765927) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.3min | 环境问题 | 作业未产生测试日志，测试阶段疑似未执行或提前失败，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765929) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.6min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行即结束，疑似 runner 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765965) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试执行或 Traceback 输出，说明测试脚本未真正运行，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765829

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“未找到 /tmp/test-logs/*.log，不上传产物”，无任何测试输出或 Traceback，说明测试脚本未运行或提前退出，属环境/执行异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765927

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“未找到 /tmp/test-logs/*.log”，无 Traceback/RuntimeError，无法定位具体失败；疑似 runner 环境或测试启动阶段异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765929

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中无 Traceback/RuntimeError，仅见 'No files were found with /tmp/test-logs/*.log'，说明测试阶段未产出日志，作业在 k8s 执行器阶段即结束，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557765965

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557205263) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52536381412/job/162557218748) |


## [Run #52535798966](https://github.com/sgl-project/sglang/actions/runs/52535798966)
- **分支**: `oss-sync-88d345a5d3`
- **总耗时**: 22.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52535798966

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.1min | 环境问题 | 作业未产生测试日志，测试阶段疑似未正常执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541703) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541722) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.1min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/容器环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541729) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.5min | 环境问题 | 作业未产生任何测试日志，测试阶段疑似未执行即结束，属环境/流水线问题。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541732) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.1min | 环境问题 | 作业未产生测试日志，测试脚本未实际运行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541774) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.1min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行即结束，疑似 runner 环境/容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541831) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试输出或 Traceback，且提示 /tmp/test-logs/*.log 未找到，说明测试脚本未运行或提前退出，属环境/执行异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541703


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示下载 action 后直接进入 post job cleanup，未出现任何测试输出；上传时提示 /tmp/test-logs/*.log 不存在，说明测试脚本未执行或容器启动失败，属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541729

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见 runner 初始化、action 下载与 post cleanup，未出现测试脚本输出；上传时提示 /tmp/test-logs/*.log 不存在，说明测试未真正运行或提前退出，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541732

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试阶段未执行或提前退出，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541774

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 action 下载与 k8s 清理，提示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试阶段未运行或容器未正常启动，属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541541831

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541039759) |
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52535798966/job/162541039841) |


## [Run #52532844162](https://github.com/sgl-project/sglang/actions/runs/52532844162)
- **分支**: `oss-sync-782ba11ae3`
- **总耗时**: 7.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52532844162

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.3min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485555) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.7min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似环境/runner 侧问题。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485564) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.0min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/容器环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485629) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.2min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/k8s 环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485645) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner 环境或测试执行异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485656) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.2min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 NPU 环境或 runner 异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485707) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试阶段未真正运行或日志未生成，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485555

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试输出或 Traceback，且提示 /tmp/test-logs/*.log 未找到，说明测试阶段未真正运行或提前退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485564

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无任何测试输出或 Traceback，仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未产生日志，作业提前结束，属环境/runner 侧问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485629

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 k8s index.js 执行后直接进入 Post job cleanup，提示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试阶段未真正执行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485645

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，作业直接进入清理阶段，说明测试脚本未正常执行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485656

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理，说明测试未实际执行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162531485707

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162530850389) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52532844162/job/162530851841) |


## [Run #52472147587](https://github.com/sgl-project/sglang/actions/runs/52472147587)
- **分支**: `devin/1796445435-startup-overlap-parity`
- **总耗时**: 7.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52472147587

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52472147587/job/162328338004) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52472147587/job/162328338017) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52472147587/job/162328338052) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52472147587/job/162328338057) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52472147587/job/162327930824) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52472147587/job/162327943977) |


## [Run #52471034796](https://github.com/sgl-project/sglang/actions/runs/52471034796)
- **分支**: `codex/npu-dsa-pp-metadata`
- **总耗时**: 33.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52471034796

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | NPU 单元测试 test_kimi_k31_prefill_cp.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162327798272) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185868) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185892) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328186018) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/hardware_backend/npu/test_kimi_k31_prefill_cp.py 的 passed 为 false（耗时 3 秒），其余 NPU 用例均通过，随后进程以 exit code 255 退出。需查看该用例的 Traceback 定位具体错误。
  - 失败用例: kimi_k31_prefill_cp.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162327798272




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162327800654) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 19.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185786) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185858) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185878) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 30.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185881) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52471034796/job/162328185903) |


## [Run #52442985100](https://github.com/sgl-project/sglang/actions/runs/52442985100)
- **分支**: `fix/npu-fp8-long-source-budget`
- **总耗时**: 29.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52442985100

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.3min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行或提前退出，导致无日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666075) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.4min | 环境问题 | 作业未产生测试日志，测试阶段疑似未执行或提前失败，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666079) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.9min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666103) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，未产出 /tmp/test-logs/*.log。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666152) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.9min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似环境/启动阶段失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666153) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666208) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.8min | 环境问题 | 作业未产生测试日志，测试阶段疑似未正常执行或提前退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666241) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.8min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似环境/runner 侧问题。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666365) |
| multimodal-gen-test-4-npu-a3 (0) | 2.4min | 环境问题 | 作业在测试执行前即结束，未生成 diffusion-failures 目录，无实际测试错误日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504449511) |
| multimodal-gen-test-4-npu-a3 (1) | 2.4min | 环境问题 | 日志中未出现测试执行或错误堆栈，仅见 artifact 未找到与清理信息，无法定位具体失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504449588) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504450537) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504450560) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504450665) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504450676) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504450763) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中仅见 runner 初始化与清理，未出现任何测试执行输出或 Traceback；上传步骤提示 /tmp/test-logs/*.log 未找到，说明测试阶段未运行或未生成日志，属环境/执行异常，非用例收集问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666075

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“未找到 /tmp/test-logs/*.log”，无 Traceback/RuntimeError，无法定位具体失败；疑似测试脚本未运行或日志未生成，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666079

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未产出日志，作业提前退出，属环境/runner 问题而非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666103

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明用例脚本未正常执行或提前失败（退出码5，多为 setUpClass 阶段 server 启动失败，如 host OOM/SIGKILL），需查看被省略的中间日志确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666152

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 日志中无 Traceback 或 RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试未真正运行或提前退出，属环境/runner 侧问题，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666153

- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业直接进入清理阶段；结合退出码 5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666208

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中未见 Traceback/RuntimeError 等真实错误，仅提示 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试脚本未产出日志，疑似环境或 runner 侧异常导致用例未运行。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666241

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中无 Traceback/RuntimeError，仅见 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试阶段未产出任何日志，属环境或 runner 执行异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501666365

- **multimodal-gen-test-4-npu-a3 (0)**: 日志仅显示 runner 初始化、action 下载与清理，未见 Traceback/RuntimeError；上传产物时提示 diffusion-failures/ 不存在，说明测试未产出失败用例，疑似环境或前置步骤异常导致作业提前终止。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504449511

- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，缺少 unittest 输出与 Traceback；仅显示 diffusion-failures/ 无文件可上传，作业在清理阶段结束，需查看完整日志确认 server 启动或 OOM 等真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162504449588






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501094157) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52442985100/job/162501128587) |


## [Run #52431056496](https://github.com/sgl-project/sglang/actions/runs/52431056496)
- **分支**: `review/kv-c/static-canary-docs`
- **总耗时**: 22.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52431056496

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.5min | 其他 | 日志被截断，缺少实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437906) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 16.5min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437939) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、artifact 上传与清理阶段，未包含测试执行或 Traceback/RuntimeError；需查看被省略的中间日志确认退出码 5 的具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437906

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；缺少测试执行与退出码 5 的 Traceback，无法定位具体失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437939

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162190621621) |
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162190621636) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437922) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437948) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437966) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52431056496/job/162191437969) |


## [Run #52425172987](https://github.com/sgl-project/sglang/actions/runs/52425172987)
- **分支**: `review/kv-c/static-canary-docs`
- **总耗时**: 13.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52425172987

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893934) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893950) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893983) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893995) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171894018) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171894025) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；缺少测试执行段与退出码 5 的 Traceback，无法定位具体失败原因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893934

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、测试日志 artifact 上传成功及 post job 清理，均正常；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893950

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893983

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171893995

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传成功及 post job 清理，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段日志确认失败点。
  链接: https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171894018

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171894025

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171036246) |
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52425172987/job/162171042099) |


## [Run #52415926146](https://github.com/sgl-project/sglang/actions/runs/52415926146)
- **分支**: `review/kv-c/static-canary-docs`
- **总耗时**: 21.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52415926146

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | NPU 单元测试 test_npu_pool_configurator.py 失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162139641175) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_pool_configurator.py 的 passed 为 false（耗时 3s），其余用例均通过；随后进程以 exit code 255 退出。日志未给出具体 Traceback，需查看该用例的详细输出以定位断言或异常。
  - 失败用例: npu_pool_configurator.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162139641175

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162139660647) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162140632210) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162140632289) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162140632295) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162140632324) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162140632335) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52415926146/job/162140632373) |


## [Run #52402126303](https://github.com/sgl-project/sglang/actions/runs/52402126303)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52402126303

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093268406) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162096479966) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162096480050) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_decode_resident_admission.py 的 passed 为 false（耗时 4s），其余用例均通过，随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093268406



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093268392) |
| sgl-router-build-aarch64 / Build sgl-router | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093415068) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093809027) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093809028) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093809030) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52402126303/job/162093809098) |


## [Run #52378414221](https://github.com/sgl-project/sglang/actions/runs/52378414221)
- **分支**: `lsyin/eagle-flatten-followups`
- **总耗时**: 5.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52378414221

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 其他 | 作业在运行第78个测试时被外部取消，非测试本身失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52378414221/job/162012700018) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.2min | 环境问题 | 测试日志未生成，作业在用例执行阶段失败且无任何测试输出 | [job link](https://github.com/sgl-project/sglang/actions/runs/52378414221/job/162013243815) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52378414221/job/162013243861) |

- **extra-a-test-npu**: 日志显示前77个测试均通过，第78个测试 test_fp4_moe_methods.py 刚开始即出现 'The operation was canceled.'，随后进入清理阶段，属于作业被取消（可能超时或手动取消），未见代码或环境错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52378414221/job/162012700018

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 Node 弃用警告，随后提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志，疑似 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52378414221/job/162013243815

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52378414221/job/162013243861

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52378414221/job/162012700145) |


## [Run #52376383262](https://github.com/sgl-project/sglang/actions/runs/52376383262)
- **分支**: `lsyin/flatten-eagle-draft-workers`
- **总耗时**: 5.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52376383262

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 其他 | 作业在第80/97个用例执行时被外部取消，非测试失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162005738221) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.1min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似测试进程未正常启动或被终止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162006389708) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.1min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162006389785) |

- **extra-a-test-npu**: 前79个用例均通过（OK），第80个 test_online_mxfp4_loading.py 刚开始运行即出现 'The operation was canceled'，随后进入清理阶段，属作业被取消/中断，非代码或精度问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162005738221

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示上传 /tmp/test-logs/*.log 时无文件，说明测试脚本未产生输出；结合退出码5，可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），需查看被省略的中间日志确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162006389708

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中未见 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志，可能 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL）或容器环境异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162006389785

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52376383262/job/162005738354) |


## [Run #52354868108](https://github.com/sgl-project/sglang/actions/runs/52354868108)
- **分支**: `wes/fix-npu-decode-page-table`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52354868108

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU attention 单元测试 test_npu_ascend_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959302712) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py passed=false（耗时5s），其余 NPU 单测均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看该文件具体报错定位。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959302712

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959367039) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959913698) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959913723) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959913744) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959913804) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959913835) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52354868108/job/161959913840) |


## [Run #52276613365](https://github.com/sgl-project/sglang/actions/runs/52276613365)
- **分支**: `feat/elastic-ep-live-serving`
- **总耗时**: 18.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52276613365

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 失败，导致作业以退出码 255 结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162064552186) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140505) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过，随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162064552186

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为正常步骤（下载 action、上传 selected-test-logs、post job cleanup），无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140505

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162064553060) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140326) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140416) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140424) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140454) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52276613365/job/162065140528) |


---
*Auto-generated by ci_monitor.py*