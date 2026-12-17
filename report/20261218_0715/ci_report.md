# NPU CI 执行监控（2026-12-17）
**生成时间**: 2026-12-18 07:15
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-17 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 154

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 867 个 | 失败 85 个 | 成功 Job 平均耗时 8.3min
- **Run 执行情况**: 成功 137 个 | 失败 17 个 | 成功 Run 平均耗时 17.0min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.3min | #50047243321 | [job link](https://github.com/sgl-project/sglang/actions/runs/50047243321/job/154285305630) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.5min | #50002589276 | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896659) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 31.4min | #50046663445 | [job link](https://github.com/sgl-project/sglang/actions/runs/50046663445/job/154287475690) |
| multimodal-gen-test-4-npu-a3 (0) | 26.4min | #50022011139 | [job link](https://github.com/sgl-project/sglang/actions/runs/50022011139/job/154249256399) |
| multimodal-gen-test-4-npu-a3 (0) | 26.2min | #50002589276 | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134462492) |
| multimodal-gen-test-1-npu-a3 (1) | 25.1min | #50022011139 | [job link](https://github.com/sgl-project/sglang/actions/runs/50022011139/job/154249256426) |
| multimodal-gen-test-4-npu-a3 (0) | 25.0min | #50047243321 | [job link](https://github.com/sgl-project/sglang/actions/runs/50047243321/job/154287818752) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.7min | #50047243321 | [job link](https://github.com/sgl-project/sglang/actions/runs/50047243321/job/154285305573) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.6min | #50047243321 | [job link](https://github.com/sgl-project/sglang/actions/runs/50047243321/job/154285305692) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 23.5min | #50002589276 | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134463023) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.3min | #49997471306 | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206015) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.3min | #49997471306 | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206035) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.5min | #49945513877 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713256) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.5min | #49945513877 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713317) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | #49945513877 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713319) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.4min | #49960597215 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181464) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | #49960597215 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181472) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.4min | #49960597215 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181503) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | #49945513877 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713345) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.3min | #49960597215 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181391) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 99 | 84 | 1 | 10 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200229) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 107 | 94 | 0 | 9 | 4 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 98 | 85 | 0 | 9 | 4 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 98 | 85 | 0 | 9 | 4 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 98 | 87 | 0 | 9 | 2 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 107 | 96 | 0 | 8 | 3 | - |
| extra-a-test-npu | 153 | 148 | 5 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154435672816)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154302976203)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293230960)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154246409486)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154190937022) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 3 | 2 | 0 | 1 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 3 | 2 | 0 | 1 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 6 | 5 | 0 | 1 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 6 | 5 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_kv_capability.py` | 14 | 13 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154190937022) |
| `dspark_npu_compact.py` | 13 | 12 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154246409486) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #49724814570<br>[#52524 [Feat] [CPU] graph: Allow skipping Dynamo guard evaluation on graph replay](https://github.com/sgl-project/sglang/pull/52524) | `ecao/skip_guard` | 51.0min | 5 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49724814570) |
| #50002589276<br>[#46208 [Feat] [NPU] multimodal: support mm_feature_transport=npu_ipc](https://github.com/sgl-project/sglang/pull/46208) | `feat/mm-feature-transport-npu-ipc` | 35.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50002589276) |
| #49806877431<br>[#50539 [Feat] tracing: Explain per-request prefill admission waits](https://github.com/sgl-project/sglang/pull/50539) | `feat/prefill-admission-events` | 33.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49806877431) |
| #49952308684<br>[#52715 [Fix] engine: Let the schedulers release in userspace on Engine.shutdown, and confirm their connection at startup](https://github.com/sgl-project/sglang/pull/52715) | `fix/engine-graceful-scheduler-shutdown` | 18.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49952308684) |
| #50006294404<br>[#58110 [Feat] xpu: Consolidate simple XPU enablements](https://github.com/sgl-project/sglang/pull/58110) | `xpu/weekly-simple-model-enablement-2026-12-14` | 18.6min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50006294404) |
| #50037125178<br>[#57840 [Perf] [NPU] dsa: Fuse indexer Q/K preprocessing with early TP query sharding](https://github.com/sgl-project/sglang/pull/57840) | `feat/npu-fused-indexer-prep` | 17.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50037125178) |
| #50081347906<br>[#58703 [Perf] [AMD] dsa: Add a 64-head FP8 sparse MLA prefill kernel for gfx950](https://github.com/sgl-project/sglang/pull/58703) | `amd/glm5-gfx950-sparse-mla-prefill` | 16.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50081347906) |
| #50023445032<br>[#56178 [Perf] [AMD] dflash: Kimi-K3.1 MI35x runtime master with draft KV and conv fusions](https://github.com/sgl-project/sglang/pull/56178) | `kevin/amd-rocm-runtime-defaults` | 15.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50023445032) |
| #49997471306<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 13.5min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49997471306) |
| #49945947106<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 11.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49945947106) |
| #49960597215<br>[#55543 [Feat] hicache: Store hybrid SWA models under unified L3 keys on Mooncake](https://github.com/sgl-project/sglang/pull/55543) | `feat/unified-l3-keys-hybrid-swa` | 9.1min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49960597215) |
| #49945513877<br>[#56306 [Perf] [AMD] muse-spark: Run the prefill FP8 GEMMs at the recipe's widths on hipBLASLt](https://github.com/sgl-project/sglang/pull/56306) | `skyopt/muse-prefill-fp8-hipblaslt` | 9.0min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49945513877) |
| #50022715660<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 8.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50022715660) |
| #49945979517<br>[#58655 [Perf] [AMD] dsa: Free decode memory for GLM-5.x DCP under PD](https://github.com/sgl-project/sglang/pull/58655) | `amd/glm5-dcp-decode-memory` | 7.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49945979517) |
| #50049715108<br>[#52714 [Perf] Scheduler: Retire out-of-window SWA rows when a prefill completes](https://github.com/sgl-project/sglang/pull/52714) | `swa-retire-after-prefill` | 7.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50049715108) |
| #50019944745<br>[#57840 [Perf] [NPU] dsa: Fuse indexer Q/K preprocessing with early TP query sharding](https://github.com/sgl-project/sglang/pull/57840) | `feat/npu-fused-indexer-prep` | 5.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50019944745) |
| #50052420332<br>[#58224 [Feat] [NVIDIA] megakernel: Register a spec's SGLang hooks only with --enable-nvidia-megakernel](https://github.com/sgl-project/sglang/pull/58224) | `megakernel-spec-register-hooks` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50052420332) |

---


## [Run #50081347906](https://github.com/sgl-project/sglang/actions/runs/50081347906)
- **分支**: `amd/glm5-gfx950-sparse-mla-prefill`
- **总耗时**: 16.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50081347906

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 导入 sglang.kernels.ops.layernorm 时 register_kernel 未定义，导致 NameError。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154435672816) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154436189556) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154436189721) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154436189733) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154436189744) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154436189959) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154436190119) |

- **extra-a-test-npu**: run_suite.py 导入 sglang.srt.utils 时触发 kernels/ops/layernorm/__init__.py 第65行调用 register_kernel，但该名称未定义，抛出 NameError，进程退出码1。
  链接: https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154435672816







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50081347906/job/154435672811) |


## [Run #50052420332](https://github.com/sgl-project/sglang/actions/runs/50052420332)
- **分支**: `megakernel-spec-register-hooks`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50052420332

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 导入 sglang.kernels.ops.layernorm 时 register_kernel 未定义，导致模块导入失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154302976203) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154303512831) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154303512887) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154303512894) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154303512905) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154303512955) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154303514390) |

- **extra-a-test-npu**: run_suite.py 导入 ci_utils 触发 kernels/ops/layernorm/__init__.py 第65行调用 register_kernel，但该名称未定义，抛出 NameError，进程退出码1。
  链接: https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154302976203







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50052420332/job/154302976295) |


## [Run #50049715108](https://github.com/sgl-project/sglang/actions/runs/50049715108)
- **分支**: `swa-retire-after-prefill`
- **总耗时**: 7.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50049715108

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 导入 sglang.kernels.ops.layernorm 时 register_kernel 未定义，导致模块导入失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293230960) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293639449) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293639511) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293639560) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293639565) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293639590) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293639930) |

- **extra-a-test-npu**: run_suite.py 导入 ci_utils 触发 kernels/ops/layernorm/__init__.py 第65行调用 register_kernel，但该名称未定义，抛出 NameError，进程退出码1，测试未开始执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293230960







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50049715108/job/154293230745) |


## [Run #50037125178](https://github.com/sgl-project/sglang/actions/runs/50037125178)
- **分支**: `feat/npu-fused-indexer-prep`
- **总耗时**: 17.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50037125178

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154252937866) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154252937896) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154250146869) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154250174643) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154250774143) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154250774179) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154250774195) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50037125178/job/154250774202) |


## [Run #50023445032](https://github.com/sgl-project/sglang/actions/runs/50023445032)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50023445032

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154203324227) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154203324327) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154203335358) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154203341009) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154202855640) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154202855941) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154203324355) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50023445032/job/154203324472) |


## [Run #50022715660](https://github.com/sgl-project/sglang/actions/runs/50022715660)
- **分支**: `UnlimitedOCR`
- **总耗时**: 8.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50022715660

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | NPU 单元测试 test_dspark_npu_compact.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154246409486) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247027953) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247028006) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247028062) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247028109) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247028110) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247028122) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247028167) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154247028172) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 6s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位根因。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154246409486









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50022715660/job/154246409502) |


## [Run #50019944745](https://github.com/sgl-project/sglang/actions/runs/50019944745)
- **分支**: `feat/npu-fused-indexer-prep`
- **总耗时**: 5.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50019944745

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.4min | 代码错误 | test_npu_kv_capability.py 单元测试失败（exit code 1），其余 NPU 用例均通过。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154190937022) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154191492190) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154191492265) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154191492280) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154191492338) |

- **extra-a-test-npu**: TIMINGS 显示仅 test_npu_kv_capability.py 失败（passed:false，耗时4s），其余13个用例全部通过；日志省略了具体 Traceback，需查看该用例的断言/异常输出定位。
  - 失败用例: npu_kv_capability.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154190937022





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50019944745/job/154190936984) |


## [Run #50006294404](https://github.com/sgl-project/sglang/actions/runs/50006294404)
- **分支**: `xpu/weekly-simple-model-enablement-2026-12-14`
- **总耗时**: 18.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50006294404

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.9min | 环境问题 | 作业在测试脚本执行前即结束，未生成任何测试日志，疑似 runner 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200229) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试未实际运行或日志未产出，属环境/基础设施问题，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200229

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154144746134) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154144746139) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200127) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200172) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200202) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200224) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50006294404/job/154145200254) |


## [Run #50002589276](https://github.com/sgl-project/sglang/actions/runs/50002589276)
- **分支**: `feat/mm-feature-transport-npu-ipc`
- **总耗时**: 35.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50002589276

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896825) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132513403) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132513976) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896556) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896651) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 12.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896656) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896659) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896689) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896690) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154132896767) |
| multimodal-gen-test-1-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134462221) |
| multimodal-gen-test-4-npu-a3 (1) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134462304) |
| multimodal-gen-test-1-npu-a3 (1) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134462319) |
| multimodal-gen-test-4-npu-a3 (0) | 26.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134462492) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 23.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134463023) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134463167) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134463226) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134463257) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50002589276/job/154134463365) |


## [Run #49997471306](https://github.com/sgl-project/sglang/actions/runs/49997471306)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 13.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49997471306

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.7min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行即结束，疑似 runner 环境/容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116205994) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.3min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206015) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206035) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.7min | 环境问题 | 作业未产生任何测试日志，测试脚本疑似未执行即退出，属环境/runner 问题。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206111) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无任何 Traceback 或测试输出，仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试阶段未生成日志，作业在 k8s 执行环节提前退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116205994

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略段可能含退出码 5 与 setUpClass 启动失败 Traceback，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206015

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段含真实失败原因，需查看完整日志（如 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206035

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅见 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试阶段未产出日志，疑似 runner 或容器启动异常导致用例未运行。
  链接: https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206111

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154115710821) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154115724016) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116205981) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49997471306/job/154116206047) |


## [Run #49960597215](https://github.com/sgl-project/sglang/actions/runs/49960597215)
- **分支**: `feat/unified-l3-keys-hybrid-swa`
- **总耗时**: 9.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49960597215

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.3min | 其他 | 日志被截断，缺少实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181391) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181402) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.4min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181464) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181472) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.4min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181503) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181540) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段未包含 Traceback/RuntimeError 等真实错误，需查看完整日志或 selected-test-logs artifact 才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181391

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段应含真正失败点（如退出码5/setUpClass server启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181402

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181464

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志（尤其 setUpClass/server 启动报错）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181472

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试输出，无法确认退出码 5 的具体 Traceback，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181503

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、artifact 上传与清理，无 Traceback/RuntimeError。退出码5表示 unittest 存在 errors，常见于 setUpClass 中 server 启动失败（host OOM 或进程被 SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153995181540

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153994845003) |
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49960597215/job/153994845104) |


## [Run #49952308684](https://github.com/sgl-project/sglang/actions/runs/49952308684)
- **分支**: `fix/engine-graceful-scheduler-shutdown`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49952308684

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294663541) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294663550) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294663553) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294663583) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294663588) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294663618) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294179853) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49952308684/job/154294179876) |


## [Run #49945979517](https://github.com/sgl-project/sglang/actions/runs/49945979517)
- **分支**: `amd/glm5-dcp-decode-memory`
- **总耗时**: 7.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49945979517

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945979517/job/153946425991) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945979517/job/153946426066) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945979517/job/153946426082) |




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49945979517/job/153945973305) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49945979517/job/153945978519) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49945979517/job/153946426053) |


## [Run #49945947106](https://github.com/sgl-project/sglang/actions/runs/49945947106)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 11.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49945947106

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153946473466) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153946473491) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153946473504) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153946473521) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153946473555) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153946473586) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153945989349) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49945947106/job/153945989355) |


## [Run #49945513877](https://github.com/sgl-project/sglang/actions/runs/49945513877)
- **分支**: `skyopt/muse-prefill-fp8-hipblaslt`
- **总耗时**: 9.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49945513877

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.9min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713206) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.5min | 其他 | 日志被截断，未见具体错误，仅见测试日志产物上传成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713256) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.5min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713317) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713319) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713345) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.9min | 环境问题 | 日志被截断，未见真实错误，仅见 artifact 上传与清理，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713365) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段应含实际失败原因（如退出码 5 对应的 unittest errors / server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713206

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段应含真实失败信息（如退出码5对应的 Traceback），需查看完整日志或 selected-test-logs 产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713256

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段确认是否为 setUpClass 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713317

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志（如退出码 5 对应的 Traceback/setUpClass server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713319

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713345

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError；退出码 5 提示 unittest errors，疑为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL），需查看被省略的测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944713365

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944340843) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49945513877/job/153944340864) |


## [Run #49806877431](https://github.com/sgl-project/sglang/actions/runs/49806877431)
- **分支**: `feat/prefill-admission-events`
- **总耗时**: 33.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49806877431

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49806877431/job/154021206394) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49806877431/job/154021206446) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49806877431/job/154021206465) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49806877431/job/154021206526) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49806877431/job/154021206535) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49806877431/job/154021206757) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49806877431/job/154020885246) |


## [Run #49724814570](https://github.com/sgl-project/sglang/actions/runs/49724814570)
- **分支**: `ecao/skip_guard`
- **总耗时**: 51.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49724814570

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.5min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/容器环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200615) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.2min | 环境问题 | 作业在测试日志生成前即结束，未找到 /tmp/test-logs/*.log，无实际测试输出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200661) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.7min | 环境问题 | 自托管 runner 的 k8s 容器拷贝校验失败，作业在启动阶段即中止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200696) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.0min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/容器环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200792) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.4min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200807) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无任何测试输出或 Traceback，仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未产生日志，作业在 k8s 执行阶段提前退出，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200615

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志仅显示 runner 启动、action 下载与清理，未出现任何测试执行或 Traceback；上传 artifact 时提示 /tmp/test-logs/*.log 不存在，说明测试阶段未产出日志，疑似容器/环境初始化异常导致作业提前结束。
  链接: https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200661

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: execCpToPod 对 /__w/_temp 的列表校验重试 15 次仍未收敛，pod 侧拷贝不完整，自定义容器实现失败，退出码 1；属 runner/基础设施问题，非用例代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200696

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未产出日志，作业提前退出，属环境/runner 侧问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200792

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中无任何测试输出或 Traceback，仅提示 /tmp/test-logs/*.log 未找到，说明测试阶段未运行或提前退出，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154012200807

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154011792646) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49724814570/job/154011805559) |


---
*Auto-generated by ci_monitor.py*