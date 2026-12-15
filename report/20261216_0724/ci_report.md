# NPU CI 执行监控（2026-12-15）
**生成时间**: 2026-12-16 07:22
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-15 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 272

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1810 个 | 失败 143 个 | 成功 Job 平均耗时 8.9min
- **Run 执行情况**: 成功 238 个 | 失败 34 个 | 成功 Run 平均耗时 18.0min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 46.8min | #49480744931 | [job link](https://github.com/sgl-project/sglang/actions/runs/49480744931/job/152332773766) |
| multimodal-gen-test-4-npu-a3 (0) | 46.7min | #49454841152 | [job link](https://github.com/sgl-project/sglang/actions/runs/49454841152/job/152243918033) |
| multimodal-gen-test-4-npu-a3 (0) | 44.6min | #49507770918 | [job link](https://github.com/sgl-project/sglang/actions/runs/49507770918/job/152419533857) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 43.3min | #49480744931 | [job link](https://github.com/sgl-project/sglang/actions/runs/49480744931/job/152332774363) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 42.9min | #49442988259 | [job link](https://github.com/sgl-project/sglang/actions/runs/49442988259/job/152205814976) |
| multimodal-gen-test-4-npu-a3 (0) | 37.7min | #49493036467 | [job link](https://github.com/sgl-project/sglang/actions/runs/49493036467/job/152369158542) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.9min | #49454841152 | [job link](https://github.com/sgl-project/sglang/actions/runs/49454841152/job/152242725835) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.8min | #49442988259 | [job link](https://github.com/sgl-project/sglang/actions/runs/49442988259/job/152204332618) |
| multimodal-gen-test-4-npu-a3 (0) | 34.7min | #49518546124 | [job link](https://github.com/sgl-project/sglang/actions/runs/49518546124/job/152455708068) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.7min | #49440729939 | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389339) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 30.4min | #49477988283 | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551534) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.2min | #49439800599 | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372689) |
| multimodal-gen-test-4-npu-a3 (1) | 22.9min | #49439800599 | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018565) |
| multimodal-gen-test-4-npu-a3 (0) | 22.7min | #49439800599 | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018816) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.5min | #49470906142 | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772534) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.5min | #49191088310 | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185662843) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | #49470906142 | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772626) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | #49474972895 | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783227) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.7min | #49474972895 | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783511) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.2min | #49425016944 | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908467) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 214 | 193 | 3 | 9 | 9 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704095)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119335)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652871) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 216 | 201 | 4 | 6 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785871)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652678)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152224704229)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051587) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 213 | 197 | 1 | 8 | 7 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652696) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 201 | 182 | 0 | 8 | 11 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 201 | 188 | 1 | 7 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652735) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 216 | 198 | 1 | 6 | 11 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652826) |
| extra-a-test-npu | 271 | 264 | 6 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152494797189)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418121008)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152401943800)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315070742)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152387619072) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 14 | 8 | 1 | 5 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185662843) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15 | 10 | 1 | 4 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652817) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 15 | 10 | 0 | 5 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 13 | 8 | 0 | 5 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 14 | 9 | 0 | 5 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15 | 10 | 0 | 5 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 15 | 12 | 1 | 2 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652724) |
| multimodal-gen-test-1-npu-a3 (0) | 10 | 9 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267313) |
| multimodal-gen-test-4-npu-a3 (0) | 14 | 12 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267357) |
| multimodal-gen-test-4-npu-a3 (1) | 14 | 12 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267288) |
| multimodal-gen-test-1-npu-a3 (1) | 10 | 9 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267337) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_pd_disaggregation.py` | 14 | 11 | 3 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785871)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152224704229)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051587) |
| `npu_dsv41_low_ratio_backend.py` | 33 | 31 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152494797189)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235625129) |
| `dspark_npu_compact.py` | 31 | 29 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418121008)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152401943800) |
| `kv_cache_configurator_npu_indexer.py` | 2 | 1 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315070742) |
| `npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py` | 1 | 0 | 1 | [extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185662843) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #49440729939 | `dsv41-refactor-1126` | 37.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49440729939) |
| #49477988283<br>[#55892 [Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | `feat/arch35-packed-c8-sparse-kv` | 33.4min | 2 | extra-a-test-npu, extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49477988283) |
| #49553237775<br>[#57207 [Fix] [AMD] spec: Sync every DFLASH decision across TP ranks under the Kimi-K3.1 MI35x master](https://github.com/sgl-project/sglang/pull/57207) | `kevin/amd-rocm-runtime-defaults` | 32.8min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49553237775) |
| #49439800599<br>[#55892 [Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | `feat/arch35-packed-c8-sparse-kv` | 29.0min | 3 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49439800599) |
| #49550146857<br>[#54808 [Perf] model/ergo: Add fused kernels, sequence-parallel prefill, and token caching](https://github.com/sgl-project/sglang/pull/54808) | `feat/amazon-ergo-wave3c-fused-kernels` | 24.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49550146857) |
| #49475334744<br>[#56222 [Perf] [NPU] moe/glm5: Fuse clamped SwiGLU with npu_clipped_swiglu in MoE and fix NPU ViT compile crash](https://github.com/sgl-project/sglang/pull/56222) | `npu/fuse-clipped-swiglu` | 24.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49475334744) |
| #49506642604<br>[#39815 [Feat] hicache: Support the page-unified layout in direct linkers](https://github.com/sgl-project/sglang/pull/39815) | `page-unified/4-linker-transform` | 21.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49506642604) |
| #49450393918<br>[#56952 [Feat] router: Add adaptive TTFT-aware load_based scheduling with L3 telemetry](https://github.com/sgl-project/sglang/pull/56952) | `feat/router-load-based-adaptive` | 21.1min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49450393918) |
| #49444628723<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 19.2min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49444628723) |
| #49499960767<br>[#56222 [Perf] [NPU] moe/glm5: Fuse clamped SwiGLU with npu_clipped_swiglu in MoE and fix NPU ViT compile crash](https://github.com/sgl-project/sglang/pull/56222) | `npu/fuse-clipped-swiglu` | 19.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49499960767) |
| #49470906142<br>[#57313 [Perf] multimodal: Encode a long Qwen3-VL video by frame group when the cache cannot hold it](https://github.com/sgl-project/sglang/pull/57313) | `qwen3-vl-video-frame-group-encode` | 18.8min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49470906142) |
| #49556172041<br>[#56559 [Perf] [AMD] gdn: Run GDN chunk prefill on a gfx950 Gluon kernel with packed prefix-cache checkpoints](https://github.com/sgl-project/sglang/pull/56559) | `qwen38-ts-gdn-prefill` | 18.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49556172041) |
| #49516686119<br>[#50811 [Feat] hisparse: Add the shared HiCache backend](https://github.com/sgl-project/sglang/pull/50811) | `lgd/pr/hisparse-hicache-3/n` | 17.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49516686119) |
| #49557608236<br>[#56749 [Feat] [MLU] speculative: Support speculative decoding](https://github.com/sgl-project/sglang/pull/56749) | `spec-decode-mlu` | 15.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49557608236) |
| #48904695563<br>[#56097 [Perf] [AMD] muse-spark: Fuse the attention all-reduce with the attention boundary on gfx950](https://github.com/sgl-project/sglang/pull/56097) | `skyopt/muse-attn-allreduce-boundary` | 14.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48904695563) |
| #49474972895<br>[#39815 [Feat] hicache: Support the page-unified layout in direct linkers](https://github.com/sgl-project/sglang/pull/39815) | `page-unified/4-linker-transform` | 14.7min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49474972895) |
| #49191088310<br>[#49271 [Feat] [NPU] dcp: Switch MLA and DSA to token sharding](https://github.com/sgl-project/sglang/pull/49271) | `exp/npu-dsa-token-dcp-pd` | 14.7min | 1 | extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49191088310) |
| #49425016944<br>[#58124 [Fix] openai: Encode control-token spellings in caller text as ordinary text](https://github.com/sgl-project/sglang/pull/58124) | `fix/chat-caller-text-control-tokens` | 14.3min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49425016944) |
| #49407368270<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 13.8min | 4 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49407368270) |
| #49345898549<br>[#57928 [Perf] multimodal: Preprocess Qwen-VL videos on one thread off the event loop](https://github.com/sgl-project/sglang/pull/57928) | `qwen-vl-video-decode-executor` | 13.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49345898549) |
| #49391626617<br>[#58025 [Refactor] lora: Name the LoRA capacity flags after host and device memory](https://github.com/sgl-project/sglang/pull/58025) | `lsyin/lora-flag-rename` | 13.4min | 3 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49391626617) |
| #49389590712<br>[#58025 [Refactor] lora: Name the LoRA capacity flags after host and device memory](https://github.com/sgl-project/sglang/pull/58025) | `lsyin/lora-flag-rename` | 10.7min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49389590712) |
| #49553156150<br>[#56558 [Perf] [AMD] hyperconnection: Run the Qwen4-Exp HC mix and prefill combine on gfx950 Gluon kernels](https://github.com/sgl-project/sglang/pull/56558) | `qwen38-ts-hc-mix` | 10.6min | 0 |  | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49553156150) |
| #49450496245<br>[#58242 [CI] [NPU] docker: Pin triton-ascend and update NPU dependencies](https://github.com/sgl-project/sglang/pull/58242) | `pr` | 9.9min | 11 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49450496245) |
| #49509075808<br>[#57207 [Fix] [AMD] spec: Sync every DFLASH decision across TP ranks under the Kimi-K3.1 MI35x master](https://github.com/sgl-project/sglang/pull/57207) | `kevin/amd-rocm-runtime-defaults` | 9.4min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49509075808) |
| #49409886108<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 7.4min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49409886108) |
| #49508633635<br>[#43996 [Feat] [NPU] speculative: support NGRAM decoding for MHA and MLA](https://github.com/sgl-project/sglang/pull/43996) | `codex/ngram-npu-eight-params-20261013` | 6.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49508633635) |
| #49489941000<br>[#54689 [Fix] [XPU] graph: Complete prefill full/breakable graph and context-aware decode graph support on XPU](https://github.com/sgl-project/sglang/pull/54689) | `ecao/fix_prefill_full_graph_padding` | 6.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49489941000) |
| #49424075896<br>[#58124 [Fix] openai: Encode control-token spellings in caller text as ordinary text](https://github.com/sgl-project/sglang/pull/58124) | `fix/chat-caller-text-control-tokens` | 6.2min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49424075896) |
| #49555184539 | `qwen38-ts-hc-mix` | 5.5min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49555184539) |
| #49473252669<br>[#47673 [Feat] qwen4-exp: Add local and auto/manual remote Engram storage](https://github.com/sgl-project/sglang/pull/47673) | `feat/engram-sharded-deepep` | 5.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49473252669) |
| #49463367573<br>[#49165 [Feat] [Intel] monokernel: --enable-xpu-monokernel, the Intel XPU backend of the monokernel binding](https://github.com/sgl-project/sglang/pull/49165) | `xpu-monokernel-framework` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49463367573) |
| #49330982377<br>[#57479 [Doc] cookbook: Prefetch Qwen4 and Qwen3.8 checkpoints on RTX PRO 6000 and update Qwen4 throughput](https://github.com/sgl-project/sglang/pull/57479) | `qfv/qwen4-cookbook-page-cache-prefetch` | 5.1min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49330982377) |
| #49504095605<br>[#56519 [Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | `perf/dspark-host-cpu-and-bubbles` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49504095605) |

---


## [Run #49557608236](https://github.com/sgl-project/sglang/actions/runs/49557608236)
- **分支**: `spec-decode-mlu`
- **总耗时**: 15.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49557608236

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152589224521) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152588645175) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152588652233) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152589223781) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152589223821) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152589223850) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152589223876) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49557608236/job/152589223964) |


## [Run #49556172041](https://github.com/sgl-project/sglang/actions/runs/49556172041)
- **分支**: `qwen38-ts-gdn-prefill`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49556172041

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152584184507) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152583563048) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152583563141) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152584184538) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152584184544) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152584184638) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152584184644) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49556172041/job/152584184683) |


## [Run #49555184539](https://github.com/sgl-project/sglang/actions/runs/49555184539)
- **分支**: `qwen38-ts-hc-mix`
- **总耗时**: 5.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49555184539

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见实际测试失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49555184539/job/152580789298) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.4min | 环境问题 | 日志被截断，仅见 artifact 上传与清理，未见测试失败的真实错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49555184539/job/152580789369) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact（423 字节）和 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的中间日志定位真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/49555184539/job/152580789298

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 和 post job cleanup，均正常；测试执行段被省略，缺少 Traceback/RuntimeError 等真实错误，无法定位退出码 5 的具体原因，需查看完整日志中 setUpClass 阶段 server 启动部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/49555184539/job/152580789369

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49555184539/job/152580140661) |
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49555184539/job/152580140812) |


## [Run #49553237775](https://github.com/sgl-project/sglang/actions/runs/49553237775)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 32.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49553237775

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.1min | 其他 | 日志被截断，未见真实错误信息，仅显示测试日志产物上传成功与清理流程。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785871) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段应含实际失败点（如退出码5对应的 unittest errors），需查看完整日志确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785871

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573161714) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573161844) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785663) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785718) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785739) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785740) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553237775/job/152573785858) |


## [Run #49553156150](https://github.com/sgl-project/sglang/actions/runs/49553156150)
- **分支**: `qwen38-ts-hc-mix`
- **总耗时**: 10.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49553156150

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49553156150/job/152573486794) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49553156150/job/152572918190) |


## [Run #49550146857](https://github.com/sgl-project/sglang/actions/runs/49550146857)
- **分支**: `feat/amazon-ergo-wave3c-fused-kernels`
- **总耗时**: 24.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49550146857

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出且无日志产物 | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704095) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704249) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出；结合退出码5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题，需查看更早日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704095


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562197553) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562197636) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704158) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704211) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704219) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49550146857/job/152562704334) |


## [Run #49516686119](https://github.com/sgl-project/sglang/actions/runs/49516686119)
- **分支**: `lgd/pr/hisparse-hicache-3/n`
- **总耗时**: 17.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49516686119

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.2min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152494797189) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152495425821) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152495425983) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152495426087) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 11 秒），其余 NPU 用例均通过，随后进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152494797189




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152494797101) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152495425764) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152495425781) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49516686119/job/152495425873) |


## [Run #49509075808](https://github.com/sgl-project/sglang/actions/runs/49509075808)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 9.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49509075808

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601056) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.8min | 环境问题 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601061) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.2min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601074) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601079) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601147) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601238) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601056

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post job 清理，均成功；中间省略段应含实际失败信息（如退出码5对应的 setUpClass 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601061

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均正常；中间省略段应含实际失败点（如退出码 5 与 Traceback），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601074

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 和 post job cleanup，均成功；中间省略段应含实际失败原因（如退出码 5 与 setUpClass 启动 server 报错），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601079

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误，需查看完整日志或测试日志产物确认退出码 5 的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601147

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419601238

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419048514) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49509075808/job/152419066714) |


## [Run #49508633635](https://github.com/sgl-project/sglang/actions/runs/49508633635)
- **分支**: `codex/ngram-npu-eight-params-20261013`
- **总耗时**: 6.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49508633635

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_dspark_npu_compact.py 失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418121008) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418598333) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418598359) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418598380) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418598392) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418598404) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418598439) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418121008







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49508633635/job/152418121040) |


## [Run #49506642604](https://github.com/sgl-project/sglang/actions/runs/49506642604)
- **分支**: `page-unified/4-linker-transform`
- **总耗时**: 21.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49506642604

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.5min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119335) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中未见 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明用例未产出日志，可能 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）或环境异常，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119335

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152410653150) |
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152410653354) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119420) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119434) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119442) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119472) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49506642604/job/152411119477) |


## [Run #49504095605](https://github.com/sgl-project/sglang/actions/runs/49504095605)
- **分支**: `perf/dspark-host-cpu-and-bubbles`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49504095605

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.3min | 代码错误 | NPU 单元测试 test_dspark_npu_compact.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152401943800) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152402493942) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152402494027) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152402494058) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152402494069) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152402494080) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152402494110) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 6s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该用例输出定位失败原因。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152401943800







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49504095605/job/152401951897) |


## [Run #49502894362](https://github.com/sgl-project/sglang/actions/runs/49502894362)
- **分支**: `fix/engine-cuda-device-max-connections`
- **总耗时**: 5.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49502894362

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152398682721) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152398682744) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152398682762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152398682778) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152398682789) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152398682971) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152397860910) |
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49502894362/job/152397860915) |


## [Run #49499960767](https://github.com/sgl-project/sglang/actions/runs/49499960767)
- **分支**: `npu/fuse-clipped-swiglu`
- **总耗时**: 19.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49499960767

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152398504753) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152398504901) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152398504944) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152398504955) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152398504980) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152398505032) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152399802862) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152399802925) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152399802946) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152399802970) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152399803006) |












### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152397942939) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152397962582) |
| multimodal-gen-test-4-npu-a3 (0) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152399802274) |
| multimodal-gen-test-4-npu-a3 (1) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49499960767/job/152399802351) |


## [Run #49489941000](https://github.com/sgl-project/sglang/actions/runs/49489941000)
- **分支**: `ecao/fix_prefill_full_graph_padding`
- **总耗时**: 6.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49489941000

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359945675) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359945720) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359945753) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359945796) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359945821) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359945853) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359459620) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49489941000/job/152359462639) |


## [Run #49477988283](https://github.com/sgl-project/sglang/actions/runs/49477988283)
- **分支**: `feat/arch35-packed-c8-sparse-kv`
- **总耗时**: 33.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49477988283

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | NPU 单元测试 test_kv_cache_configurator_npu_indexer.py 失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315070742) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 30.4min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551534) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/mem_cache/test_kv_cache_configurator_npu_indexer.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: kv_cache_configurator_npu_indexer.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315070742

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实失败原因（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551534

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315085052) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551409) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551519) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 25.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551523) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551533) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551554) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551599) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49477988283/job/152315551657) |


## [Run #49475334744](https://github.com/sgl-project/sglang/actions/runs/49475334744)
- **分支**: `npu/fuse-clipped-swiglu`
- **总耗时**: 24.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49475334744

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272600) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272634) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272637) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272645) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272679) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272683) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272711) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152358272847) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152360019909) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152360020009) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152360020012) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152360020013) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152360020069) |














### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152357826774) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152357839042) |
| multimodal-gen-test-4-npu-a3 (1) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152360019432) |
| multimodal-gen-test-4-npu-a3 (0) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49475334744/job/152360019510) |


## [Run #49474972895](https://github.com/sgl-project/sglang/actions/runs/49474972895)
- **分支**: `page-unified/4-linker-transform`
- **总耗时**: 14.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49474972895

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783227) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.7min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783511) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783227

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 artifact 上传成功和 post job cleanup，缺少测试执行与 Traceback，无法定位失败原因，需查看完整日志或测试日志 artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783511

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304392580) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304408456) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783358) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783364) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783402) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49474972895/job/152304783476) |


## [Run #49473252669](https://github.com/sgl-project/sglang/actions/runs/49473252669)
- **分支**: `feat/engram-sharded-deepep`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49473252669

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49473252669/job/152428059542) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49473252669/job/152428059626) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49473252669/job/152427495794) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49473252669/job/152427511320) |


## [Run #49470906142](https://github.com/sgl-project/sglang/actions/runs/49470906142)
- **分支**: `qwen3-vl-video-frame-group-encode`
- **总耗时**: 18.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49470906142

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.5min | 环境问题 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772534) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | 环境问题 | 日志被截断，未见具体错误，但作业在测试阶段失败且退出码5指向setUpClass阶段server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772626) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行段与 Traceback，无法确认是否为 setUpClass 阶段 server 启动失败（退出码 5）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772534

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理成功，无Traceback。退出码5通常为unittest errors，多为setUpClass时sglang server启动失败（如host OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772626

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152290938927) |
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152290939713) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772521) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772552) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772563) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49470906142/job/152291772581) |


## [Run #49463367573](https://github.com/sgl-project/sglang/actions/runs/49463367573)
- **分支**: `xpu-monokernel-framework`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49463367573

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试套件注册校验失败：XPU 测试被注册到无效的 suite 名称。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152387619072) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152388127590) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152388127615) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152388127749) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152388127807) |

- **extra-a-test-npu**: run_suite.py 的 validate_all_suites 抛出 ValueError：test_xpu_monokernel.py 的 backend=XPU，但 suite='nightly-xpu-kernel-main-2-gpu' 未在有效套件列表中注册，导致作业退出码 1。
  链接: https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152387619072





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49463367573/job/152387629975) |


## [Run #49450496245](https://github.com/sgl-project/sglang/actions/runs/49450496245)
- **分支**: `pr`
- **总耗时**: 9.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49450496245

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.7min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652678) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.5min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652696) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 2.8min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652724) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.3min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志产物。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652735) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 2.3min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652817) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.5min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652826) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.3min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652871) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234653006) |
| multimodal-gen-test-4-npu-a3 (1) | 2.6min | 环境问题 | 作业日志中未出现测试执行或失败堆栈，仅见 artifact 未找到与清理步骤，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267288) |
| multimodal-gen-test-1-npu-a3 (0) | 2.6min | 环境问题 | 日志中未出现测试执行或错误堆栈，作业在准备/清理阶段结束，疑似 runner 环境或作业配置问题。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267313) |
| multimodal-gen-test-1-npu-a3 (1) | 2.6min | 环境问题 | 日志中未出现测试失败的具体错误，仅显示未找到 diffusion-failures 目录，无法上传产物。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267337) |
| multimodal-gen-test-4-npu-a3 (0) | 2.6min | 环境问题 | 作业日志中未出现测试执行或错误堆栈，仅见 artifact 未找到与清理信息，疑似测试未实际运行或提前失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267357) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267628) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267630) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267642) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267650) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267653) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“未找到 /tmp/test-logs/*.log”，无 Traceback/RuntimeError；结合退出码 5，推测 setUpClass 阶段 server 启动失败（如 host OOM/SIGKILL），但日志缺失无法确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652678

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业直接进入清理阶段；结合退出码 5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652696

- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652724

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifacts 上传；中间省略部分未见 Traceback，但作业提前结束，疑似 NPU 环境或 server 启动失败导致用例未产出日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652735

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即失败；结合退出码5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652817

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中未见任何测试执行输出，仅提示 /tmp/test-logs/*.log 未找到，无 Traceback/RuntimeError，说明用例未真正运行，属环境或 runner 侧问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652826

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理，疑似 runner/NPU 环境异常或 setUpClass 启动 server 失败导致用例未执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234652871


- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，可见部分只有 runner 初始化、代理配置、DeprecationWarning 和 'No files were found with the provided path: diffusion-failures/'，没有 unittest 输出或 Traceback，因此无法确认是 server 启动失败还是其他原因；需查看完整日志中退出码 5 附近的错误信息。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267288

- **multimodal-gen-test-1-npu-a3 (0)**: 日志仅含 runner 初始化、action 下载、k8s 脚本与 git 清理，无 unittest 输出或 Traceback；且提示 diffusion-failures/ 无文件可上传，未见用例实际运行，失败原因需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267313

- **multimodal-gen-test-1-npu-a3 (1)**: 日志被截断，未见 Traceback/RuntimeError 等真实错误；仅提示 diffusion-failures/ 无文件可上传，作业失败原因需查看被省略的中间日志（可能为 setUpClass 阶段 server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267337

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被截断，可见部分只有 runner 初始化、action 下载和 'No files were found with the provided path: diffusion-failures/'，无 Traceback/RuntimeError，无法确认退出码 5 的具体来源，需查看完整日志中 setUpClass 阶段 server 启动报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152236267357






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234261704) |
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450496245/job/152234261754) |


## [Run #49450393918](https://github.com/sgl-project/sglang/actions/runs/49450393918)
- **分支**: `feat/router-load-based-adaptive`
- **总耗时**: 21.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49450393918

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152224704229) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152224704229

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152222313463) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152222313516) |
| sgl-router-build-aarch64 / Build sgl-router | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152222397310) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152222700219) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152222700276) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152222700355) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152222700378) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49450393918/job/152224704265) |


## [Run #49444628723](https://github.com/sgl-project/sglang/actions/runs/49444628723)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 19.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49444628723

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051587) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051587

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152202663092) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152202663107) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051621) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051624) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051660) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051738) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49444628723/job/152203051835) |


## [Run #49440729939](https://github.com/sgl-project/sglang/actions/runs/49440729939)
- **分支**: `dsv41-refactor-1126`
- **总耗时**: 37.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49440729939

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389482) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389703) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331665) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331677) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331717) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331732) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331762) |








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152191967785) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152191969153) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389339) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389382) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 19.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389403) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389418) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389596) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152192389718) |
| multimodal-gen-test-4-npu-a3 (0) | 27.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331011) |
| multimodal-gen-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331058) |
| multimodal-gen-test-1-npu-a3 (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331083) |
| multimodal-gen-test-4-npu-a3 (1) | 20.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49440729939/job/152194331094) |


## [Run #49439800599](https://github.com/sgl-project/sglang/actions/runs/49439800599)
- **分支**: `feat/arch35-packed-c8-sparse-kv`
- **总耗时**: 29.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49439800599

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372582) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372689) |
| multimodal-gen-test-4-npu-a3 (1) | 22.9min | 环境问题 | 多模态生成测试失败，失败用例日志已打包为 diffusion-failures-npu-2-part1-2.zip 上传，但日志中未显示具体错误堆栈。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018565) |
| multimodal-gen-test-4-npu-a3 (0) | 22.7min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志省略了具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018816) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192019393) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192019492) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192019531) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192019620) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192019629) |


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，均成功；失败原因位于省略的中间日志，需查看完整日志或 selected-test-logs artifact 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372689

- **multimodal-gen-test-4-npu-a3 (1)**: 作业在 4-NPU a3 上运行 multimodal-gen-test，最终上传了失败用例产物 diffusion-failures-npu-2-part1-2.zip（24261 字节），说明测试阶段有用例失败；但截断日志中未见 Traceback/RuntimeError，无法定位具体原因，需查看该 artifact 内的失败日志确认是否为 server 启动失败或 OOM。
  链接: https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018565

- **multimodal-gen-test-4-npu-a3 (0)**: 作业最终失败并上传 diffusion-failures-npu-2-part0-2.zip（2个文件），说明生成用例有失败；但日志中间被省略，未见 Traceback/RuntimeError，无法确认是精度、性能还是环境问题，需查看该产物或完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018816






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152189928157) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152189928339) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372539) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372681) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372685) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372731) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372793) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152190372821) |
| multimodal-gen-test-1-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018518) |
| multimodal-gen-test-1-npu-a3 (1) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49439800599/job/152192018566) |


## [Run #49425016944](https://github.com/sgl-project/sglang/actions/runs/49425016944)
- **分支**: `fix/chat-caller-text-control-tokens`
- **总耗时**: 14.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49425016944

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.2min | 其他 | 日志被截断，未见真实错误信息，仅显示测试日志产物上传成功与清理流程。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908467) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908606) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908467

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为正常收尾步骤（上传 selected-test-logs、git 清理、orphan 进程清理），无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908606

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135455228) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135455261) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908548) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908611) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908706) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49425016944/job/152135908730) |


## [Run #49424075896](https://github.com/sgl-project/sglang/actions/runs/49424075896)
- **分支**: `fix/chat-caller-text-control-tokens`
- **总耗时**: 6.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49424075896

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见实际测试失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405733) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.4min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405763) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405765) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.4min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405788) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.3min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405832) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实失败错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405834) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405733

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与清理，均正常；中间省略部分可能含 Traceback，但当前片段无退出码5或异常证据，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405763

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405765

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405788

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传（895字节）和 post job 清理，均成功；缺少测试执行段与 Traceback，无法确认退出码5的具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405832

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段可能含 Traceback/RuntimeError，需查看完整日志定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152132405834

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152131999120) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49424075896/job/152131999131) |


## [Run #49409886108](https://github.com/sgl-project/sglang/actions/runs/49409886108)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 7.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49409886108

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.8min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083158899) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.7min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159024) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.7min | 环境问题 | 日志被截断，未见具体错误，但作业在测试阶段失败且退出码5，疑似setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159061) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159107) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.1min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159182) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.7min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159216) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段可能含 Traceback/退出码 5，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083158899

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，缺少测试执行与 Traceback/RuntimeError，无法定位失败原因，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159024

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理成功，无Traceback/RuntimeError。退出码5表示unittest存在errors，常见于setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159061

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 和 post job cleanup，均成功；中间省略段才含真正失败点，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159107

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的中间日志定位真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159182

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段才可能含 Traceback/退出码 5 的用例错误，需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152083159216

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152082471023) |
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49409886108/job/152082471108) |


## [Run #49407368270](https://github.com/sgl-project/sglang/actions/runs/49407368270)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 13.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49407368270

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.9min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086406) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086505) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086525) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086554) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码 5 相关输出，无法定位根因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086406

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均正常；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086505

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段可能含 Traceback/退出码 5，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086525

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086554

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152073451086) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152073451233) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086598) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49407368270/job/152074086642) |


## [Run #49391626617](https://github.com/sgl-project/sglang/actions/runs/49391626617)
- **分支**: `lsyin/lora-flag-rename`
- **总耗时**: 13.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49391626617

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413311) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.9min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413381) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.9min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413410) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413311

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略部分可能含 Traceback，但当前片段无任何错误或退出码信息，需查看完整日志（尤其 setUpClass/server 启动段）确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413381

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError；失败原因需查看被省略的测试执行段（如退出码 5 对应的 setUpClass 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413410

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152017646470) |
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152017646471) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413426) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413448) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49391626617/job/152018413543) |


## [Run #49389590712](https://github.com/sgl-project/sglang/actions/runs/49389590712)
- **分支**: `lsyin/lora-flag-rename`
- **总耗时**: 10.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49389590712

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004597) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.4min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004612) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004650) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.5min | 其他 | 日志被截断，未见具体错误信息，仅显示测试日志产物上传成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004689) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.4min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004695) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004891) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError 或退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004597

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004612

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004650

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job cleanup，均正常；中间省略段应含实际失败点（如退出码 5 对应的 unittest errors / server 启动失败），需查看完整日志或 selected-test-logs 产物确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004689

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError，无法定位退出码 5 的具体原因，需查看完整日志中 setUpClass 或 server 启动部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004695

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 和 post job cleanup，均正常；中间省略段应含实际失败点（如退出码 5 对应的 unittest errors / server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152011004891

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152010301725) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49389590712/job/152010301777) |


## [Run #49345898549](https://github.com/sgl-project/sglang/actions/runs/49345898549)
- **分支**: `qwen-vl-video-decode-executor`
- **总耗时**: 13.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49345898549

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.8min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49345898549/job/151854420128) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49345898549/job/151854420128

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49345898549/job/151853843575) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49345898549/job/151853843666) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49345898549/job/151854420169) |


## [Run #49330982377](https://github.com/sgl-project/sglang/actions/runs/49330982377)
- **分支**: `qfv/qwen4-cookbook-page-cache-prefetch`
- **总耗时**: 5.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49330982377

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 其他 | 作业在第71/87个测试脚本执行期间被外部取消，非测试断言失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49330982377/job/151800149129) |

- **extra-a-test-npu**: 日志显示前70个脚本均通过，第71个 test_fp4_moe_methods.py 刚启动即出现 'The operation was canceled'，随后进入清理阶段，无 Traceback 或退出码5，属作业被取消而非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49330982377/job/151800149129

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49330982377/job/151800149124) |


## [Run #49191088310](https://github.com/sgl-project/sglang/actions/runs/49191088310)
- **分支**: `exp/npu-dsa-token-dcp-pd`
- **总耗时**: 14.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49191088310

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.5min | 环境问题 | 日志被截断，未包含实际失败错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185662843) |

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（尤其 Traceback/RuntimeError 及退出码）才能判断。
  - 失败用例: npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py, npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185662843

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185664008) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185664133) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185664647) |
| multimodal-gen-test-4-npu-a3 (0) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185664678) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665134) |
| multimodal-gen-test-4-npu-a3 (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665149) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 20.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665471) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665584) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665670) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665679) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665818) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665971) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49191088310/job/152185665992) |


## [Run #48904695563](https://github.com/sgl-project/sglang/actions/runs/48904695563)
- **分支**: `skyopt/muse-attn-allreduce-boundary`
- **总耗时**: 14.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48904695563

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235625129) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235625657) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出定位失败原因。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235625129


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235625565) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235625567) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235625609) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904695563/job/152235626837) |


---
*Auto-generated by ci_monitor.py*