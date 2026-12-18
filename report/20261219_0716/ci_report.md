# NPU CI 执行监控（2026-12-18）
**生成时间**: 2026-12-19 07:16
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-18 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 141

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 994 个 | 失败 48 个 | 成功 Job 平均耗时 10.3min
- **Run 执行情况**: 成功 131 个 | 失败 10 个 | 成功 Run 平均耗时 18.7min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 44.5min | #50220789988 | [job link](https://github.com/sgl-project/sglang/actions/runs/50220789988/job/154967989797) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 41.6min | #50201011065 | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568473) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 40.2min | #50244499171 | [job link](https://github.com/sgl-project/sglang/actions/runs/50244499171/job/154965608255) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.6min | #50220789988 | [job link](https://github.com/sgl-project/sglang/actions/runs/50220789988/job/154966348021) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.6min | #50308051763 | [job link](https://github.com/sgl-project/sglang/actions/runs/50308051763/job/155179820382) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.5min | #50305742961 | [job link](https://github.com/sgl-project/sglang/actions/runs/50305742961/job/155178115826) |
| multimodal-gen-test-4-npu-a3 (0) | 33.6min | #50249619359 | [job link](https://github.com/sgl-project/sglang/actions/runs/50249619359/job/154985985952) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.2min | #50244499171 | [job link](https://github.com/sgl-project/sglang/actions/runs/50244499171/job/154966908763) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.3min | #50249619359 | [job link](https://github.com/sgl-project/sglang/actions/runs/50249619359/job/154984440734) |
| multimodal-gen-test-4-npu-a3 (0) | 29.8min | #50305742961 | [job link](https://github.com/sgl-project/sglang/actions/runs/50305742961/job/155180335025) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | #50243607449 | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443877) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | #50236180241 | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847173) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.4min | #50243607449 | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443999) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.3min | #50236180241 | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847211) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | #50218370190 | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252671) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.5min | #50094216440 | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933491) |
| extra-a-test-npu | 5.2min | #50133694299 | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588065767) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.4min | #50137459424 | [job link](https://github.com/sgl-project/sglang/actions/runs/50137459424/job/154699208158) |
| extra-a-test-npu | 2.1min | #50262220225 | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029155680) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.9min | #50262220225 | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707828) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 107 | 101 | 1 | 5 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252671) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 107 | 102 | 0 | 5 | 0 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 100 | 94 | 0 | 5 | 1 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 100 | 96 | 0 | 4 | 0 | - |
| extra-a-test-npu | 136 | 133 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029155680)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588065767)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824470453) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 103 | 99 | 0 | 3 | 1 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 103 | 98 | 1 | 2 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933491) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 16 | 13 | 0 | 3 | 0 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16 | 13 | 0 | 3 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 11 | 9 | 0 | 2 | 0 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 11 | 9 | 0 | 2 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 12 | 10 | 0 | 2 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 12 | 10 | 0 | 2 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 12 | 11 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_glm53_flash_layer_split.py` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029155680) |
| `npu_deepseek_v2_attention_mla.py` | 8 | 7 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588065767) |
| `paged_experts_kernels_npu.py` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252671) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #50201011065 | `feat/megamoe_single` | 46.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50201011065) |
| #50133694299<br>[#52616 [Perf] [NPU] dcp: packed rank-major KV read, gather prime, and chunked context gathers](https://github.com/sgl-project/sglang/pull/52616) | `npu-dcp-packed-gather-prefetch` | 31.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50133694299) |
| #50218370190 | `feat/npu/paged-experts` | 29.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50218370190) |
| #50262220225 | `glm53-split_layer` | 25.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50262220225) |
| #50243607449<br>[#57978 [Feat] WeightCache: Coordinate snapshot selection, load validation, and publication across ranks](https://github.com/sgl-project/sglang/pull/57978) | `codex/lightweight-snapshot-coordinator` | 17.9min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50243607449) |
| #50236180241<br>[#48578 [Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578) | `glm4x` | 15.7min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50236180241) |
| #50241522268<br>[#43851 [Feat] [NVIDIA] dsv4.1: [1/N] Add packed FP4 Main KV storage for Hopper.](https://github.com/sgl-project/sglang/pull/43851) | `feat/dsv41-packed-main-kv` | 10.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50241522268) |
| #50094216440 | `glm53-split_layer` | 9.1min | 2 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50094216440) |
| #49745024913<br>[#36072 [Refactor] [NPU] stream: centralize stream management](https://github.com/sgl-project/sglang/pull/36072) | `feature/issue-1104-stream-refactor` | 7.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49745024913) |
| #50137459424<br>[#50078 [Feat] [AMD] deterministic: Allow the dsa attention backend for GLM-5.3-Flash on gfx950](https://github.com/sgl-project/sglang/pull/50078) | `rocm-deterministic-allow-dsa` | 5.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50137459424) |

---


## [Run #50262220225](https://github.com/sgl-project/sglang/actions/runs/50262220225)
- **分支**: `glm53-split_layer`
- **总耗时**: 25.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50262220225

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.1min | 代码错误 | NPU 单元测试 test_npu_glm53_flash_layer_split.py 失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029155680) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707740) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707752) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707798) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707809) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707828) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707855) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707865) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/mem_cache/test_npu_glm53_flash_layer_split.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_glm53_flash_layer_split.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029155680








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029167761) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50262220225/job/155029707787) |


## [Run #50243607449](https://github.com/sgl-project/sglang/actions/runs/50243607449)
- **分支**: `codex/lightweight-snapshot-coordinator`
- **总耗时**: 17.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50243607449

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | 其他 | 日志被截断，未见具体错误信息，仅显示测试日志产物上传成功并正常清理。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443877) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443999) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的中间日志定位真实失败原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443877

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443999

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962032663) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962032731) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443933) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443941) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443949) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50243607449/job/154962443976) |


## [Run #50241522268](https://github.com/sgl-project/sglang/actions/runs/50241522268)
- **分支**: `feat/dsv41-packed-main-kv`
- **总耗时**: 10.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50241522268

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154991020285) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154991020288) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154991020313) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154991020317) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154991020349) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154991020365) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154990618097) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50241522268/job/154990618127) |


## [Run #50236180241](https://github.com/sgl-project/sglang/actions/runs/50236180241)
- **分支**: `glm4x`
- **总耗时**: 15.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50236180241

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847173) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.3min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847211) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试执行与退出码 5 的真实 Traceback，需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847173

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试失败原因，无法据此判定。
  链接: https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847211

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963476240) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963476259) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847000) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847024) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847092) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50236180241/job/154963847126) |


## [Run #50218370190](https://github.com/sgl-project/sglang/actions/runs/50218370190)
- **分支**: `feat/npu/paged-experts`
- **总耗时**: 29.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50218370190

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252671) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154882537614) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154882537631) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154882537664) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154882537733) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154882537737) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略部分才含失败信息，需查看完整日志或 selected-test-logs 产物确认。
  - 失败用例: paged_experts_kernels_npu.py, paged_experts_kernels_npu.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252671






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154880946350) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154880946619) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252589) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252615) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252642) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252663) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252680) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 27.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252684) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154881252752) |
| multimodal-gen-test-4-npu-a3 (1) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154882537304) |
| multimodal-gen-test-4-npu-a3 (0) | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50218370190/job/154882537367) |


## [Run #50201011065](https://github.com/sgl-project/sglang/actions/runs/50201011065)
- **分支**: `feat/megamoe_single`
- **总耗时**: 46.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50201011065

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963063121) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963063138) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963063228) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963063285) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961234957) |
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961235082) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568352) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568368) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 19.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568372) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 25.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568378) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 41.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568473) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568483) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 28.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568497) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154961568547) |
| multimodal-gen-test-1-npu-a3 (1) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963062702) |
| multimodal-gen-test-4-npu-a3 (1) | 25.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963062726) |
| multimodal-gen-test-1-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963062745) |
| multimodal-gen-test-4-npu-a3 (0) | 29.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963062788) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50201011065/job/154963063186) |


## [Run #50137459424](https://github.com/sgl-project/sglang/actions/runs/50137459424)
- **分支**: `rocm-deterministic-allow-dsa`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50137459424

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50137459424/job/154699208041) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50137459424/job/154699208136) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50137459424/job/154699208141) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50137459424/job/154699208158) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50137459424/job/154698592138) |


## [Run #50133694299](https://github.com/sgl-project/sglang/actions/runs/50133694299)
- **分支**: `npu-dcp-packed-gather-prefetch`
- **总耗时**: 31.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50133694299

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | NPU 单元测试 test_npu_deepseek_v2_attention_mla.py 失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588065767) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/modules/test_npu_deepseek_v2_attention_mla.py 的 passed 为 false（耗时 5s），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_deepseek_v2_attention_mla.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588065767

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588092719) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682180) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682236) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682258) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682362) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682422) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 20.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682444) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682606) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50133694299/job/154588682635) |


## [Run #50094216440](https://github.com/sgl-project/sglang/actions/runs/50094216440)
- **分支**: `glm53-split_layer`
- **总耗时**: 9.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50094216440

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 导入 sglang.kernels.ops.layernorm 时 register_kernel 未定义，导致模块导入失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824470453) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933401) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933426) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933435) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933466) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933470) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.5min | 环境问题 | NPU 资源不足导致作业 Pod 准入失败，测试未启动 | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933491) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933516) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933565) |

- **extra-a-test-npu**: run_suite.py 导入 ci_utils 触发 sglang.kernels.ops 加载，layernorm/__init__.py 第65行调用 register_kernel 时抛出 NameError，进程以退出码1结束，测试未开始执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824470453






- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: Pod 被拒绝：请求 4 张 huawei.com/ascend-1980 卡，但可用为 0（UnexpectedAdmissionError），jobPod 未创建，后续步骤全部失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824933491



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50094216440/job/154824512571) |


## [Run #49745024913](https://github.com/sgl-project/sglang/actions/runs/49745024913)
- **分支**: `feature/issue-1104-stream-refactor`
- **总耗时**: 7.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49745024913

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49745024913/job/154967520738) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49745024913/job/154967520763) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49745024913/job/154967520785) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49745024913/job/154967520821) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49745024913/job/154967520843) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49745024913/job/154967520853) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49745024913/job/154967044825) |


---
*Auto-generated by ci_monitor.py*