# NPU CI 执行监控（2026-12-23）
**生成时间**: 2026-12-24 07:36
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-23 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 148

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1046 个 | 失败 100 个 | 成功 Job 平均耗时 11.1min
- **Run 执行情况**: 成功 123 个 | 失败 25 个 | 成功 Run 平均耗时 19.2min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.9min | #51041348562 | [job link](https://github.com/sgl-project/sglang/actions/runs/51041348562/job/158269998487) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.6min | #51354839263 | [job link](https://github.com/sgl-project/sglang/actions/runs/51354839263/job/158663354124) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.7min | #51072350429 | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541669) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.4min | #51318157495 | [job link](https://github.com/sgl-project/sglang/actions/runs/51318157495/job/158537419394) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.8min | #51359050672 | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410823) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.6min | #51273654063 | [job link](https://github.com/sgl-project/sglang/actions/runs/51273654063/job/158394153172) |
| multimodal-gen-test-4-npu-a3 (0) | 33.1min | #51324151883 | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594172910) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.6min | #51338738012 | [job link](https://github.com/sgl-project/sglang/actions/runs/51338738012/job/158609096302) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.6min | #51282955903 | [job link](https://github.com/sgl-project/sglang/actions/runs/51282955903/job/158465515181) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.5min | #51321827037 | [job link](https://github.com/sgl-project/sglang/actions/runs/51321827037/job/158558394842) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (1) | 26.8min | #51359050672 | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916362) |
| multimodal-gen-test-4-npu-a3 (1) | 24.9min | #51072350429 | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712171) |
| multimodal-gen-test-4-npu-a3 (1) | 24.6min | #51324151883 | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173197) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.5min | #51320129575 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720571) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.5min | #51320129575 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720710) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.5min | #51320129575 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720747) |
| multimodal-gen-test-1-npu-a3 (1) | 16.8min | #51320129575 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015532) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.8min | #51320129575 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016349) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.8min | #51283584066 | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980124) |
| multimodal-gen-test-1-npu-a3 (0) | 16.6min | #51320129575 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015515) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 113 | 100 | 2 | 9 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158159838198)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072423) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 111 | 99 | 0 | 10 | 2 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 111 | 99 | 0 | 10 | 2 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 111 | 99 | 0 | 10 | 2 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 111 | 96 | 0 | 10 | 5 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 113 | 96 | 0 | 9 | 8 | - |
| extra-a-test-npu | 146 | 140 | 6 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480243080)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158471995933)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51227049862/job/158234233477)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158217774598)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158234775943) |
| multimodal-gen-test-4-npu-a3 (1) | 16 | 13 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916362)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173197)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712171) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16 | 14 | 0 | 2 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 16 | 14 | 0 | 2 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `minimax_h3_t2va_2npu` | 3 | 0 | 3 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916362)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173197)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712171) |
| `npu_glm53_flash_layer_split.py` | 14 | 12 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158217774598)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158234775943) |
| `npu_pd_disaggregation.py` | 13 | 11 | 2 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158159838198)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072423) |
| `npu_flash_mla.py` | 23 | 22 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |
| `qwen_image_t2i_2npu` | 4 | 3 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594172910) |
| `ernie_image_t2i_1npu` | 5 | 4 | 1 | [multimodal-gen-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594172851) |
| `weight_cache_npu_vmm.py` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51227049862/job/158234233477) |
| `True-None-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |
| `True-None-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |
| `True-0-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |
| `True-0-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |
| `True-1-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |
| `True-1-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #51324151883<br>[#58689 [Refactor] [NPU] diffusion: Remove legacy attention implementations and unify MindIE-SD integration](https://github.com/sgl-project/sglang/pull/58689) | `attentions_refactoring` | 41.1min | 1 | multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51324151883) |
| #51359050672<br>[#58689 [Refactor] [NPU] diffusion: Remove legacy attention implementations and unify MindIE-SD integration](https://github.com/sgl-project/sglang/pull/58689) | `attentions_refactoring` | 40.0min | 1 | multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51359050672) |
| #51072350429<br>[#58689 [Refactor] [NPU] diffusion: Remove legacy attention implementations and unify MindIE-SD integration](https://github.com/sgl-project/sglang/pull/58689) | `attentions_refactoring` | 37.5min | 1 | multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51072350429) |
| #51264467597<br>[#60283 [Perf] [AMD] glm5: Speed up MXFP4 decode and bring up GLM-5.3 for gfx950](https://github.com/sgl-project/sglang/pull/60283) | `amd/glm5-mxfp4-dcp-decode-gfx950` | 29.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51264467597) |
| #51120093022<br>[#55498 [Perf] [AMD] muse-spark: Fuse the split-K QKV and router/pooler GEMMs, add a TLX all-reduce, and TLX attention for full layers](https://github.com/sgl-project/sglang/pull/55498) | `plotfi/muse-fused-splitk-tlx` | 24.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51120093022) |
| #51320129575<br>[#55217 [Feat] [NPU] moe: Support ModelSlim Paged Experts in eager mode and full decode graphs](https://github.com/sgl-project/sglang/pull/55217) | `feat/npu/paged-experts` | 23.0min | 9 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51320129575) |
| #51204659346<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 22.7min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51204659346) |
| #51220433478<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 21.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51220433478) |
| #51214209741<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 20.9min | 3 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51214209741) |
| #51283584066<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 19.7min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51283584066) |
| #51217547203<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 18.3min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51217547203) |
| #51097316704<br>[#52504 [Feat] [AMD] speculative: Add per-request sliding-window draft KV ring for GQA DSpark on ROCm](https://github.com/sgl-project/sglang/pull/52504) | `k31/rocm-dspark-draft-kv-ring` | 18.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51097316704) |
| #51242005381 | `mistral5-pr3-model` | 16.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51242005381) |
| #51242013197 | `mistral5-pr4-cudagraph` | 15.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51242013197) |
| #51296351729<br>[#52439 [Feat] mem_cache: Back DSA and plain MHA KV pools with fixed FABRIC allocations](https://github.com/sgl-project/sglang/pull/52439) | `l1up/fabric-pool` | 15.5min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51296351729) |
| #51241995882 | `mistral5-pr2-kernels` | 15.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51241995882) |
| #51242022196 | `mistral5-pr5-hicache-pd` | 14.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51242022196) |
| #51170394037<br>[#53202 [Feat] megakernel: Select providers for out-of-tree platforms](https://github.com/sgl-project/sglang/pull/53202) | `dev/dlal/oot-megakernel-selection` | 14.4min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51170394037) |
| #51173314082<br>[#53202 [Feat] megakernel: Select providers for out-of-tree platforms](https://github.com/sgl-project/sglang/pull/53202) | `dev/dlal/oot-megakernel-selection` | 11.2min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51173314082) |
| #51297110488<br>[#52439 [Feat] mem_cache: Back DSA and plain MHA KV pools with fixed FABRIC allocations](https://github.com/sgl-project/sglang/pull/52439) | `l1up/fabric-pool` | 8.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51297110488) |
| #51222428100<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 8.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51222428100) |
| #51221587415<br>[#55256 [Feat] [NPU] attention: Add an MXFP4 DSA indexer](https://github.com/sgl-project/sglang/pull/55256) | `npu-a5-mxfp4-indexer` | 7.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51221587415) |
| #51300153426<br>[#52443 [Fix] [NPU] mamba: Fix Nemotron-H Mamba2 execution and streaming session state reuse](https://github.com/sgl-project/sglang/pull/52443) | `fix/ascend-nemotron-continuation` | 7.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51300153426) |
| #51227049862 | `feat/npu-weight-cache-vmm` | 6.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51227049862) |
| #50868446692<br>[#55906 [Perf] [AMD] inkling2: split-KV decode attention](https://github.com/sgl-project/sglang/pull/55906) | `pr/inkling2-split-decode` | 6.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50868446692) |

---


## [Run #51359050672](https://github.com/sgl-project/sglang/actions/runs/51359050672)
- **分支**: `attentions_refactoring`
- **总耗时**: 40.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51359050672

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 26.8min | 其他 | 作业日志中未见测试失败的错误信息，仅显示产物上传与清理成功，失败原因无法从所给日志确定。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916362) |

- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，仅含 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2）与 post job cleanup，无 Traceback/RuntimeError/退出码信息，无法定位失败原因。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916362

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158675767277) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158675767293) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410431) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410550) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410578) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410667) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410823) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410884) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410892) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158676410975) |
| multimodal-gen-test-4-npu-a3 (0) | 32.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916495) |
| multimodal-gen-test-1-npu-a3 (1) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916679) |
| multimodal-gen-test-1-npu-a3 (0) | 26.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679916723) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679919832) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679919839) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679920008) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679920082) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51359050672/job/158679920115) |


## [Run #51324151883](https://github.com/sgl-project/sglang/actions/runs/51324151883)
- **分支**: `attentions_refactoring`
- **总耗时**: 41.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51324151883

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 24.6min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173197) |

- **multimodal-gen-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2.zip）和 post job cleanup，无 Traceback/RuntimeError 或退出码 5 的上下文，无法定位具体失败原因，需查看被省略的中间日志。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173197

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158590875397) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158590898320) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591480944) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591480996) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591481032) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591481084) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591481152) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591481175) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591481207) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158591481262) |
| multimodal-gen-test-1-npu-a3 (1) | 27.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594172851) |
| multimodal-gen-test-4-npu-a3 (0) | 33.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594172910) |
| multimodal-gen-test-1-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173176) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173832) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594173910) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594174032) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594174076) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51324151883/job/158594174098) |


## [Run #51320129575](https://github.com/sgl-project/sglang/actions/runs/51320129575)
- **分支**: `feat/npu/paged-experts`
- **总耗时**: 23.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51320129575

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.5min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720571) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.5min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720710) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.5min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720747) |
| multimodal-gen-test-1-npu-a3 (0) | 16.6min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志省略了具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015515) |
| multimodal-gen-test-1-npu-a3 (1) | 16.8min | 其他 | 多模态生成测试失败，失败用例产物已上传，但日志未显示具体错误堆栈 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015532) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.8min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016349) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 16.5min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016510) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 16.5min | 其他 | 日志被截断，缺少实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016617) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 16.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016739) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；失败原因位于被省略的中间日志，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720571

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；失败原因位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720710

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均正常结束；失败原因位于被省略的中间段（如用例退出码 5 对应的 Traceback），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720747

- **multimodal-gen-test-1-npu-a3 (0)**: 作业退出失败并上传 diffusion-failures-npu-1-part0-2.zip（2个文件），说明测试用例失败；日志中间部分被省略，未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看产物与完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015515

- **multimodal-gen-test-1-npu-a3 (1)**: 作业上传了 diffusion-failures-npu-1-part1-2.zip（2个文件），说明测试用例失败；但省略的日志中未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看上传的失败产物或完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015532

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（尤其 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016349

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（尤其 Traceback/RuntimeError 及退出码 5 前的输出）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016510

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段未包含 Traceback/RuntimeError 等真实错误，需查看完整日志或 selected-test-logs 附件确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016617

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与清理，均正常；中间省略段才含测试输出，缺少 Traceback/退出码，无法判断是精度、环境还是代码问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016739

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543068154) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543084322) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720483) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720613) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720614) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720618) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158543720656) |
| multimodal-gen-test-4-npu-a3 (1) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015585) |
| multimodal-gen-test-4-npu-a3 (0) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546015840) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51320129575/job/158546016613) |


## [Run #51300153426](https://github.com/sgl-project/sglang/actions/runs/51300153426)
- **分支**: `fix/ascend-nemotron-continuation`
- **总耗时**: 7.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51300153426

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集阶段报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480243080) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696586) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696639) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696643) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696691) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696703) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696820) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696861) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480696869) |

- **extra-a-test-npu**: collect_tests 校验失败：test_streaming_force_miss.py 缺少 `if __name__ == "__main__":` 入口，pytest 风格用例在 python3 file.py -f 下会被静默跳过，需补充 unittest.main() 或 sys.exit(pytest.main(...))。
  链接: https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480243080









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51300153426/job/158480243105) |


## [Run #51297110488](https://github.com/sgl-project/sglang/actions/runs/51297110488)
- **分支**: `l1up/fabric-pool`
- **总耗时**: 8.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51297110488

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158471995933) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158472487757) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158472487803) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158472487860) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158472487866) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158472487905) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158472487919) |

- **extra-a-test-npu**: collect_tests 校验 test_streaming_force_miss.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，尚未执行任何 NPU 用例。
  链接: https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158471995933







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51297110488/job/158471995824) |


## [Run #51296351729](https://github.com/sgl-project/sglang/actions/runs/51296351729)
- **分支**: `l1up/fabric-pool`
- **总耗时**: 15.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51296351729

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462799454) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；缺少测试执行段与退出码，无法定位失败原因，需查看完整日志中 Traceback/RuntimeError。
  链接: https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462799454

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462101927) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462102670) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462799408) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462799414) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462799453) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462799512) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51296351729/job/158462799699) |


## [Run #51283584066](https://github.com/sgl-project/sglang/actions/runs/51283584066)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 19.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51283584066

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.8min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980124) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；失败原因位于被省略的中间日志，需查看完整日志或 selected-test-logs artifact 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980124

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417299671) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417314218) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980150) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980163) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980175) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980195) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51283584066/job/158417980201) |


## [Run #51264467597](https://github.com/sgl-project/sglang/actions/runs/51264467597)
- **分支**: `amd/glm5-mxfp4-dcp-decode-gfx950`
- **总耗时**: 29.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51264467597

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361559605) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361559644) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361559689) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361559694) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361559696) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361559752) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361033047) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51264467597/job/158361033228) |


## [Run #51242022196](https://github.com/sgl-project/sglang/actions/runs/51242022196)
- **分支**: `mistral5-pr5-hicache-pd`
- **总耗时**: 14.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51242022196

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158281409667) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158281409675) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158281409706) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158281409717) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158281409736) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158281409754) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158280802199) |
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51242022196/job/158280805114) |


## [Run #51242013197](https://github.com/sgl-project/sglang/actions/runs/51242013197)
- **分支**: `mistral5-pr4-cudagraph`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51242013197

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158281293651) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158281293690) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158281293740) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158281293744) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158281293772) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158281293809) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158280782661) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51242013197/job/158280782729) |


## [Run #51242005381](https://github.com/sgl-project/sglang/actions/runs/51242005381)
- **分支**: `mistral5-pr3-model`
- **总耗时**: 16.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51242005381

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158281284414) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158281284463) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158281284499) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158281284571) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158281284609) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158281284618) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158280746682) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51242005381/job/158280749037) |


## [Run #51241995882](https://github.com/sgl-project/sglang/actions/runs/51241995882)
- **分支**: `mistral5-pr2-kernels`
- **总耗时**: 15.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51241995882

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158281171643) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158281171680) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158281171720) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158281171738) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158281171773) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158281171818) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158280707072) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51241995882/job/158280718537) |


## [Run #51227049862](https://github.com/sgl-project/sglang/actions/runs/51227049862)
- **分支**: `feat/npu-weight-cache-vmm`
- **总耗时**: 6.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51227049862

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.6min | 代码错误 | NPU 权重缓存 VMM 单元测试 test_weight_cache_npu_vmm.py 失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51227049862/job/158234233477) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/model_loader/test_weight_cache_npu_vmm.py passed=false（耗时10s），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该测试的失败输出定位根因。
  - 失败用例: weight_cache_npu_vmm.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51227049862/job/158234233477

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51227049862/job/158234235942) |


## [Run #51222428100](https://github.com/sgl-project/sglang/actions/runs/51222428100)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 8.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51222428100

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.8min | 代码错误 | NPU 单元测试 test_npu_glm53_flash_layer_split.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158217774598) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158218329304) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158218329338) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158218329368) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158218329401) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158218329404) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158218329608) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/mem_cache/test_npu_glm53_flash_layer_split.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_glm53_flash_layer_split.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158217774598







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51222428100/job/158217774611) |


## [Run #51221587415](https://github.com/sgl-project/sglang/actions/runs/51221587415)
- **分支**: `npu-a5-mxfp4-indexer`
- **总耗时**: 7.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51221587415

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_glm53_flash_layer_split.py 失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158234775943) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235350927) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235351032) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235351079) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235351081) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235351105) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235351142) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235351162) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158235351249) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/mem_cache/test_npu_glm53_flash_layer_split.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位断言或异常。
  - 失败用例: npu_glm53_flash_layer_split.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158234775943









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51221587415/job/158234775636) |


## [Run #51220433478](https://github.com/sgl-project/sglang/actions/runs/51220433478)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 21.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51220433478

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.4min | 其他 | 日志被截断，仅见产物上传与清理，未见真实失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158212823542) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均正常；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158212823542

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158209411453) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158209411470) |
| sgl-router-build-aarch64 / Build sgl-router | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158209566449) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158209956790) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158209956804) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158209956822) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158209956895) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51220433478/job/158212823528) |


## [Run #51217547203](https://github.com/sgl-project/sglang/actions/runs/51217547203)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 18.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51217547203

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.6min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821440) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.5min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821482) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常结束；中间省略段应含真实失败原因（如退出码 5 对应的 setUpClass server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821440

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需补充完整日志（尤其 setUpClass/server 启动报错）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821482

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200198553) |
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200198592) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821442) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821483) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821535) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51217547203/job/158200821801) |


## [Run #51214209741](https://github.com/sgl-project/sglang/actions/runs/51214209741)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 20.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51214209741

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188970416) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.5min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158191922124) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158191922174) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；失败原因位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188970416

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158191922124

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均正常完成；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158191922174

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188395450) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188403320) |
| sgl-router-build-aarch64 / Build sgl-router | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188548702) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188970279) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188970399) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51214209741/job/158188970421) |


## [Run #51204659346](https://github.com/sgl-project/sglang/actions/runs/51204659346)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 22.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51204659346

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158159838198) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158159838198

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158156378752) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158156378832) |
| sgl-router-build-aarch64 / Build sgl-router | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158156521618) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158156992039) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158156992073) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158156992083) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158156992143) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51204659346/job/158159838342) |


## [Run #51173314082](https://github.com/sgl-project/sglang/actions/runs/51173314082)
- **分支**: `dev/dlal/oot-megakernel-selection`
- **总耗时**: 11.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51173314082

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007464) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007482) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.4min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007508) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007528) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.6min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007635) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.5min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007701) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段应含实际失败原因（如退出码5/setUpClass server启动失败），需提供完整日志才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007464

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为正常步骤（下载 action、上传 selected-test-logs artifact、post job cleanup），无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007482

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007508

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007528

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007635

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含失败原因，无法判断具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158050007701

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158049344044) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51173314082/job/158049345886) |


## [Run #51170394037](https://github.com/sgl-project/sglang/actions/runs/51170394037)
- **分支**: `dev/dlal/oot-megakernel-selection`
- **总耗时**: 14.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51170394037

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849676) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849707) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.9min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849713) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.8min | 环境问题 | 日志被截断，未见具体错误，但作业在测试阶段失败并上传了测试日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849728) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849676

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与退出码，需查看完整日志中的 Traceback/RuntimeError 才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849707

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志或测试日志产物确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849713

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志仅为 runner 初始化、artifact 上传与清理，缺少失败 Traceback；需查看 selected-test-logs artifact 确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849728

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039132954) |
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039133079) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039849623) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51170394037/job/158039850298) |


## [Run #51120093022](https://github.com/sgl-project/sglang/actions/runs/51120093022)
- **分支**: `plotfi/muse-fused-splitk-tlx`
- **总耗时**: 24.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51120093022

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072423) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实错误，需查看完整日志或退出码 5 对应的 Traceback。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072423

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157914309041) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157914326361) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072355) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072402) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072437) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072448) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51120093022/job/157915072526) |


## [Run #51097316704](https://github.com/sgl-project/sglang/actions/runs/51097316704)
- **分支**: `k31/rocm-dspark-draft-kv-ring`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51097316704

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | NPU 单元测试 test_npu_flash_mla.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_flash_mla.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: True-None-False-True-True, True-None-True-True-True, True-0-False-True-True, True-0-True-True-True, True-1-False-True-True
  链接: https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142443

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793142353) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793831524) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793831557) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793831672) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793831701) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793831711) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51097316704/job/157793831743) |


## [Run #51072350429](https://github.com/sgl-project/sglang/actions/runs/51072350429)
- **分支**: `attentions_refactoring`
- **总耗时**: 37.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51072350429

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 24.9min | 其他 | 日志仅显示作业收尾与产物上传，未包含实际测试失败的错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712171) |

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志为 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2.zip）及 post job cleanup，中间测试执行部分被省略，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看完整日志。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712171

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157774732702) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157774741619) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541651) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541669) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541761) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541776) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541839) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541842) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775541912) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157775542020) |
| multimodal-gen-test-4-npu-a3 (0) | 27.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712212) |
| multimodal-gen-test-1-npu-a3 (0) | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712335) |
| multimodal-gen-test-1-npu-a3 (1) | 26.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778712423) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778794545) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778794853) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778794900) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778794945) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51072350429/job/157778795104) |


## [Run #50868446692](https://github.com/sgl-project/sglang/actions/runs/50868446692)
- **分支**: `pr/inkling2-split-decode`
- **总耗时**: 6.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50868446692

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50868446692/job/158028335571) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50868446692/job/158028335662) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50868446692/job/158028335684) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50868446692/job/158028335736) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50868446692/job/158027709757) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50868446692/job/158027724005) |


---
*Auto-generated by ci_monitor.py*