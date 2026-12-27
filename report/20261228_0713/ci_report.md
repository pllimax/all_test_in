# NPU CI 执行监控（2026-12-27）
**生成时间**: 2026-12-28 07:13
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-27 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 123

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 710 个 | 失败 34 个 | 成功 Job 平均耗时 8.7min
- **Run 执行情况**: 成功 114 个 | 失败 9 个 | 成功 Run 平均耗时 14.0min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.4min | #52072062776 | [job link](https://github.com/sgl-project/sglang/actions/runs/52072062776/job/161023662272) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.6min | #52045762961 | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908414) |
| multimodal-gen-test-4-npu-a3 (0) | 29.0min | #52072062776 | [job link](https://github.com/sgl-project/sglang/actions/runs/52072062776/job/161025071856) |
| multimodal-gen-test-4-npu-a3 (0) | 26.7min | #52103010960 | [job link](https://github.com/sgl-project/sglang/actions/runs/52103010960/job/161127061102) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 26.3min | #52045762961 | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908431) |
| multimodal-gen-test-1-npu-a3 (1) | 24.8min | #52072062776 | [job link](https://github.com/sgl-project/sglang/actions/runs/52072062776/job/161025071842) |
| multimodal-gen-test-4-npu-a3 (1) | 24.3min | #52072062776 | [job link](https://github.com/sgl-project/sglang/actions/runs/52072062776/job/161025071838) |
| multimodal-gen-test-1-npu-a3 (0) | 23.7min | #52072062776 | [job link](https://github.com/sgl-project/sglang/actions/runs/52072062776/job/161025071851) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.5min | #52072062776 | [job link](https://github.com/sgl-project/sglang/actions/runs/52072062776/job/161023662235) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.4min | #52045762961 | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908370) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.4min | #52121112933 | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166581061) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.7min | #51977666651 | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707209990) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.3min | #52036287058 | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945063) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | #52065414269 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393389) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | #52065414269 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393408) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.8min | #52065414269 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393450) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | #52065414269 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393378) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.7min | #52065414269 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393480) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.6min | #52065414269 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393373) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | #52083167819 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944018) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 78 | 72 | 2 | 0 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166581061)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945063) |
| extra-a-test-npu | 121 | 118 | 1 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983621224) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 78 | 72 | 1 | 0 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707209990) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_pd_disaggregation.py` | 4 | 2 | 2 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166581061)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945063) |
| `npu_ascend_gdn_backend.py` | 7 | 6 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983621224) |
| `npu_dp_attention.py` | 4 | 3 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707209990) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #52045762961<br>[#55497 [Perf] [NPU] qwen3.8-27b: Optimize attention and MTP prefill](https://github.com/sgl-project/sglang/pull/55497) | `feat/npu-cann-flash-attn` | 36.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52045762961) |
| #52036287058<br>[#61073 [Perf] multimodal/cache: Generalize image preprocess caching across VLM processors](https://github.com/sgl-project/sglang/pull/61073) | `mick/mm-preprocess-cache-generic` | 19.3min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52036287058) |
| #52121112933<br>[#61881 [Feat] mem_cache/disagg: Add hybrid SWA KV pools, PD SWA admission, and KV-events DP hosts](https://github.com/sgl-project/sglang/pull/61881) | `feat/swa-kv-pd-infra` | 18.7min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52121112933) |
| #51977666651 | `oss-sync-940a8b2b5f` | 15.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51977666651) |
| #52065414269<br>[#61976 [Refactor] scheduler: Extract MultimodalRequestProcessor from request receiver](https://github.com/sgl-project/sglang/pull/61976) | `lsyin/receiver-structural-refactor` | 10.2min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52065414269) |
| #52083167819<br>[#51423 [Metrics] radixcache: add counters for prefix missing hits due to missing swa tails](https://github.com/sgl-project/sglang/pull/51423) | `radix-swa-tail-miss-metrics` | 9.2min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52083167819) |
| #52083125797<br>[#35074 [AMD] Perf dsv4 enable heterogeneous AITER FHMoE](https://github.com/sgl-project/sglang/pull/35074) | `feat/dsv4-fhmoe` | 9.1min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52083125797) |
| #51981508043<br>[#37208 [Perf] scheduler: Order the merged decode batch longest KV first on SM103 trtllm_mha](https://github.com/sgl-project/sglang/pull/37208) | `agentx-upstream/mha-adaptive-scheduler-clean-20260830` | 5.5min | 7 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51981508043) |
| #52064944713<br>[#61976 [Refactor] scheduler: Extract MultimodalRequestProcessor from request receiver](https://github.com/sgl-project/sglang/pull/61976) | `lsyin/receiver-structural-refactor` | 5.2min | 7 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52064944713) |

---


## [Run #52121112933](https://github.com/sgl-project/sglang/actions/runs/52121112933)
- **分支**: `feat/swa-kv-pd-infra`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52121112933

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.4min | 环境问题 | 日志被截断，未见具体错误，但作业在测试阶段失败且退出码5，疑似setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166581061) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中间省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，常见于setUpClass时server启动失败（如host OOM/SIGKILL），需查看完整日志确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166581061

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166191552) |
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166191596) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166580918) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166580955) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166580989) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166581006) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52121112933/job/161166581035) |


## [Run #52083167819](https://github.com/sgl-project/sglang/actions/runs/52083167819)
- **分支**: `radix-swa-tail-miss-metrics`
- **总耗时**: 9.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52083167819

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | 环境问题 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944018) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944019) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.0min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944072) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.8min | 环境问题 | 作业未产生测试日志，测试阶段疑似未执行或提前失败，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944078) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944084) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.8min | 环境问题 | 作业未产生测试日志，测试阶段疑似未正常执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944090) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError，无法定位具体失败原因，需查看完整日志中退出码 5 对应的错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944018

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944019

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行与退出码 5 的 Traceback，无法定位具体失败原因，需查看完整日志中 setUpClass/server 启动报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944072

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，说明测试脚本未生成日志，作业在测试阶段前/中异常退出，缺少 Traceback 等真实错误，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944078

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944084

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“未找到 /tmp/test-logs/*.log，无 artifact 上传”，随后直接进入 post job cleanup，未见任何测试输出或 Traceback，说明测试脚本未运行或提前退出，属环境/执行异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044944090

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044646824) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52083167819/job/161044655954) |


## [Run #52083125797](https://github.com/sgl-project/sglang/actions/runs/52083125797)
- **分支**: `feat/dsv4-fhmoe`
- **总耗时**: 9.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52083125797

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833013) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.9min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833026) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实错误信息，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833036) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.9min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833090) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833013

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833026

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError；需查看被省略的测试执行段及退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833036

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post job 清理，均成功；中间省略段应含实际失败信息（如退出码5对应的 unittest errors），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833090

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044518972) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044518980) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833040) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52083125797/job/161044833075) |


## [Run #52065414269](https://github.com/sgl-project/sglang/actions/runs/52065414269)
- **分支**: `lsyin/receiver-structural-refactor`
- **总耗时**: 10.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52065414269

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393373) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393378) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393389) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393408) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.8min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393450) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393480) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post job 清理，均成功；缺少测试执行段与 Traceback/退出码，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393373

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError；失败原因需查看被省略的测试执行段。
  链接: https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393378

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post job 清理，均正常；中间省略段应含实际失败点（退出码5可能为 setUpClass 阶段 server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393389

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post job 清理，均成功；失败原因位于被省略的中间日志（如用例退出码5对应的 Traceback），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393408

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码 5 的上下文，无法定位根因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393450

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError 或退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988393480

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988097577) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52065414269/job/160988097636) |


## [Run #52064944713](https://github.com/sgl-project/sglang/actions/runs/52064944713)
- **分支**: `lsyin/receiver-structural-refactor`
- **总耗时**: 5.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52064944713

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 环境问题 | 作业在运行 test_npu_dsv4_rope.py 时被外部取消，非用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986461886) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.3min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757920) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.2min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，未产出任何日志文件。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757954) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.2min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757976) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.2min | 环境问题 | 作业在测试阶段未产生任何测试日志，疑似 NPU 环境/容器启动异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757993) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.2min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/k8s 环境异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757998) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.2min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 NPU 环境或 runner 异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986758033) |

- **extra-a-test-npu**: 前序 64/94 用例均通过，第 65 个用例运行中出现 Triton 不支持回退 CPU 的警告后，日志显示 'The operation was canceled'，随后清理进程，属作业被取消/环境中断，非代码或精度问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986461886

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未正常执行或提前退出，疑似 runner/容器环境异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757920

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未正常执行或提前退出（退出码5对应 unittest errors，常见于 setUpClass 阶段 server 启动失败），属环境/启动类问题，需查看被省略的中间日志确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757954

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中未见任何测试执行输出，仅提示 /tmp/test-logs/*.log 未找到，随后直接进入 Post job cleanup，说明测试脚本未运行或容器内测试进程异常退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757976

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中无 Traceback/RuntimeError，仅见 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post cleanup，说明测试脚本未正常产出日志，疑为 runner/容器环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757993

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未产出日志，作业提前结束，属环境/runner 侧问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986757998

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理，说明测试脚本未真正运行，属环境/runner 问题而非代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986758033

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52064944713/job/160986470459) |


## [Run #52045762961](https://github.com/sgl-project/sglang/actions/runs/52045762961)
- **分支**: `feat/npu-cann-flash-attn`
- **总耗时**: 36.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52045762961

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | NPU 单元测试 test_npu_ascend_gdn_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983621224) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_gdn_backend.py 的 passed 为 false（耗时 7s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_ascend_gdn_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983621224

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983621285) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908358) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908370) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908386) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908409) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908414) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 26.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908431) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908487) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52045762961/job/160983908549) |


## [Run #52036287058](https://github.com/sgl-project/sglang/actions/runs/52036287058)
- **分支**: `mick/mm-preprocess-cache-generic`
- **总耗时**: 19.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52036287058

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.3min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945063) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志（如退出码 5 对应的 Traceback/setUpClass 报错）。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945063

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894584183) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894587337) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945086) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945103) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945117) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945132) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52036287058/job/160894945154) |


## [Run #51981508043](https://github.com/sgl-project/sglang/actions/runs/51981508043)
- **分支**: `agentx-upstream/mha-adaptive-scheduler-clean-20260830`
- **总耗时**: 5.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51981508043

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 其他 | 作业在第74/94个测试脚本启动后被外部取消，非测试失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719060803) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.2min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420031) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.3min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似测试进程异常退出或未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420050) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.3min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 NPU 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420064) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.3min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似测试进程异常退出或未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420078) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.3min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 NPU 环境或 runner 侧异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420113) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.2min | 环境问题 | 测试日志未生成，作业在运行测试脚本阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420171) |

- **extra-a-test-npu**: 前73个脚本均通过（含13个unittest OK），第74个test_npu_gptq_kernels.py刚开始执行即出现'The operation was canceled'，随后清理进程，属作业被取消/超时中断，无代码报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719060803

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中未见测试执行输出，仅提示 /tmp/test-logs/*.log 未找到，无 Traceback；结合退出码 5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420031

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业直接进入清理阶段，说明测试脚本未正常运行或提前崩溃，属环境/执行异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420050

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理，说明测试脚本未实际执行，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420064

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何 Traceback/RuntimeError 记录，说明测试脚本未正常产出日志，可能为 setUpClass 阶段 server 启动失败（如 host OOM/SIGKILL）导致进程异常退出，属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420078

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，作业在 k8s 执行阶段后直接进入清理，说明测试未真正运行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420113

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即失败；结合退出码5，可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），但日志被截断无法确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719420171

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51981508043/job/160719060810) |


## [Run #51977666651](https://github.com/sgl-project/sglang/actions/runs/51977666651)
- **分支**: `oss-sync-940a8b2b5f`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51977666651

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.7min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707209990) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707209990

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160706868352) |
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160706868480) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707209940) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707209963) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707210011) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707210061) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51977666651/job/160707210095) |


---
*Auto-generated by ci_monitor.py*