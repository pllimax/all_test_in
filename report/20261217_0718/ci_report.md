# NPU CI 执行监控（2026-12-16）
**生成时间**: 2026-12-17 07:18
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-16 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 180

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1130 个 | 失败 104 个 | 成功 Job 平均耗时 8.9min
- **Run 执行情况**: 成功 156 个 | 失败 24 个 | 成功 Run 平均耗时 19.7min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 56.2min | #49748074516 | [job link](https://github.com/sgl-project/sglang/actions/runs/49748074516/job/153289132168) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.7min | #49704630539 | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826219) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.6min | #49735178362 | [job link](https://github.com/sgl-project/sglang/actions/runs/49735178362/job/153227902947) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.1min | #49765977251 | [job link](https://github.com/sgl-project/sglang/actions/runs/49765977251/job/153367168881) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.4min | #49691842205 | [job link](https://github.com/sgl-project/sglang/actions/runs/49691842205/job/153202794145) |
| multimodal-gen-test-4-npu-a3 (0) | 32.6min | #49691842205 | [job link](https://github.com/sgl-project/sglang/actions/runs/49691842205/job/153204261638) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.5min | #49702911746 | [job link](https://github.com/sgl-project/sglang/actions/runs/49702911746/job/153105266457) |
| multimodal-gen-test-4-npu-a3 (0) | 32.1min | #49702911746 | [job link](https://github.com/sgl-project/sglang/actions/runs/49702911746/job/153106987237) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 31.5min | #49625859181 | [job link](https://github.com/sgl-project/sglang/actions/runs/49625859181/job/152837483094) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 31.4min | #49735178362 | [job link](https://github.com/sgl-project/sglang/actions/runs/49735178362/job/153229430135) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.5min | #49695254858 | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476287) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.6min | #49721005713 | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941163) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | #49721005713 | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941211) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.5min | #49721005713 | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941231) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.5min | #49743821260 | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228041) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.8min | #49688429083 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332762) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.8min | #49688429083 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332827) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | #49688429083 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332833) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | #49688429083 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332894) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | #49643382345 | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135243) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 136 | 118 | 1 | 11 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698198121) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 136 | 121 | 0 | 12 | 3 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 131 | 114 | 2 | 9 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228041)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100318) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 131 | 118 | 1 | 9 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100381) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 128 | 120 | 1 | 3 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999317) |
| extra-a-test-npu | 176 | 173 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49765127579/job/153309911257)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285191006)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153141995212) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 128 | 118 | 0 | 3 | 7 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 11 | 7 | 0 | 3 | 1 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 11 | 7 | 0 | 3 | 1 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 8 | 5 | 0 | 2 | 1 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8 | 5 | 0 | 2 | 1 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 7 | 4 | 0 | 2 | 1 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 7 | 4 | 0 | 2 | 1 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 7 | 5 | 0 | 1 | 1 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_ascend_dsv4_backend_unit.py` | 21 | 20 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49765127579/job/153309911257) |
| `npu_update_weights_from_tensor.py` | 7 | 6 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698198121) |
| `npu_gptq_moe.py` | 7 | 6 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100318) |
| `npu_hicache_mha.py` | 10 | 9 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100381) |
| `npu_cudagraph_backend_capture.py` | 3 | 2 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228041) |
| `npu_pd_disaggregation.py` | 8 | 7 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999317) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #49765127579<br>[#54400 [Feat] [NPU] deepseek-v4.1: Support interleaved prefill context parallelism](https://github.com/sgl-project/sglang/pull/54400) | `12011` | 83.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49765127579) |
| #49704630539 | `feat/mm-feature-transport-npu-ipc` | 39.7min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49704630539) |
| #49522209920<br>[#50785 [Feat] api.v1: Add opt-in administrative Shutdown RPC](https://github.com/sgl-project/sglang/pull/50785) | `feat/api-v1-shutdown-rpc` | 27.3min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49522209920) |
| #49739322556<br>[#56529 [Fix] deepseek-v4.1: Recompute MoE shard counts for eager SWA tails](https://github.com/sgl-project/sglang/pull/56529) | `fix/dsv41-eager-swa-moe-counts` | 20.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49739322556) |
| #49491545373 | `pr/dsa-tail` | 19.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49491545373) |
| #49736088259<br>[#56577 [Perf] [NVIDIA] mhc: Add SM103a TMA HC-mix and Sinkhorn decode kernel](https://github.com/sgl-project/sglang/pull/56577) | `perf/sm103-mhc-hc-mix-and-post-v5` | 18.9min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49736088259) |
| #49587887726<br>[#57032 [Perf] startup: Add --flashinfer-autotune-mode (tune/replay/off) with ReplayCoverage](https://github.com/sgl-project/sglang/pull/57032) | `cold-start-jit-opt` | 18.4min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49587887726) |
| #49743821260<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 17.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49743821260) |
| #49777417907<br>[#52717 [Fix] cuda_graph: Release captured graphs before tearing down distributed state](https://github.com/sgl-project/sglang/pull/52717) | `fix/release-graphs-before-dist-teardown` | 16.7min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49777417907) |
| #49695254858<br>[#58575 [CI] [Intel] xeon: Load cached models offline while keeping datasets online](https://github.com/sgl-project/sglang/pull/58575) | `xeon-ci-offline-cached-models` | 15.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49695254858) |
| #49721005713<br>[#45751 [Feat] moe: Integrate EvenMoE and retire native Waterfill/LPLB](https://github.com/sgl-project/sglang/pull/45751) | `feat/evenmoe-integration` | 13.7min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49721005713) |
| #49688429083<br>[#57928 [Perf] multimodal: Preprocess Qwen-VL videos on one thread off the event loop](https://github.com/sgl-project/sglang/pull/57928) | `qwen-vl-video-decode-executor` | 11.6min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49688429083) |
| #49754331028<br>[#54707 [Perf] dspark: Fuse RMSNorm+MXFP8 quantization and zero-copy commit-KV projection](https://github.com/sgl-project/sglang/pull/54707) | `pr-ft1-agg-first-token` | 11.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49754331028) |
| #49643382345<br>[#57119 [Feat] scheduler: Skip the unfinished chunked prefill for a pass while other requests are admitted](https://github.com/sgl-project/sglang/pull/57119) | `lsyin/policy-park` | 11.3min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49643382345) |
| #49757812455<br>[#54707 [Perf] dspark: Fuse RMSNorm+MXFP8 quantization and zero-copy commit-KV projection](https://github.com/sgl-project/sglang/pull/54707) | `pr-ft1-agg-first-token` | 11.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49757812455) |
| #49707692797<br>[#52427 [Feat] [NPU] deepseek-v4.1: Capture low-ratio sources and attention in the prefill graph](https://github.com/sgl-project/sglang/pull/52427) | `dsv41-a5-graph` | 10.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49707692797) |
| #49505749664 | `feat/granite-4.2-npu` | 7.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49505749664) |
| #49724506693 | `npu/cosmos3-nano-reasoner-test` | 6.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49724506693) |
| #49727787862<br>[#55555 [Perf] mamba: Add an opt-in prompt-end checkpoint at checkpoint level 2](https://github.com/sgl-project/sglang/pull/55555) | `mick/mamba-l2-prompt-end-checkpoint` | 6.3min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49727787862) |
| #49701723481<br>[#53221 [Refactor] [Ascend] deepseek-v4: Separate device layout and checkpoint handling from the shared model](https://github.com/sgl-project/sglang/pull/53221) | `dsv41-refactor-1126` | 6.3min | 17 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49701723481) |
| #49729313788<br>[#57155 [Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | `opt/mxfp4_w4a8` | 5.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49729313788) |
| #49566292099 | `feat/prefill-admission-events` | 5.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49566292099) |
| #49681191182<br>[#57371 [Perf] vision: Pick the fastest attention kernel per shape by timing it](https://github.com/sgl-project/sglang/pull/57371) | `mick/vit-attention-auto` | 5.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49681191182) |
| #49453852671<br>[#47436 [Fix] model-loader: Honor explicit target loaders for object-store models](https://github.com/sgl-project/sglang/pull/47436) | `fix/s3-modelexpress-loader` | 5.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49453852671) |

---


## [Run #49777417907](https://github.com/sgl-project/sglang/actions/runs/49777417907)
- **分支**: `fix/release-graphs-before-dist-teardown`
- **总耗时**: 16.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49777417907

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370972583) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370972625) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370972690) |




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370400791) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370420915) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370972564) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370972565) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49777417907/job/153370972569) |


## [Run #49765127579](https://github.com/sgl-project/sglang/actions/runs/49765127579)
- **分支**: `12011`
- **总耗时**: 83.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49765127579

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_dsv4_backend_unit.py 失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49765127579/job/153309911257) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49765127579/job/153310514798) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49765127579/job/153310514891) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_dsv4_backend_unit.py 的 passed 为 false（耗时 5s），其余用例均通过；随后进程以 exit code 255 退出，说明该用例执行出错导致作业失败。
  - 失败用例: npu_ascend_dsv4_backend_unit.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49765127579/job/153309911257



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49765127579/job/153309947978) |


## [Run #49762991944](https://github.com/sgl-project/sglang/actions/runs/49762991944)
- **分支**: `feat/amazon-ergo-wave3a-flashinfer-prims-ts`
- **总耗时**: 34.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49762991944

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 32.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153303175709) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 32.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153303175751) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153303175882) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 32.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153303175883) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 32.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153303175903) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 32.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153303176131) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153302604430) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49762991944/job/153302604444) |


## [Run #49757812455](https://github.com/sgl-project/sglang/actions/runs/49757812455)
- **分支**: `pr-ft1-agg-first-token`
- **总耗时**: 11.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49757812455

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 导入 sglang.kernels.ops.gemm 时 register_kernel 未定义，导致 NameError。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285191006) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285624136) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285624258) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285624283) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285624307) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285624448) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285624532) |

- **extra-a-test-npu**: run_suite.py 导入 ci_utils 触发 kernels/ops/gemm/__init__.py 执行 register_kernel(...)，但该名称未定义，抛出 NameError，进程退出码 1。
  链接: https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285191006







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49757812455/job/153285190895) |


## [Run #49754331028](https://github.com/sgl-project/sglang/actions/runs/49754331028)
- **分支**: `pr-ft1-agg-first-token`
- **总耗时**: 11.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49754331028

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49754331028/job/153274050234) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49754331028/job/153274050239) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49754331028/job/153274050241) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49754331028/job/153274050275) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49754331028/job/153274050325) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49754331028/job/153274050396) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49754331028/job/153273551108) |


## [Run #49743821260](https://github.com/sgl-project/sglang/actions/runs/49743821260)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 17.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49743821260

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.5min | 其他 | 日志被截断，未见具体错误，仅显示测试日志产物上传成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228041) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及清理等正常步骤，无 Traceback/RuntimeError/退出码信息；需查看被省略的中间日志确认失败点。
  - 失败用例: npu_cudagraph_backend_capture.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228041

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153238793972) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153238793986) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239227961) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228027) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228058) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228157) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49743821260/job/153239228164) |


## [Run #49739322556](https://github.com/sgl-project/sglang/actions/runs/49739322556)
- **分支**: `fix/dsv41-eager-swa-moe-counts`
- **总耗时**: 20.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49739322556

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49739322556/job/153225013404) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49739322556/job/153225013431) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49739322556/job/153224681551) |
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49739322556/job/153224681633) |


## [Run #49736088259](https://github.com/sgl-project/sglang/actions/runs/49736088259)
- **分支**: `perf/sm103-mhc-hc-mix-and-post-v5`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49736088259

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.3min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999317) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段可能含真实错误（如 setUpClass 启动 server 失败、退出码 5），需完整日志确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999317

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213614870) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213615016) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999281) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999304) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999325) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999399) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49736088259/job/153213999408) |


## [Run #49729313788](https://github.com/sgl-project/sglang/actions/runs/49729313788)
- **分支**: `opt/mxfp4_w4a8`
- **总耗时**: 5.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49729313788

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49729313788/job/153191921114) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49729313788/job/153191921166) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49729313788/job/153191921181) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49729313788/job/153191921185) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49729313788/job/153191546415) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49729313788/job/153191546580) |


## [Run #49727787862](https://github.com/sgl-project/sglang/actions/runs/49727787862)
- **分支**: `mick/mamba-l2-prompt-end-checkpoint`
- **总耗时**: 6.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49727787862

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980277) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.1min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980293) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.1min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980315) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980333) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.2min | 其他 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980345) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.1min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980384) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行与 Traceback/退出码信息，无法定位失败原因，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980277

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 artifact 上传成功和 post job cleanup，无 Traceback/RuntimeError；失败原因在省略的中间段，需查看完整日志（如退出码5对应的 setUpClass 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980293

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980315

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均正常；中间省略段可能含真实错误，需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980333

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，无 Traceback/RuntimeError/退出码 5 等错误；需查看被省略的中间测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980345

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才可能含 Traceback/退出码 5 的根因，需提供完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186980384

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186578653) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49727787862/job/153186586184) |


## [Run #49724506693](https://github.com/sgl-project/sglang/actions/runs/49724506693)
- **分支**: `npu/cosmos3-nano-reasoner-test`
- **总耗时**: 6.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49724506693

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49724506693/job/153201944677) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49724506693/job/153201944726) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49724506693/job/153201944773) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49724506693/job/153201944792) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 4.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49724506693/job/153201944870) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49724506693/job/153201944887) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49724506693/job/153201524232) |


## [Run #49721005713](https://github.com/sgl-project/sglang/actions/runs/49721005713)
- **分支**: `feat/evenmoe-integration`
- **总耗时**: 13.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49721005713

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941163) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941211) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.5min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941231) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常；中间省略段可能含真实失败原因（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941163

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；失败原因位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941211

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行段与 Traceback/退出码，无法判断是 server 启动失败还是其他错误，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941231

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164495931) |
| extra-a-test-npu | 3.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164495966) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941135) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941159) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49721005713/job/153164941397) |


## [Run #49707692797](https://github.com/sgl-project/sglang/actions/runs/49707692797)
- **分支**: `dsv41-a5-graph`
- **总耗时**: 10.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49707692797

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49707692797/job/153122969928) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49707692797/job/153122969936) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49707692797/job/153120723756) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49707692797/job/153120727661) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49707692797/job/153121074886) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49707692797/job/153121074900) |


## [Run #49704630539](https://github.com/sgl-project/sglang/actions/runs/49704630539)
- **分支**: `feat/mm-feature-transport-npu-ipc`
- **总耗时**: 39.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49704630539

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112609357) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112609358) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112609402) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112609450) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110379399) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110411702) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826098) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826110) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826117) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826132) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826147) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826171) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826211) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153110826219) |
| multimodal-gen-test-1-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112608652) |
| multimodal-gen-test-1-npu-a3 (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112608662) |
| multimodal-gen-test-4-npu-a3 (1) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112608741) |
| multimodal-gen-test-4-npu-a3 (0) | 28.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112608784) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49704630539/job/153112609383) |


## [Run #49701723481](https://github.com/sgl-project/sglang/actions/runs/49701723481)
- **分支**: `dsv41-refactor-1126`
- **总耗时**: 6.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49701723481

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456716) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见实际测试失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456726) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.0min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456776) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 4.0min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456778) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.0min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456811) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.0min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456812) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.0min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456825) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 4.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456882) |
| multimodal-gen-test-4-npu-a3 (1) | 1.0min | 环境问题 | 日志中未见测试执行与真实报错，仅显示未找到 diffusion-failures 目录，作业提前结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709273) |
| multimodal-gen-test-1-npu-a3 (1) | 1.1min | 环境问题 | 作业在测试执行前即结束，未产生任何测试输出，疑似 runner/容器环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709290) |
| multimodal-gen-test-1-npu-a3 (0) | 1.2min | 环境问题 | 作业在测试执行前即结束，未产生任何测试输出，疑似 runner/容器环境异常导致作业提前终止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709299) |
| multimodal-gen-test-4-npu-a3 (0) | 0.8min | 环境问题 | 日志在 checkout 后即结束，未见测试执行与真实报错，疑似 runner/环境异常导致作业中断。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709403) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 0.7min | 环境问题 | 自托管 runner 的容器实现执行失败，jobPod 未创建，测试未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709535) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.4min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似容器/环境启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709603) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.5min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709611) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 1.4min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709618) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.8min | 环境问题 | 自托管 runner 的容器实现执行失败，jobPod 未创建，测试未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709714) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（尤其 Traceback/RuntimeError 及退出码）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456716

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact（423字节）和 post job cleanup，无 Traceback/RuntimeError/退出码5等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456726

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行与报错段落，无法定位失败原因，需查看完整日志（尤其退出码 5 对应的 Traceback）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456776

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志（如退出码 5 对应的 Traceback/RuntimeError）才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456778

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即失败；结合退出码5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456811

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456812

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物（423 字节）及 post job 清理，均成功；中间省略段应含测试执行与退出码 5 的 Traceback，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456825

- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post job 清理，均正常；中间省略段应含真实失败原因（如 setUpClass 启动 server 失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102456882

- **multimodal-gen-test-4-npu-a3 (1)**: 日志仅含 runner 初始化、action 下载与清理，无 Traceback/RuntimeError；upload-artifact 提示未找到 diffusion-failures/，说明测试步骤未产出失败目录，疑似 setUpClass 阶段 server 启动失败或作业被中断，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709273

- **multimodal-gen-test-1-npu-a3 (1)**: 日志仅含 runner 初始化、action 下载与清理，无测试脚本输出或 Traceback；上传 diffusion-failures 目录为空，说明测试未实际执行，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709290

- **multimodal-gen-test-1-npu-a3 (0)**: 日志仅含 runner 初始化、action 下载与 git 清理，无测试脚本输出；上传 diffusion-failures 时提示无文件，说明测试未实际运行，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709299

- **multimodal-gen-test-4-npu-a3 (0)**: 日志仅到 git checkout 与清理孤儿进程，无 Traceback/RuntimeError，也无退出码 5 的 unittest errors 记录，无法判定为用例失败，需查看后续日志确认 runner 是否异常终止。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709403

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 日志报错“Executing the custom container implementation failed”及“jobPod must be set - ensure prepareJob completed successfully”，说明 k8s runner 准备 Pod 阶段失败，属基础设施/环境问题，非用例本身失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709535

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0)**: 日志中未见任何测试执行输出，仅提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产生日志，可能为 NPU 容器或 runner 环境异常导致作业提前失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709603

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 日志中未见任何测试执行输出，仅提示 /tmp/test-logs/*.log 未找到，无 Traceback 或 RuntimeError，说明测试未真正运行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709611

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0)**: 日志中未见任何测试执行输出，仅提示 /tmp/test-logs/*.log 未找到，无 Traceback 或退出码信息，判断为 runner 或容器环境问题导致作业提前终止。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709618

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 日志报错“Executing the custom container implementation failed”及“jobPod must be set”，说明 k8s 容器准备阶段失败，属 runner/环境问题，非用例本身失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153103709714

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102005831) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49701723481/job/153102005872) |


## [Run #49695254858](https://github.com/sgl-project/sglang/actions/runs/49695254858)
- **分支**: `xeon-ci-offline-cached-models`
- **总耗时**: 15.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49695254858

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.5min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476287) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段应含真实失败原因（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476287

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153078986555) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153078995618) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476174) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476186) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476246) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476427) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49695254858/job/153079476458) |


## [Run #49688429083](https://github.com/sgl-project/sglang/actions/runs/49688429083)
- **分支**: `qwen-vl-video-decode-executor`
- **总耗时**: 11.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49688429083

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.8min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332762) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332827) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332833) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332894) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332762

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332827

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均正常；中间省略段含实际失败原因，需查看完整日志或测试日志产物确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332833

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常结束；中间省略段才是测试执行与报错所在，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332894

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153055901593) |
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153055901629) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332770) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49688429083/job/153056332903) |


## [Run #49681191182](https://github.com/sgl-project/sglang/actions/runs/49681191182)
- **分支**: `mick/vit-attention-auto`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49681191182

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49681191182/job/153031287374) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49681191182/job/153031287377) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49681191182/job/153031287406) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49681191182/job/153031287508) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49681191182/job/153030881168) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49681191182/job/153030881169) |


## [Run #49643382345](https://github.com/sgl-project/sglang/actions/runs/49643382345)
- **分支**: `lsyin/policy-park`
- **总耗时**: 11.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49643382345

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135243) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135251) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135317) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post job 清理，均成功；中间省略部分才含测试执行与报错，无法据此判定失败原因，需查看完整日志中的 Traceback/RuntimeError。
  链接: https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135243

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135251

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均正常；中间省略段应含真正失败原因（如退出码 5 对应的 unittest errors / server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135317

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152896507459) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152896507476) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135230) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135242) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49643382345/job/152897135384) |


## [Run #49587887726](https://github.com/sgl-project/sglang/actions/runs/49587887726)
- **分支**: `cold-start-jit-opt`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49587887726

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.8min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698198121) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_update_weights_from_tensor.py, npu_update_weights_from_tensor.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698198121

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152697522468) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152697522481) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698197772) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698197793) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698197797) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698197921) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49587887726/job/152698198394) |


## [Run #49566292099](https://github.com/sgl-project/sglang/actions/runs/49566292099)
- **分支**: `feat/prefill-admission-events`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49566292099

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49566292099/job/153408524407) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49566292099/job/153408524468) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49566292099/job/153408524495) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49566292099/job/153408524642) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49566292099/job/153407945768) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49566292099/job/153407965911) |


## [Run #49522209920](https://github.com/sgl-project/sglang/actions/runs/49522209920)
- **分支**: `feat/api-v1-shutdown-rpc`
- **总耗时**: 27.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49522209920

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.7min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100318) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.3min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100381) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_gptq_moe.py, npu_gptq_moe.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100318

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_hicache_mha.py, npu_hicache_mha.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100381

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152693388360) |
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152693388468) |
| sgl-router-build-aarch64 / Build sgl-router | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152693536443) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100454) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152694100523) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152697652343) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49522209920/job/152697652368) |


## [Run #49505749664](https://github.com/sgl-project/sglang/actions/runs/49505749664)
- **分支**: `feat/granite-4.2-npu`
- **总耗时**: 7.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49505749664

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201887335) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201887396) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201887404) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201887418) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201887442) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201887444) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153203745806) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153203745918) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153203745919) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153203745924) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153203745962) |












### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201522978) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49505749664/job/153201523717) |


## [Run #49491545373](https://github.com/sgl-project/sglang/actions/runs/49491545373)
- **分支**: `pr/dsa-tail`
- **总耗时**: 19.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49491545373

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153141995212) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153142322576) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153142322606) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153142322631) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153142322675) |

- **extra-a-test-npu**: collect_tests 校验 test_dsa_compress_tail_region.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153141995212





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49491545373/job/153141994866) |


## [Run #49453852671](https://github.com/sgl-project/sglang/actions/runs/49453852671)
- **分支**: `fix/s3-modelexpress-loader`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49453852671

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49453852671/job/152693081668) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49453852671/job/152693081672) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49453852671/job/152693081683) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49453852671/job/152693081909) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49453852671/job/152692382259) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49453852671/job/152692382512) |


---
*Auto-generated by ci_monitor.py*