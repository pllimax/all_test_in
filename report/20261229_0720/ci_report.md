# NPU CI 执行监控（2026-12-28）
**生成时间**: 2026-12-29 07:20
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-28 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 208

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1198 个 | 失败 164 个 | 成功 Job 平均耗时 10.2min
- **Run 执行情况**: 成功 174 个 | 失败 34 个 | 成功 Run 平均耗时 16.3min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 45.1min | #52243356249 | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863016) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.5min | #52292784389 | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432592) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.7min | #52279293210 | [job link](https://github.com/sgl-project/sglang/actions/runs/52279293210/job/161678114696) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.2min | #52295571847 | [job link](https://github.com/sgl-project/sglang/actions/runs/52295571847/job/161738364297) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.1min | #52209039408 | [job link](https://github.com/sgl-project/sglang/actions/runs/52209039408/job/161449026005) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.1min | #52243356249 | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568716958) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.9min | #51938126337 | [job link](https://github.com/sgl-project/sglang/actions/runs/51938126337/job/161549240000) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.8min | #52286502831 | [job link](https://github.com/sgl-project/sglang/actions/runs/52286502831/job/161702117408) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.4min | #52249308018 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249308018/job/161618740136) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.8min | #52212446344 | [job link](https://github.com/sgl-project/sglang/actions/runs/52212446344/job/161462976012) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 40.3min | #52243356249 | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863708) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.8min | #52249234563 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432453) |
| multimodal-gen-test-4-npu-a3 (1) | 25.8min | #52249234563 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194225) |
| multimodal-gen-test-1-npu-a3 (1) | 25.7min | #52249234563 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194202) |
| multimodal-gen-test-4-npu-a3 (0) | 25.5min | #52249234563 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194288) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.6min | #52241462688 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496431) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.6min | #52241462688 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496532) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 23.6min | #52241462688 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496693) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.5min | #52241462688 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496832) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 23.4min | #52241462688 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496829) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-a-test-npu | 206 | 188 | 17 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161690334087)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683002326)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683340710)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668299400)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161646516262) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 128 | 106 | 4 | 10 | 8 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555831)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626992)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014449)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959524) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 129 | 110 | 0 | 12 | 7 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 124 | 106 | 0 | 11 | 7 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 129 | 110 | 2 | 7 | 10 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594601)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647042992) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 124 | 105 | 0 | 9 | 10 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 128 | 112 | 1 | 7 | 8 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 21 | 16 | 0 | 3 | 2 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 21 | 18 | 0 | 2 | 1 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 17 | 13 | 1 | 1 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863708) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16 | 14 | 0 | 1 | 1 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17 | 14 | 0 | 1 | 2 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15 | 12 | 0 | 1 | 2 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 15 | 12 | 0 | 1 | 2 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_ascend_backend.py` | 33 | 18 | 15 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161690334087)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683002326)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683340710) |
| `npu_decode_resident_admission.py` | 18 | 16 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161515950404)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476138912) |
| `npu_dcp_pack.py` | 12 | 10 | 2 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014449)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959524) |
| `npu_pd_disaggregation.py` | 18 | 17 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594601) |
| `npu_gptq_moe.py` | 14 | 13 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555831) |
| `npu_dp_attention.py` | 17 | 16 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647042992) |
| `sliding-fia-v1` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624) |
| `sliding-fia-v2` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624) |
| `full-fia-v1` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624) |
| `full-fia-v2` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624) |
| `npu_dspark_swa.py` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624) |
| `minimax_h3_t2va_2npu` | 4 | 3 | 1 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194225) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #52243356249<br>[#58809 [Perf] [NPU] glm5_next: Support online W8A8 INT8 quantization for KDA projections](https://github.com/sgl-project/sglang/pull/58809) | `codex/glm53-kda-npu-w8a8` | 52.6min | 1 | extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52243356249) |
| #52292784389<br>[#58567 [Feat] [NPU] minimax: Support M3.1 Flash with ModelSlim MXFP8 and DSpark on arch35](https://github.com/sgl-project/sglang/pull/58567) | `feat/minimax-m31-mxfp8-npu` | 39.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52292784389) |
| #52249234563<br>[#60361 [Feat] [NPU] megamoe: Fuse shared experts and optimize GLM-5.3-Flash prefill with FlashKDA](https://github.com/sgl-project/sglang/pull/60361) | `codex/npu-megamoe-shared` | 33.9min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52249234563) |
| #52309920501<br>[#58470 [Feat] [NPU] dsa: Support INT8 KV cache with DCP via BF16 dequantization](https://github.com/sgl-project/sglang/pull/58470) | `feat/npu-dcp-int8-f1` | 30.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52309920501) |
| #52281505583<br>[#58154 [Perf] [NVIDIA] attention: Faster FP4 LiteTopK prefill indexer with two groups per SM and banked candidate emission](https://github.com/sgl-project/sglang/pull/58154) | `dark/litetopk-fp4-perf` | 25.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52281505583) |
| #52241462688<br>[#62375 [CI] [NPU] deepinfer: Install DeepInfer dependencies in Docker and CI](https://github.com/sgl-project/sglang/pull/62375) | `deepinfer` | 25.9min | 13 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52241462688) |
| #52267094149<br>[#62440 [Fix] [NPU] model_loader: Avoid per-module cache flushes during weight repacking](https://github.com/sgl-project/sglang/pull/62440) | `fix-npu-post-load-cache-reuse` | 24.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52267094149) |
| #52264094335<br>[#58470 [Feat] [NPU] dsa: Support INT8 KV cache with DCP via BF16 dequantization](https://github.com/sgl-project/sglang/pull/58470) | `feat/npu-dcp-int8-f1` | 24.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52264094335) |
| #52230077161 | `shangming/pd-decode-local-prefill` | 21.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52230077161) |
| #52283736733<br>[#62409 [Refactor] cleanup: Fix ROCm arch-gate leaks, remove dead code and hot-path double checks, and deduplicate tests](https://github.com/sgl-project/sglang/pull/62409) | `bbuf/cleanup-codebase-gates-dead-code-and-tests` | 21.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52283736733) |
| #52214238493<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 20.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52214238493) |
| #52254817339<br>[#62376 [Refactor] configs: Move draft model rewrites to draft_model_config registry](https://github.com/sgl-project/sglang/pull/62376) | `lsyin/draft-model-config-table` | 20.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52254817339) |
| #52228855430 | `opt/phi-4-cpu` | 19.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52228855430) |
| #52261453821<br>[#62440 [Fix] [NPU] model_loader: Avoid per-module cache flushes during weight repacking](https://github.com/sgl-project/sglang/pull/62440) | `fix-npu-post-load-cache-reuse` | 19.1min | 5 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52261453821) |
| #52269176835<br>[#51915 [Fix] scheduler: Keep chunked prefill cuts on the QSA compress grid](https://github.com/sgl-project/sglang/pull/51915) | `qsa-chunk-align` | 18.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52269176835) |
| #52281474059<br>[#57844 [Perf] [SM90] ergo: optimize 1.1T MXFP4 inference (Humming W4A16 MoE + SM90 fused norm)](https://github.com/sgl-project/sglang/pull/57844) | `feat/ergo-sm90-mxfp4-opt` | 18.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52281474059) |
| #52075278455<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 18.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52075278455) |
| #52261356975<br>[#62437 [Fix] [Intel] deepseek_v4: Disable the FP8 wo_a GEMM on XPU](https://github.com/sgl-project/sglang/pull/62437) | `fix/xpu-dsv4-fp8-wo-a` | 18.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52261356975) |
| #52272581757<br>[#57982 [Chore] [NPU] kernel: Migrate legacy sgl-kernel-npu imports and validate 2026.12.0.test14](https://github.com/sgl-project/sglang/pull/57982) | `chore/remove-npu-attentions-whl` | 18.0min | 4 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52272581757) |
| #52259665593<br>[#62390 [Refactor] mem_cache: Size draft KV directly from live draft ModelRunners](https://github.com/sgl-project/sglang/pull/62390) | `lsyin/draft-kv-live-runners` | 16.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52259665593) |
| #52270335502<br>[#55896 [Feat] hicache: Add int8 temporal state storage for MambaPoolHost](https://github.com/sgl-project/sglang/pull/55896) | `feat/hicache-mamba-int8` | 15.8min | 2 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52270335502) |
| #52218622890<br>[#62301 [Refactor] runtime: Remove UOCR decode graph bypass and overlap release](https://github.com/sgl-project/sglang/pull/62301) | `lsyin/uocr-graph-cleanup` | 15.1min | 4 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52218622890) |
| #52324982864<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 14.3min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52324982864) |
| #52327760965<br>[#61564 [Refactor] dsa: Replace CuTe DSL fp8_paged_mqa_logits with FlashInfer](https://github.com/sgl-project/sglang/pull/61564) | `refactor/flashinfer-fp8-paged-mqa-logits` | 14.2min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52327760965) |
| #52110905228<br>[#59038 [Fix] disaggregation: Export full-attention BLOCK_SCALE buffers for HybridLinearKVPool](https://github.com/sgl-project/sglang/pull/59038) | `fix/disagg-hybrid-linear-block-scale-export` | 13.2min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52110905228) |
| #52217627844 | `shangming/pd-decode-local-prefill` | 12.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52217627844) |
| #52211984746<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 12.0min | 17 | extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52211984746) |
| #52326793068<br>[#61563 [Refactor] kernels: Remove native CUTLASS SM10x MoE, duplicate AOT kernels, and CUDA 12 branches](https://github.com/sgl-project/sglang/pull/61563) | `remove-native-cutlass-expert-specialization` | 9.5min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52326793068) |
| #52190218120<br>[#62147 [Refactor] mem_cache: Unify `kv_cache_configurator` and `pool_configurator` package](https://github.com/sgl-project/sglang/pull/62147) | `lsyin/unify-kv-cache-configurator-pkg` | 8.9min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52190218120) |
| #52257418750<br>[#60361 [Feat] [NPU] megamoe: Fuse shared experts and optimize GLM-5.3-Flash prefill with FlashKDA](https://github.com/sgl-project/sglang/pull/60361) | `codex/npu-megamoe-shared` | 8.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52257418750) |
| #52324980842<br>[#62552 [Perf] moe: Reuse one pre-allocated trtllm-gen workspace across NVFP4, FP8, and BF16](https://github.com/sgl-project/sglang/pull/62552) | `trtllm-moe-workspace-buffer` | 8.1min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52324980842) |
| #52270022445<br>[#62409 [Refactor] cleanup: Fix ROCm arch-gate leaks, remove dead code and hot-path double checks, and deduplicate tests](https://github.com/sgl-project/sglang/pull/62409) | `bbuf/cleanup-codebase-gates-dead-code-and-tests` | 7.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52270022445) |
| #52326646706<br>[#61564 [Refactor] dsa: Replace CuTe DSL fp8_paged_mqa_logits with FlashInfer](https://github.com/sgl-project/sglang/pull/61564) | `refactor/flashinfer-fp8-paged-mqa-logits` | 6.7min | 7 | extra-a-test-npu, extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52326646706) |
| #52262016854<br>[#58168 [Feat] multimodal: Add pluggable video decoder backends](https://github.com/sgl-project/sglang/pull/58168) | `feat/pluggable-video-decoder-backends` | 5.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52262016854) |

---


## [Run #52327760965](https://github.com/sgl-project/sglang/actions/runs/52327760965)
- **分支**: `refactor/flashinfer-fp8-paged-mqa-logits`
- **总耗时**: 14.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52327760965

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834311) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.6min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834336) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.7min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834447) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834540) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段。
  链接: https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834311

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志或退出码 5 对应的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834336

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834447

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段应含实际失败点（如退出码 5 的 unittest errors），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834540

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839206709) |
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839206809) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834361) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52327760965/job/161839834488) |


## [Run #52326793068](https://github.com/sgl-project/sglang/actions/runs/52326793068)
- **分支**: `remove-native-cutlass-expert-specialization`
- **总耗时**: 9.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52326793068

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320470) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.4min | 其他 | 日志被截断，仅见产物上传与清理，未见测试失败的真实错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320500) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.4min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320525) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.5min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320551) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320613) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.5min | 其他 | 日志被截断，缺少实际失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320626) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；中间省略段可能含真实错误，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320470

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，无法据此判定根因，需查看完整日志中 setUpClass/server 启动报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320500

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志（如退出码 5 对应的 setUpClass 报错）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320525

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含退出码 5 的 unittest errors（疑似 setUpClass 启动 server 失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320551

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常；中间省略段应含实际失败点，需查看完整日志或测试日志 artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320613

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161836320626

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161835658914) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52326793068/job/161835659012) |


## [Run #52326646706](https://github.com/sgl-project/sglang/actions/runs/52326646706)
- **分支**: `refactor/flashinfer-fp8-paged-mqa-logits`
- **总耗时**: 6.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52326646706

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.7min | 环境问题 | 作业在运行第84/97个测试时被外部取消，非测试用例本身失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835135924) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.4min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似 NPU 环境或测试启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724404) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见测试失败的真实错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724481) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724516) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.4min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724536) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.4min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724544) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.4min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724586) |

- **extra-a-test-npu**: 日志显示前83个测试均通过（Ran 35 tests OK），随后出现“The operation was canceled.”，作业被取消并清理进程，无Traceback或断言失败，属运行环境/调度取消。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835135924

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未产生日志，作业提前结束；中间省略部分可能含真实错误，需查看完整日志确认是否为 server 启动失败或 host OOM。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724404

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs（178 字节）及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724481

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact（178 字节）和 post job cleanup，均成功；中间省略段应含实际失败点，需完整日志确认（如退出码 5 对应的 setUpClass server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724516

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即失败；结合退出码5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），需查看被省略的中间日志确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724536

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与退出码，需提供完整日志（含 Traceback/RuntimeError）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724544

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段日志确认失败点。
  链接: https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835724586

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52326646706/job/161835136083) |


## [Run #52324982864](https://github.com/sgl-project/sglang/actions/runs/52324982864)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 14.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52324982864

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.1min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594601) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594601

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161831916379) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161831922297) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594568) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594633) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594645) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594653) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324982864/job/161832594831) |


## [Run #52324980842](https://github.com/sgl-project/sglang/actions/runs/52324980842)
- **分支**: `trtllm-moe-workspace-buffer`
- **总耗时**: 8.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52324980842

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830054814) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830054968) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实错误信息，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830054985) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830055003) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.3min | 环境问题 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段正常结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830055067) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见具体失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830055207) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830054814

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830054968

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传（705 字节）和 post job cleanup，均正常；中间省略段应含测试执行与退出码 5 的 Traceback，需完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830054985

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传（966字节）及 post job 清理，无 Traceback/RuntimeError/退出码信息，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830055003

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少 Traceback/RuntimeError 等真实错误，无法定位具体失败原因，需查看被省略的测试执行日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830055067

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均正常；中间省略段应含实际失败原因（如退出码 5 对应的 unittest errors / server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161830055207

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161829427540) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52324980842/job/161829427782) |


## [Run #52309920501](https://github.com/sgl-project/sglang/actions/runs/52309920501)
- **分支**: `feat/npu-dcp-int8-f1`
- **总耗时**: 30.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52309920501

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555831) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_gptq_moe.py, npu_gptq_moe.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555831

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778033607) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778033636) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555876) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555913) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555930) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555938) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555960) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555965) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161778555972) |
| multimodal-gen-test-4-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161781410054) |
| multimodal-gen-test-4-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161781410068) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161781410728) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161781410752) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 19.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52309920501/job/161781410781) |


## [Run #52292784389](https://github.com/sgl-project/sglang/actions/runs/52292784389)
- **分支**: `feat/minimax-m31-mxfp8-npu`
- **总耗时**: 39.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52292784389

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实错误信息，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  - 失败用例: sliding-fia-v1, sliding-fia-v2, full-fia-v1, full-fia-v2, npu_dspark_swa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432624

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161725818858) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161725826847) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432470) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432476) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432506) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432581) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432592) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 26.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432635) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161726432652) |
| multimodal-gen-test-1-npu-a3 (0) | 24.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728696553) |
| multimodal-gen-test-4-npu-a3 (1) | 27.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728696609) |
| multimodal-gen-test-1-npu-a3 (1) | 25.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728696628) |
| multimodal-gen-test-4-npu-a3 (0) | 29.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728696727) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728700729) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728700956) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728700998) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728701138) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52292784389/job/161728701262) |


## [Run #52283736733](https://github.com/sgl-project/sglang/actions/runs/52283736733)
- **分支**: `bbuf/cleanup-codebase-gates-dead-code-and-tests`
- **总耗时**: 21.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52283736733

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161690334087) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161691046733) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161691046760) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161691046769) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161691046775) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161691046841) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161691046868) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的失败输出以定位根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161690334087







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52283736733/job/161690337981) |


## [Run #52281505583](https://github.com/sgl-project/sglang/actions/runs/52281505583)
- **分支**: `dark/litetopk-fp4-perf`
- **总耗时**: 25.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52281505583

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683002326) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683446432) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683446565) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出确认是断言失败还是 setUpClass 启动异常。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683002326



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683002307) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683446404) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683446510) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683446526) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161683446780) |
| Analyze failure report / cross-reference failures with recommendations | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281505583/job/161693370893) |


## [Run #52281474059](https://github.com/sgl-project/sglang/actions/runs/52281474059)
- **分支**: `feat/ergo-sm90-mxfp4-opt`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52281474059

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683340710) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过，随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该用例的失败输出以定位根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683340710

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683340712) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683886862) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683886889) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683886912) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683886940) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683886983) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52281474059/job/161683887041) |


## [Run #52272581757](https://github.com/sgl-project/sglang/actions/runs/52272581757)
- **分支**: `chore/remove-npu-attentions-whl`
- **总耗时**: 18.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52272581757

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668299400) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813402) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813456) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.7min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813475) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813486) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813499) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813542) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.7min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813574) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813842) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3 秒），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出以定位断言或异常。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668299400



- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813475

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志（如退出码 5 对应的 unittest errors 或 server 启动 Traceback）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813486



- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均正常；中间省略段应含实际失败信息（如退出码5对应的 Traceback），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668813574


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52272581757/job/161668304954) |


## [Run #52270335502](https://github.com/sgl-project/sglang/actions/runs/52270335502)
- **分支**: `feat/hicache-mamba-int8`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52270335502

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161646516262) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.3min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647042992) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647043019) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161646516262

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647042992


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161646516230) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647042978) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647042980) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647043035) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270335502/job/161647043038) |


## [Run #52270022445](https://github.com/sgl-project/sglang/actions/runs/52270022445)
- **分支**: `bbuf/cleanup-codebase-gates-dead-code-and-tests`
- **总耗时**: 7.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52270022445

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161644711989) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161645612004) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161645612006) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161645612011) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161645612021) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161645612030) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161645612038) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161644711989







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270022445/job/161644731447) |


## [Run #52269176835](https://github.com/sgl-project/sglang/actions/runs/52269176835)
- **分支**: `qsa-chunk-align`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52269176835

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU attention 单元测试 test_npu_ascend_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161783885122) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py passed=false（elapsed 3s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该测试的失败输出定位根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161783885122

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161783884670) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161784436846) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161784436852) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161784436931) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161784436971) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161784436977) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52269176835/job/161784437456) |


## [Run #52267094149](https://github.com/sgl-project/sglang/actions/runs/52267094149)
- **分支**: `fix-npu-post-load-cache-reuse`
- **总耗时**: 24.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52267094149

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635449490) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635953933) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635953942) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635953984) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161638716033) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161638716041) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635449490






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635455276) |
| sgl-router-build-aarch64 / Build sgl-router | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635629963) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635953963) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635953975) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52267094149/job/161635953976) |


## [Run #52264094335](https://github.com/sgl-project/sglang/actions/runs/52264094335)
- **分支**: `feat/npu-dcp-int8-f1`
- **总耗时**: 24.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52264094335

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161727848277) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368361) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368383) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368422) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161727848277




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161727867875) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368327) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368478) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368495) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368497) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52264094335/job/161728368566) |


## [Run #52262016854](https://github.com/sgl-project/sglang/actions/runs/52262016854)
- **分支**: `feat/pluggable-video-decoder-backends`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52262016854

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161618881212) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161619372105) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161619372121) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161619372130) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161619372176) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161619372182) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161619372215) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 3 秒），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情（可能为 setUpClass 阶段 server 启动失败）。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161618881212







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52262016854/job/161618881279) |


## [Run #52261453821](https://github.com/sgl-project/sglang/actions/runs/52261453821)
- **分支**: `fix-npu-post-load-cache-reuse`
- **总耗时**: 19.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52261453821

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625183060) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703475) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703484) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.6min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703489) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703567) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.6min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703584) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 16.6min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703807) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 16.6min | 环境问题 | 日志被截断，未见真实错误，仅见 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703808) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情（可能为 setUpClass 阶段 server 启动失败）。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625183060



- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703489


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；作业失败的真实错误（Traceback/RuntimeError）在省略的中间段，需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703584

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703807

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段可能含退出码 5 的 unittest errors（如 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703808

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625183019) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261453821/job/161625703675) |


## [Run #52261356975](https://github.com/sgl-project/sglang/actions/runs/52261356975)
- **分支**: `fix/xpu-dsv4-fp8-wo-a`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52261356975

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU attention 单元测试 test_npu_ascend_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616049230) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616593857) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py passed=false（elapsed 4s），其余 NPU 用例均通过；日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616049230


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616049132) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616593637) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616593670) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616593703) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616593732) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52261356975/job/161616593852) |


## [Run #52259665593](https://github.com/sgl-project/sglang/actions/runs/52259665593)
- **分支**: `lsyin/draft-kv-live-runners`
- **总耗时**: 16.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52259665593

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610429730) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161613408681) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161613408916) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610429730



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610441065) |
| sgl-router-build-aarch64 / Build sgl-router | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610556441) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610949033) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610949036) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610949079) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52259665593/job/161610949096) |


## [Run #52257418750](https://github.com/sgl-project/sglang/actions/runs/52257418750)
- **分支**: `codex/npu-megamoe-shared`
- **总耗时**: 8.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52257418750

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161613806961) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358725) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358830) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358833) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358836) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358840) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358858) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358874) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161614358992) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情（可能为 setUpClass 阶段 server 启动失败）。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161613806961









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52257418750/job/161613837541) |


## [Run #52254817339](https://github.com/sgl-project/sglang/actions/runs/52254817339)
- **分支**: `lsyin/draft-model-config-table`
- **总耗时**: 20.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52254817339

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161594612227) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161595153303) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false，其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志中未给出具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161594612227


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161594612256) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161595153256) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161595153279) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161595153350) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161595153420) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52254817339/job/161595153454) |


## [Run #52249234563](https://github.com/sgl-project/sglang/actions/runs/52249234563)
- **分支**: `codex/npu-megamoe-shared`
- **总耗时**: 33.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52249234563

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.8min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432453) |
| multimodal-gen-test-1-npu-a3 (1) | 25.7min | 其他 | 作业日志被截断，仅见产物上传与清理，未见具体失败错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194202) |
| multimodal-gen-test-4-npu-a3 (1) | 25.8min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志省略部分未显示具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194225) |
| multimodal-gen-test-4-npu-a3 (0) | 25.5min | 其他 | 多模态生成测试失败，失败用例产物已上传，但日志省略了具体错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194288) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194806) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194843) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194915) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194989) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600195007) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432453

- **multimodal-gen-test-1-npu-a3 (1)**: 日志中只有 runner 初始化、artifact 上传（diffusion-failures-npu-1-part1-3.zip）和 post job cleanup，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志或失败用例输出。
  链接: https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194202

- **multimodal-gen-test-4-npu-a3 (1)**: 作业运行约25分钟后失败，上传了3个失败产物（diffusion-failures-npu-2-part1-3.zip），说明测试用例执行失败；但日志中间被省略，未见具体 Traceback/RuntimeError，无法确定是 server 启动失败还是用例断言失败，需查看完整日志或产物确认。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194225

- **multimodal-gen-test-4-npu-a3 (0)**: 作业上传了 diffusion-failures-npu-2-part0-3.zip（2个文件），说明测试用例失败；但日志中间被省略，未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看完整日志或失败产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194288






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161596936784) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161596936819) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432290) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432293) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432411) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 23.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432463) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 26.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432473) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432556) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161597432621) |
| multimodal-gen-test-1-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52249234563/job/161600194274) |


## [Run #52243356249](https://github.com/sgl-project/sglang/actions/runs/52243356249)
- **分支**: `codex/glm53-kda-npu-w8a8`
- **总耗时**: 52.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52243356249

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 40.3min | 环境问题 | 上传测试产物时进度停滞，导致作业失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863708) |

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 日志显示 artifact 上传到 blob storage 时出现 'Upload progress stalled'，仅上传 65372 字节后进程以退出码 1 结束，属 runner/网络环境问题，非用例本身失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863708

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568281989) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568282104) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568716859) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568716948) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568716950) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568716958) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568716974) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568716977) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 25.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568717055) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161568717181) |
| multimodal-gen-test-4-npu-a3 (0) | 45.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863016) |
| multimodal-gen-test-4-npu-a3 (1) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863047) |
| multimodal-gen-test-1-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863073) |
| multimodal-gen-test-1-npu-a3 (1) | 26.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863217) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 14.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863684) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863756) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863882) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52243356249/job/161570863936) |


## [Run #52241462688](https://github.com/sgl-project/sglang/actions/runs/52241462688)
- **分支**: `deepinfer`
- **总耗时**: 25.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52241462688

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496431) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496532) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 23.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496693) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 23.4min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496829) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.5min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理阶段正常结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496832) |
| multimodal-gen-test-1-npu-a3 (1) | 18.4min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志中未显示具体错误堆栈。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033483) |
| multimodal-gen-test-4-npu-a3 (1) | 18.3min | 其他 | 日志被截断，仅见产物上传与清理，未见具体失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033491) |
| multimodal-gen-test-1-npu-a3 (0) | 18.8min | 其他 | 多模态生成测试失败，失败用例产物已上传，但日志未显示具体错误堆栈。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033540) |
| multimodal-gen-test-4-npu-a3 (0) | 17.4min | 其他 | 多模态生成测试失败，失败用例产物已上传，但日志省略了具体错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033592) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034220) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 19.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034422) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 18.8min | 其他 | 日志被截断，缺少实际失败错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034498) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 17.6min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034586) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段才含真正失败点，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496431

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实失败（如退出码5/setUpClass server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496532

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496693

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；失败原因位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496829

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略部分才含测试执行与真实报错，无法据此判定失败原因，需查看完整日志或 selected-test-logs 产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496832

- **multimodal-gen-test-1-npu-a3 (1)**: 作业运行约18分钟后上传了 diffusion-failures-npu-1-part1-3.zip（2个文件），说明测试用例失败并生成失败产物；但日志被省略，未见 Traceback/RuntimeError，无法确定是 server 启动失败还是用例断言失败，需查看上传的失败产物或完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033483

- **multimodal-gen-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-3.zip）和 post job cleanup，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位根因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033491

- **multimodal-gen-test-1-npu-a3 (0)**: 作业上传了 diffusion-failures-npu-1-part0-3.zip（2个文件），说明测试存在失败用例；但日志中段被省略，未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看上传的失败产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033540

- **multimodal-gen-test-4-npu-a3 (0)**: 作业上传了 diffusion-failures-npu-2-part0-3.zip（2个文件），说明测试用例失败；但日志中间部分被省略，未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看完整日志或该 artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727033592

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与报错，需查看完整日志或上传的 selected-test-logs artifact 才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034220

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034422

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段未包含 Traceback/RuntimeError 等真实错误，无法判断是精度、环境还是代码问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034498

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034586

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161723952498) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161723952554) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496504) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496593) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161724496610) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52241462688/job/161727034413) |


## [Run #52230077161](https://github.com/sgl-project/sglang/actions/runs/52230077161)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 21.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52230077161

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.0min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161515950404) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161516799633) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161516799722) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161516799736) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_decode_resident_admission.py 的 passed 为 false（耗时 3s），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该测试的失败输出以定位根因。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161515950404




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161515979255) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161516799564) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161516799571) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52230077161/job/161516799586) |


## [Run #52228855430](https://github.com/sgl-project/sglang/actions/runs/52228855430)
- **分支**: `opt/phi-4-cpu`
- **总耗时**: 19.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52228855430

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515612529) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515612548) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515160983) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515178953) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515612446) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515612456) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515612530) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52228855430/job/161515612534) |


## [Run #52218622890](https://github.com/sgl-project/sglang/actions/runs/52218622890)
- **分支**: `lsyin/uocr-graph-cleanup`
- **总耗时**: 15.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52218622890

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.3min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626937) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.3min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626942) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626950) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626987) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.7min | 环境问题 | 作业未产生测试日志，测试阶段未实际执行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626992) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post job 清理，均正常；失败原因位于省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626937

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626942


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常结束；失败原因位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 unittest errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626987

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试输出；上传产物时提示 /tmp/test-logs/*.log 不存在，说明测试脚本未运行或提前退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479626992

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479246931) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479246979) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52218622890/job/161479627054) |


## [Run #52217627844](https://github.com/sgl-project/sglang/actions/runs/52217627844)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 12.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52217627844

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476138912) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476872795) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476872832) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476872856) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476872889) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161478374823) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161478375018) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_decode_resident_admission.py 的 passed 为 false（耗时 2s），其余用例均通过，随后进程以 exit code 255 结束。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位断言或异常原因。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476138912







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476138930) |
| sgl-router-build-aarch64 / Build sgl-router | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52217627844/job/161476235752) |


## [Run #52214238493](https://github.com/sgl-project/sglang/actions/runs/52214238493)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 20.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52214238493

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014449) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需完整日志确认。
  - 失败用例: npu_dcp_pack.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014449

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161474626760) |
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161474626840) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014416) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014459) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014503) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014504) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52214238493/job/161475014611) |


## [Run #52211984746](https://github.com/sgl-project/sglang/actions/runs/52211984746)
- **分支**: `UnlimitedOCR`
- **总耗时**: 12.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52211984746

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 7.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441122) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实错误信息，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441149) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441150) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441157) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | 其他 | 日志被截断，缺少实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441176) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441232) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441277) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | 其他 | 日志被截断，未见真实错误信息，仅显示测试日志产物上传成功与作业清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441382) |
| multimodal-gen-test-1-npu-a3 (1) | 4.6min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物目录为空。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249208) |
| multimodal-gen-test-4-npu-a3 (1) | 4.7min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249226) |
| multimodal-gen-test-4-npu-a3 (0) | 4.8min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249254) |
| multimodal-gen-test-1-npu-a3 (0) | 4.3min | 环境问题 | 作业日志中未见测试执行与失败堆栈，仅显示未找到 diffusion-failures 目录，无法定位具体失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249328) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 3.4min | 环境问题 | 性能测试未产出任何日志文件，作业在测试阶段即失败，疑似测试脚本/服务启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249624) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 3.5min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249648) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.0min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249675) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 3.2min | 环境问题 | 测试日志未生成，性能测试未实际执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249688) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 3.1min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460250029) |

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441122

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据；需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441149

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段才含真正失败点，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 unittest errors 详情。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441150

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段才含实际失败点，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441157

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志才能判断是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441176

- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段才含真正失败点，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 unittest errors 详情。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441232

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码信息，无法定位根因，需查看完整日志中测试步骤的报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441277

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传（selected-test-logs-extra-b-test-2-npu-a3-part1-2.zip）和 post job cleanup，均正常；关键失败段落被省略，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458441382

- **multimodal-gen-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、代理配置、git 清理和 'No files were found with the provided path: diffusion-failures/'，中间省略部分才含真实失败原因；无法据此判定为用例未收集或 server 启动失败，需查看完整日志中的 Traceback/RuntimeError 及退出码。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249208

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2.zip，130字节）和 post job 清理，缺少 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志中测试步骤输出。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249226

- **multimodal-gen-test-4-npu-a3 (0)**: 可见日志只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part0-2.zip，130字节）和 post job cleanup，缺少 unittest 报错/Traceback，无法定位根因；需查看被省略的中间日志确认退出码5的具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249254

- **multimodal-gen-test-1-npu-a3 (0)**: 日志被截断，仅见 artifact 上传提示“No files were found with the provided path: diffusion-failures/”，无 Traceback/RuntimeError 等真实错误，无法确认是 server 启动失败还是其他原因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249328

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出，说明 perf 用例未正常执行或 sglang server 启动失败（可能 host OOM/SIGKILL），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249624

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0)**: 日志中未见任何测试输出或 Traceback，仅提示 /tmp/test-logs/*.log 未找到，随后直接进入 post job cleanup，说明测试脚本未产生日志，可能为 runner 或容器启动/调度异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249648

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 日志中未见任何测试输出或 Traceback，仅提示 /tmp/test-logs/*.log 未找到，随后直接进入 post job cleanup，说明测试阶段未实际运行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249675

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 作业在 k8s 执行阶段后未产出 /tmp/test-logs/*.log，无任何测试输出或 Traceback，说明测试容器/脚本未正常运行，属环境或调度问题，非性能回归。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460249688

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161460250029

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458064943) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52211984746/job/161458064959) |


## [Run #52190218120](https://github.com/sgl-project/sglang/actions/runs/52190218120)
- **分支**: `lsyin/unify-kv-cache-configurator-pkg`
- **总耗时**: 8.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52190218120

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.7min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454095) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.6min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454103) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454109) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.8min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454125) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.7min | 环境问题 | 日志被截断，未见具体错误，仅显示测试日志已上传且作业清理完成，无法定位失败根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454166) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.7min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454191) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post job 清理，均成功；中间省略段才可能含 Traceback/退出码 5 信息，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454095

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志均为 runner 初始化、artifact 上传和 post-job 清理，未见 Traceback/RuntimeError 或退出码 5 的报错上下文，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454103

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志或退出码 5 对应的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454109

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段可能含真实失败原因（如退出码 5 对应 setUpClass 阶段 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454125

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段（如 setUpClass 启动 server 失败或 OOM）才能确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454166

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段可能含 Traceback/退出码 5，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388454191

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388097339) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52190218120/job/161388120442) |


## [Run #52110905228](https://github.com/sgl-project/sglang/actions/runs/52110905228)
- **分支**: `fix/disagg-hybrid-linear-block-scale-export`
- **总耗时**: 13.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52110905228

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52110905228/job/161475406030) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52110905228/job/161475025809) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52110905228/job/161475025943) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52110905228/job/161475406009) |


## [Run #52075278455](https://github.com/sgl-project/sglang/actions/runs/52075278455)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52075278455

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | 其他 | 日志被截断，未见真实错误，仅显示测试日志产物上传成功与清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959524) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传（selected-test-logs-...zip）和 post job cleanup，无 Traceback/RuntimeError/退出码信息；需查看被省略的中间日志确认失败点。
  - 失败用例: npu_dcp_pack.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959524

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422578226) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422578304) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959497) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959500) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959522) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959576) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52075278455/job/161422959668) |


---
*Auto-generated by ci_monitor.py*