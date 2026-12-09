# NPU CI 执行监控（2026-12-09）
**生成时间**: 2026-12-10 07:22
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-09 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 230

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1224 个 | 失败 217 个 | 成功 Job 平均耗时 8.1min
- **Run 执行情况**: 成功 167 个 | 失败 63 个 | 成功 Run 平均耗时 20.4min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.5min | #48282471709 | [job link](https://github.com/sgl-project/sglang/actions/runs/48282471709/job/148229770009) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.8min | #48093159494 | [job link](https://github.com/sgl-project/sglang/actions/runs/48093159494/job/147615152517) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 28.7min | #48223448800 | [job link](https://github.com/sgl-project/sglang/actions/runs/48223448800/job/148030884536) |
| multimodal-gen-test-4-npu-a3 (0) | 26.8min | #48223448800 | [job link](https://github.com/sgl-project/sglang/actions/runs/48223448800/job/148032138362) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.9min | #48093159494 | [job link](https://github.com/sgl-project/sglang/actions/runs/48093159494/job/147612508646) |
| multimodal-gen-test-4-npu-a3 (0) | 24.7min | #48282471709 | [job link](https://github.com/sgl-project/sglang/actions/runs/48282471709/job/148231712485) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.6min | #48217908714 | [job link](https://github.com/sgl-project/sglang/actions/runs/48217908714/job/148010914897) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 24.5min | #48223448800 | [job link](https://github.com/sgl-project/sglang/actions/runs/48223448800/job/148030884547) |
| multimodal-gen-test-4-npu-a3 (0) | 24.5min | #48093159494 | [job link](https://github.com/sgl-project/sglang/actions/runs/48093159494/job/147615151951) |
| multimodal-gen-test-4-npu-a3 (1) | 23.7min | #48282471709 | [job link](https://github.com/sgl-project/sglang/actions/runs/48282471709/job/148231712378) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.9min | #48255792296 | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711162) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.6min | #48253508274 | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020100) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.5min | #48228044643 | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153437) |
| extra-a-test-npu | 10.7min | #48215165669 | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148003447907) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.4min | #48218625756 | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323864) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.4min | #48143072024 | [job link](https://github.com/sgl-project/sglang/actions/runs/48143072024/job/147750572612) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.2min | #48190846753 | [job link](https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918580167) |
| extra-a-test-npu | 7.0min | #48222378748 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148026932423) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | #48243347526 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148259) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.6min | #48243347526 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148139) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-a-test-npu | 230 | 178 | 49 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148212777980)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48277077585/job/148213688893)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200244440)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193013904)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148191862030) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 162 | 133 | 0 | 24 | 5 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 162 | 130 | 2 | 21 | 9 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368747385)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918580167) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 145 | 117 | 1 | 22 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323864) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 159 | 129 | 0 | 22 | 8 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 146 | 118 | 0 | 22 | 6 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 160 | 130 | 0 | 21 | 9 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_c128_sidecar_component.py` | 50 | 3 | 47 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148212777980)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48277077585/job/148213688893)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193013904) |
| `npu_dp_attention.py` | 18 | 17 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918580167) |
| `npu_moe_runner_backend.py` | 16 | 15 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323864) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #48228044643<br>[#51372 [Chore] deps: Upgrade to Torch 2.15 and CUDA 13.4](https://github.com/sgl-project/sglang/pull/51372) | `em-dreyer/torch215-cu134` | 67.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48228044643) |
| #48257940862<br>[#49014 [Feat] nemotron_labs_diffusion: Add self-speculative decoding](https://github.com/sgl-project/sglang/pull/49014) | `feat/nemotronlabs-diffusion-self-speculation` | 65.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48257940862) |
| #48253973093<br>[#55135 [Feat] session: Fork a streaming session by reference](https://github.com/sgl-project/sglang/pull/55135) | `yinwei/session-fork` | 64.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48253973093) |
| #48259494199<br>[#56538 [Perf] [AMD] dsa: LL top-k for the gfx950 DCP decode indexer under the Kimi-K3.1 runtime master](https://github.com/sgl-project/sglang/pull/56538) | `kevin/amd-rocm-runtime-defaults` | 57.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48259494199) |
| #48259506987<br>[#43603 [Feat] offloader: Add a public weight offloader factory and post-load hook](https://github.com/sgl-project/sglang/pull/43603) | `feat/plugin-weight-offloader` | 56.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48259506987) |
| #48260314218<br>[#56637 [Perf] [AMD] dflash: Attend the DCP draft verify window with a gfx950 kernel](https://github.com/sgl-project/sglang/pull/56637) | `kevin/dflash-dcp-window-mla-gfx950` | 53.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48260314218) |
| #48260685600<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 51.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48260685600) |
| #48260846016<br>[#54403 [Fix] srt: Honor FlashInfer availability across backends](https://github.com/sgl-project/sglang/pull/54403) | `dev/dlal/flashinfer-availability-guards` | 51.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48260846016) |
| #48260746909<br>[#56538 [Perf] [AMD] dsa: LL top-k for the gfx950 DCP decode indexer under the Kimi-K3.1 runtime master](https://github.com/sgl-project/sglang/pull/56538) | `kevin/dcp-ll-topk-gfx950` | 50.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48260746909) |
| #48260866796 | `kevin/dflash-ctx-kv-dcp-one-launch` | 50.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48260866796) |
| #48261534115<br>[#51970 [Fix] pd: Fail a prefill room whose KV transfer never ends (default off)](https://github.com/sgl-project/sglang/pull/51970) | `pd-prefill-transfer-timeout` | 47.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48261534115) |
| #48262165017<br>[#54949 [Feat] scheduler: Small class and age caps for shortest-prefill-first](https://github.com/sgl-project/sglang/pull/54949) | `pohanh/prefill-chunk-share` | 44.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48262165017) |
| #48231142445 | `qwen38-ts-hc-mix` | 32.5min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48231142445) |
| #48231137740 | `qwen38-ts-qsa-sparse-attention` | 32.5min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48231137740) |
| #48231152695 | `qwen38-ts-qsa-indexer` | 32.4min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48231152695) |
| #48249440562<br>[#51282 [Feat] Step5: Add Step-5-Preview model support](https://github.com/sgl-project/sglang/pull/51282) | `step5-preview-basic` | 26.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48249440562) |
| #48248633802<br>[#52940 [Fix] mem-cache: Retain SWA behind the replay-trimmed prefix frontier](https://github.com/sgl-project/sglang/pull/52940) | `fix-swa-replay-retention` | 25.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48248633802) |
| #48265502579<br>[#46323 [Perf] [AMD] deterministic: Faster Triton MoE config above 64 tokens on gfx950](https://github.com/sgl-project/sglang/pull/46323) | `rocm-deterministic-moe-config-gfx950` | 24.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48265502579) |
| #48265412358<br>[#54381 [Refactor] dspark: Remove optimizations owned by the NVIDIA megakernel](https://github.com/sgl-project/sglang/pull/54381) | `dsv41-move/dspark-delete-moved` | 24.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48265412358) |
| #48253210232<br>[#55935 [Perf] kv-shard: Free tree-held KV pages by their rotation phase](https://github.com/sgl-project/sglang/pull/55935) | `kvshard/nosync-b3-tree-phases` | 23.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48253210232) |
| #48254287531<br>[#56165 [Fix] VLM: Keep Kimi-K2.5/K3 image preprocessing on the GPU on ROCm](https://github.com/sgl-project/sglang/pull/56165) | `kimi-rocm-device-preprocess` | 23.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48254287531) |
| #48254546154<br>[#55650 [Fix] kimi: Retry Kimi-K2.5/K3 image preprocessing on CPU after a GPU OOM](https://github.com/sgl-project/sglang/pull/55650) | `mm-kimi-gpu-oom-cpu-retry` | 21.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48254546154) |
| #48252703763<br>[#56564 [Fix] [AMD] muse-spark: Serve Muse Spark on MI455X (gfx1250) without launch-script environment](https://github.com/sgl-project/sglang/pull/56564) | `muse-gfx1250-serve` | 21.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48252703763) |
| #48218625756 | `step5-preview-basic` | 21.4min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48218625756) |
| #48284141062<br>[#55504 [Fix] multimodal: Decode on the serving GPU in legacy io threads](https://github.com/sgl-project/sglang/pull/55504) | `mm-io-thread-base-gpu` | 20.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48284141062) |
| #48215165669 | `npu-unit-tests` | 20.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48215165669) |
| #48266826292<br>[#56395 [Feat] spec: Record --speculative-token-map from a profiling run](https://github.com/sgl-project/sglang/pull/56395) | `qfv/spec-token-freq-pgo` | 19.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48266826292) |
| #48252376561<br>[#50295 [Test] [NPU] rl: Add phase 2 routed expert and deterministic inference coverage](https://github.com/sgl-project/sglang/pull/50295) | `test/npu-rl-phase2` | 19.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48252376561) |
| #48271554340<br>[#56546 [Perf] [AMD] dsa: Fuse the fp8_ds_mla KV store into the gfx950 indexer front](https://github.com/sgl-project/sglang/pull/56546) | `kevin/dsa-indexer-front-kv-store` | 18.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48271554340) |
| #48255792296<br>[#55190 [Perf] [AMD] qsa: Qwen4 Day0-1 Split-K sparse decode and verify attention that reads the KV pool in place on HIP](https://github.com/sgl-project/sglang/pull/55190) | `perf/qwen4-qsa` | 18.8min | 2 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48255792296) |
| #48270964407<br>[#51970 [Fix] pd: Fail a prefill room whose KV transfer never ends (default off)](https://github.com/sgl-project/sglang/pull/51970) | `pd-prefill-transfer-timeout` | 18.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48270964407) |
| #48285004866<br>[#51068 [Perf] hicache: split HiCache Mamba state loads over a CTA quota](https://github.com/sgl-project/sglang/pull/51068) | `split50156/hicache-mamba-load-block-quota` | 18.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48285004866) |
| #48271137830<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 18.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48271137830) |
| #48266298767<br>[#56508 [Fix] weight_cache: Prepare the model config the same way on the daem…](https://github.com/sgl-project/sglang/pull/56508) | `weight-cache/daemon-config-prep` | 18.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48266298767) |
| #48271891502 | `kevin/amd-rocm-runtime-defaults` | 17.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48271891502) |
| #48272165546 | `kevin/dflash-ctx-kv-dcp-one-launch` | 17.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48272165546) |
| #48245641164<br>[#52593 [Feat] models: Support Ling-3.2 VLM with native MTP and DSpark](https://github.com/sgl-project/sglang/pull/52593) | `feat/ling-3.2-vl` | 17.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48245641164) |
| #48253508274<br>[#55190 [Perf] [AMD] qsa: Qwen4 Day0-1 Split-K sparse decode and verify attention that reads the KV pool in place on HIP](https://github.com/sgl-project/sglang/pull/55190) | `perf/qwen4-qsa` | 16.3min | 2 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48253508274) |
| #48277929597<br>[#54078 [Fix] tool_call: Reject incomplete tool calls on natural stop and forbid Anthropic silent empty-dict fallback](https://github.com/sgl-project/sglang/pull/54078) | `fix/toolcall-natural-stop-and-anthropic-no-empty-fallback` | 14.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48277929597) |
| #48267409399<br>[#44702 [Feat] model-loader: Add model-aware checkpoint shard selection for Qwen MTP](https://github.com/sgl-project/sglang/pull/44702) | `zhy76/mtp-default-shard-selection` | 14.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48267409399) |
| #48322323413<br>[#56300 [Fix] [XPU] models: Fix MiniMax-M2 qk-norm, Llama-4 vision detection, LTX-2 vocoder and diffusers video task type](https://github.com/sgl-project/sglang/pull/56300) | `xpu-p1-model-fixes` | 12.9min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48322323413) |
| #48143072024<br>[#55504 [Fix] multimodal: Decode on the serving GPU in legacy io threads](https://github.com/sgl-project/sglang/pull/55504) | `mm-io-thread-base-gpu` | 10.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48143072024) |
| #48255849202<br>[#56041 [Fix] model-loader: Load inline-only ModelOpt mixed-precision configs](https://github.com/sgl-project/sglang/pull/56041) | `fix/modelopt-inline-mixed-quant-config` | 9.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48255849202) |
| #48190846753<br>[#55504 [Fix] multimodal: Decode on the serving GPU in legacy io threads](https://github.com/sgl-project/sglang/pull/55504) | `mm-io-thread-base-gpu` | 9.3min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48190846753) |
| #48259025100<br>[#56385 [Fix] [NPU] moe: Require fused GMM1 when enabled for W4A8 and W8A8 experts](https://github.com/sgl-project/sglang/pull/56385) | `fuse-fail` | 8.7min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48259025100) |
| #48247003549<br>[#56593 [Perf] logprob: Build flat prompt top logprobs from the forward's spans without a list per row](https://github.com/sgl-project/sglang/pull/56593) | `oss-sync-2f8270b408` | 7.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48247003549) |
| #48222378748 | `npu-unit-tests` | 7.8min | 9 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48222378748) |
| #48243347526<br>[#50049 [Perf] dspark: Write verify ids in place and fuse spec relay gather](https://github.com/sgl-project/sglang/pull/50049) | `dspark-greedy-verify-tail-glue` | 7.5min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48243347526) |
| #48271307281<br>[#47193 [Perf] [AMD] attention: Switch MLA decode to Aiter on gfx1250](https://github.com/sgl-project/sglang/pull/47193) | `marv/use_aiter_mla_decode_gfx1250` | 7.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48271307281) |
| #48268970622<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 7.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48268970622) |
| #48246940548<br>[#56344 [Fix] multimodal: Derive per-token modalities from item offsets instead of storing them](https://github.com/sgl-project/sglang/pull/56344) | `lsyin/session-mm-token-modalities` | 7.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48246940548) |
| #48249059284 | `step5-preview-basic` | 6.8min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48249059284) |
| #48274309298<br>[#56252 [Feat] hicache: Add GPU page staging for page-unified direct-linker](https://github.com/sgl-project/sglang/pull/56252) | `page-unified/4b-linker-staging` | 6.4min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48274309298) |
| #48277077585<br>[#54070 [Fix] kimi-k3: Fix named tool_choice repeat loops, response escapes, and unbounded index regex](https://github.com/sgl-project/sglang/pull/54070) | `fix/kimik3-named-tool-choice` | 6.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48277077585) |
| #48271180977 | `kevin/dflash-ctx-kv-dcp-one-launch` | 6.0min | 7 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48271180977) |
| #48271159818 | `jimmy/beam-rust-frontend` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48271159818) |
| #48253845601 | `jimmy/beam-rust-frontend` | 5.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48253845601) |
| #48255541887 | `jimmy/beam-rust-frontend` | 5.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48255541887) |
| #48244814126<br>[#55257 [Feat] [NPU] engram: Support host offload for DeepSeek-V4.1 INT8 tables](https://github.com/sgl-project/sglang/pull/55257) | `engram-int8` | 5.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48244814126) |
| #48270683366<br>[#56551 [Perf] [AMD] moe: Sort Kimi-K3 A8W4 routes with an in-tree counting sort on gfx950](https://github.com/sgl-project/sglang/pull/56551) | `kevin/k31-a8w4-counting-sort` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48270683366) |
| #48270849154<br>[#56218 [Perf] [AMD] dflash: Fuse the Domino corrector rollout launches](https://github.com/sgl-project/sglang/pull/56218) | `kevin/dflash-domino-fused-rollout-v2` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48270849154) |
| #48161532468<br>[#56021 [Fix] function_call: Preserve text around streamed Ling3 tool calls](https://github.com/sgl-project/sglang/pull/56021) | `fix/ling3-preserve-streamed-text` | 5.1min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48161532468) |
| #48256917489<br>[#56025 [Perf] [AMD] quark: Reduce the W4A16 MoE top-k combine in one triton_kernels kernel](https://github.com/sgl-project/sglang/pull/56025) | `amd/quark-w4a16-reduce-combine` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48256917489) |

---


## [Run #48322323413](https://github.com/sgl-project/sglang/actions/runs/48322323413)
- **分支**: `xpu-p1-model-fixes`
- **总耗时**: 12.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48322323413

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.7min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368747385) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致 unittest errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368747385

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368283838) |
| extra-a-test-npu | 3.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368283904) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368747271) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368747316) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48322323413/job/148368747348) |


## [Run #48285004866](https://github.com/sgl-project/sglang/actions/runs/48285004866)
- **分支**: `split50156/hicache-mamba-load-block-quota`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48285004866

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237889190) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237889246) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237486200) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237486275) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237889037) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237889045) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237889046) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48285004866/job/148237889065) |


## [Run #48284141062](https://github.com/sgl-project/sglang/actions/runs/48284141062)
- **分支**: `mm-io-thread-base-gpu`
- **总耗时**: 20.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48284141062

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48284141062/job/148234955278) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48284141062/job/148234449007) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48284141062/job/148234453392) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48284141062/job/148234955104) |


## [Run #48277929597](https://github.com/sgl-project/sglang/actions/runs/48277929597)
- **分支**: `fix/toolcall-natural-stop-and-anthropic-no-empty-fallback`
- **总耗时**: 14.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48277929597

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148212777980) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148215760912) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148215760914) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以退出码 255 结束。日志省略段未给出具体 Traceback，需查看该用例详细输出定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148212777980



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148212779828) |
| sgl-router-build-aarch64 / Build sgl-router | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48277929597/job/148212913861) |


## [Run #48277077585](https://github.com/sgl-project/sglang/actions/runs/48277077585)
- **分支**: `fix/kimik3-named-tool-choice`
- **总耗时**: 6.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48277077585

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48277077585/job/148213688893) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48277077585/job/148213688893

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48277077585/job/148213688862) |
| sgl-router-build-aarch64 / Build sgl-router | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48277077585/job/148213855140) |


## [Run #48274309298](https://github.com/sgl-project/sglang/actions/runs/48274309298)
- **分支**: `page-unified/4b-linker-staging`
- **总耗时**: 6.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48274309298

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.9min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200244440) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200579607) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200579623) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200579732) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200579738) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200579753) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200579759) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_linker_page_staging.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，进程退出码 1。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200244440







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48274309298/job/148200244532) |


## [Run #48272165546](https://github.com/sgl-project/sglang/actions/runs/48272165546)
- **分支**: `kevin/dflash-ctx-kv-dcp-one-launch`
- **总耗时**: 17.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48272165546

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193013904) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193013904

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193040310) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193569512) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193569520) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193569577) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193569610) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193569618) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48272165546/job/148193570067) |


## [Run #48271891502](https://github.com/sgl-project/sglang/actions/runs/48271891502)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 17.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48271891502

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | NPU 单元测试 test_npu_c128_sidecar_component.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148191862030) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因（可能是 setUpClass 阶段 server 启动失败或断言错误）。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148191862030

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148191862142) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148192288275) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148192288310) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148192288321) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148192288347) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148192288358) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271891502/job/148192288420) |


## [Run #48271554340](https://github.com/sgl-project/sglang/actions/runs/48271554340)
- **分支**: `kevin/dsa-indexer-front-kv-store`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48271554340

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148190693053) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的报错详情。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148190693053

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148190699952) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148191190772) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148191190780) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148191190851) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148191190887) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148191190998) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271554340/job/148191191287) |


## [Run #48271307281](https://github.com/sgl-project/sglang/actions/runs/48271307281)
- **分支**: `marv/use_aiter_mla_decode_gfx1250`
- **总耗时**: 7.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48271307281

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.0min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193380032) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193820795) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193820819) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193820821) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193820858) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193820967) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193821062) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193380032







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271307281/job/148193379991) |


## [Run #48271180977](https://github.com/sgl-project/sglang/actions/runs/48271180977)
- **分支**: `kevin/dflash-ctx-kv-dcp-one-launch`
- **总耗时**: 6.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48271180977

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189442382) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.8min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传后正常清理，失败原因需结合省略的中间日志确认 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988151) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.9min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示 artifact 上传和清理过程 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988157) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.9min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传与清理阶段正常结束，失败原因需结合省略的中间日志确认。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988197) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.8min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传后正常清理，失败原因需结合省略部分确认 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988282) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.9min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988300) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.8min | 环境问题 | 测试日志未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988315) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体 Traceback 被省略，需查看该用例的详细输出以定位原因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189442382

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分显示 checkout、artifact 上传均成功，仅有 Node.js 弃用警告，无 Traceback 或退出码 5 的直接证据；失败点位于省略的中间测试阶段，需查看完整日志定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988151

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中可见部分均为 runner 初始化、action 下载、artifact 上传（423字节）及 post job 清理，未出现 Traceback/RuntimeError 或退出码 5 的具体错误。需查看被省略的中间日志确认 setUpClass 阶段 server 启动失败原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988157

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志仅显示 checkout、下载 action、上传 artifact 和 post job cleanup，均成功；无 Traceback/RuntimeError。退出码 5 对应的 unittest errors 应在被省略的中间段，需查看完整日志定位 setUpClass 中 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988197

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅显示 checkout、下载 action、上传 selected-test-logs artifact（423字节）及 post job cleanup，无 Traceback/RuntimeError。退出码 5 对应 unittest errors，通常为 setUpClass 中 sglang server 启动失败（host OOM 或 SIGKILL），但具体错误在被省略的中间日志中，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988282

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅包含 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常结束；中间省略部分才含测试执行结果，但未提供 Traceback/RuntimeError 等真实错误，无法判断是否为 setUpClass 启动失败或退出码 5 的具体来源。
  链接: https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988300

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189988315

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271180977/job/148189442502) |


## [Run #48271159818](https://github.com/sgl-project/sglang/actions/runs/48271159818)
- **分支**: `jimmy/beam-rust-frontend`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48271159818

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.0min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271159818/job/148189377136) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48271159818/job/148189377136

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271159818/job/148189381769) |
| sgl-router-build-aarch64 / Build sgl-router | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271159818/job/148189491718) |


## [Run #48271137830](https://github.com/sgl-project/sglang/actions/runs/48271137830)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48271137830

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.3min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189356858) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189356858

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189356787) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189797810) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189797833) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189797856) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189797885) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189797900) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48271137830/job/148189798013) |


## [Run #48270964407](https://github.com/sgl-project/sglang/actions/runs/48270964407)
- **分支**: `pd-prefill-transfer-timeout`
- **总耗时**: 18.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48270964407

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148188732170) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148188732170

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148188732151) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148189199762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148189199819) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148189199895) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148189199913) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148189199968) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270964407/job/148189200014) |


## [Run #48270849154](https://github.com/sgl-project/sglang/actions/runs/48270849154)
- **分支**: `kevin/dflash-domino-fused-rollout-v2`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48270849154

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48270849154/job/148188323604) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 6 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48270849154/job/148188323604

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270849154/job/148188323436) |


## [Run #48270683366](https://github.com/sgl-project/sglang/actions/runs/48270683366)
- **分支**: `kevin/k31-a8w4-counting-sort`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48270683366

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48270683366/job/148187762636) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出定位具体异常。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48270683366/job/148187762636

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48270683366/job/148187762727) |


## [Run #48268970622](https://github.com/sgl-project/sglang/actions/runs/48268970622)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 7.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48268970622

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148181846108) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148182334278) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148182334288) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148182334297) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148182334385) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148182334507) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148182334735) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148181846108







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48268970622/job/148181846067) |


## [Run #48267409399](https://github.com/sgl-project/sglang/actions/runs/48267409399)
- **分支**: `zhy76/mtp-default-shard-selection`
- **总耗时**: 14.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48267409399

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179069582) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179509731) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179509748) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179509778) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179509784) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179509805) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179509880) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179069582







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48267409399/job/148179069670) |


## [Run #48266826292](https://github.com/sgl-project/sglang/actions/runs/48266826292)
- **分支**: `qfv/spec-token-freq-pgo`
- **总耗时**: 19.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48266826292

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148221520558) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148222020047) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148222020161) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148222020387) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148222020558) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148222028168) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148221520558






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148221520484) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48266826292/job/148222019950) |


## [Run #48266298767](https://github.com/sgl-project/sglang/actions/runs/48266298767)
- **分支**: `weight-cache/daemon-config-prep`
- **总耗时**: 18.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48266298767

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | 单元测试 test_npu_c128_sidecar_component.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177096244) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177515351) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177515393) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177515474) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177515500) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177515501) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177515520) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177096244







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48266298767/job/148177101444) |


## [Run #48265502579](https://github.com/sgl-project/sglang/actions/runs/48265502579)
- **分支**: `rocm-deterministic-moe-config-gfx950`
- **总耗时**: 24.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48265502579

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148212834403) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148213191932) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148213191938) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148213192058) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148213192103) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148213192124) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148213192242) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148212834403







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265502579/job/148212834533) |


## [Run #48265412358](https://github.com/sgl-project/sglang/actions/runs/48265412358)
- **分支**: `dsv41-move/dspark-delete-moved`
- **总耗时**: 24.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48265412358

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148169702241) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148170629249) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148170629351) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148170629452) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148170629466) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148170629511) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148170629540) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148169702241







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265412358/job/148169702160) |


## [Run #48262165017](https://github.com/sgl-project/sglang/actions/runs/48262165017)
- **分支**: `pohanh/prefill-chunk-share`
- **总耗时**: 44.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48262165017

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148158752889) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148159209759) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148159209794) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148159209796) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148159209799) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148159209816) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148159209837) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148158752889







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48262165017/job/148158767402) |


## [Run #48261534115](https://github.com/sgl-project/sglang/actions/runs/48261534115)
- **分支**: `pd-prefill-transfer-timeout`
- **总耗时**: 47.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48261534115

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148156655655) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148157029196) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148157029226) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148157029248) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148157029254) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148157029301) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148157029727) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148156655655







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48261534115/job/148156655552) |


## [Run #48260866796](https://github.com/sgl-project/sglang/actions/runs/48260866796)
- **分支**: `kevin/dflash-ctx-kv-dcp-one-launch`
- **总耗时**: 50.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48260866796

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154458421) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154845440) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154845472) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154845558) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154845570) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154845594) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154845727) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154458421







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48260866796/job/148154474108) |


## [Run #48260846016](https://github.com/sgl-project/sglang/actions/runs/48260846016)
- **分支**: `dev/dlal/flashinfer-availability-guards`
- **总耗时**: 51.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48260846016

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154285581) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154864229) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154864246) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154864290) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154864293) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154864344) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154864403) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154285581







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48260846016/job/148154287552) |


## [Run #48260746909](https://github.com/sgl-project/sglang/actions/runs/48260746909)
- **分支**: `kevin/dcp-ll-topk-gfx950`
- **总耗时**: 50.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48260746909

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154045235) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154465820) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154465825) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154465914) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154465948) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154465950) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154466100) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154045235







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48260746909/job/148154059091) |


## [Run #48260685600](https://github.com/sgl-project/sglang/actions/runs/48260685600)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 51.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48260685600

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | NPU 单元测试 test_npu_c128_sidecar_component.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148153765062) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148154235997) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148154236016) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148154236040) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148154236140) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148154236157) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148154236235) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148153765062







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48260685600/job/148153764950) |


## [Run #48260314218](https://github.com/sgl-project/sglang/actions/runs/48260314218)
- **分支**: `kevin/dflash-dcp-window-mla-gfx950`
- **总耗时**: 53.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48260314218

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152462352) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152895363) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152895426) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152895497) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152895980) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152904400) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152904625) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 4s），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152462352







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48260314218/job/148152463346) |


## [Run #48259506987](https://github.com/sgl-project/sglang/actions/runs/48259506987)
- **分支**: `feat/plugin-weight-offloader`
- **总耗时**: 56.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48259506987

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150420658) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150831905) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150831936) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150831948) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150831953) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150831958) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150832008) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150420658







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48259506987/job/148150424850) |


## [Run #48259494199](https://github.com/sgl-project/sglang/actions/runs/48259494199)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 57.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48259494199

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148149693278) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148150145212) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148150145216) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148150145219) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148150145237) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148150145251) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148150145258) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148149693278







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48259494199/job/148149710803) |


## [Run #48259025100](https://github.com/sgl-project/sglang/actions/runs/48259025100)
- **分支**: `fuse-fail`
- **总耗时**: 8.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48259025100

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148418699738) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148419252913) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148419252918) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148419252952) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148419252976) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148419253102) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148419253454) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 6 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148418699738







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48259025100/job/148418699851) |


## [Run #48257940862](https://github.com/sgl-project/sglang/actions/runs/48257940862)
- **分支**: `feat/nemotronlabs-diffusion-self-speculation`
- **总耗时**: 65.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48257940862

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145091960) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145510306) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145510366) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145510372) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145510377) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145510394) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145510423) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145091960







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48257940862/job/148145091921) |


## [Run #48256917489](https://github.com/sgl-project/sglang/actions/runs/48256917489)
- **分支**: `amd/quark-w4a16-reduce-combine`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48256917489

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48256917489/job/148156907540) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 6 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位是 setUpClass 启动失败还是断言错误。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48256917489/job/148156907540

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48256917489/job/148156935014) |


## [Run #48255849202](https://github.com/sgl-project/sglang/actions/runs/48255849202)
- **分支**: `fix/modelopt-inline-mixed-quant-config`
- **总耗时**: 9.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48255849202

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.8min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48255849202/job/148137982842) |

- **extra-a-test-npu**: TIMINGS 显示 test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的报错详情（可能为 setUpClass 阶段 server 启动失败）。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48255849202/job/148137982842

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255849202/job/148137982758) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255849202/job/148138312855) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255849202/job/148138312866) |


## [Run #48255792296](https://github.com/sgl-project/sglang/actions/runs/48255792296)
- **分支**: `perf/qwen4-qsa`
- **总耗时**: 18.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48255792296

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137368645) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.9min | 环境问题 | 日志中未见测试失败的具体错误，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711162) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137368645

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志仅显示 runner 启动、下载 action、上传 artifact 和 post job cleanup，均正常完成；关键测试执行段被省略，无法定位真实错误。若退出码为 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看完整日志中的 Traceback/RuntimeError。
  链接: https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711162

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137368704) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711203) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711224) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711236) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711239) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255792296/job/148137711285) |


## [Run #48255541887](https://github.com/sgl-project/sglang/actions/runs/48255541887)
- **分支**: `jimmy/beam-rust-frontend`
- **总耗时**: 5.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48255541887

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48255541887/job/148136428535) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48255541887/job/148136428535

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255541887/job/148136428494) |
| sgl-router-build-aarch64 / Build sgl-router | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48255541887/job/148136519055) |


## [Run #48254546154](https://github.com/sgl-project/sglang/actions/runs/48254546154)
- **分支**: `mm-kimi-gpu-oom-cpu-retry`
- **总耗时**: 21.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48254546154

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48254546154/job/148133136564) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出定位失败原因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48254546154/job/148133136564

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254546154/job/148133136571) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254546154/job/148133540836) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254546154/job/148133540868) |


## [Run #48254287531](https://github.com/sgl-project/sglang/actions/runs/48254287531)
- **分支**: `kimi-rocm-device-preprocess`
- **总耗时**: 23.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48254287531

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132255170) |

- **extra-a-test-npu**: TIMINGS 显示 test_npu_c128_sidecar_component.py passed:false（耗时5秒），其余用例均通过；该用例失败使进程以退出码 255 结束，具体错误需查看该用例的 Traceback。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132255170

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132255214) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132625580) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132625623) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132625646) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132625680) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132625731) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48254287531/job/148132625767) |


## [Run #48253973093](https://github.com/sgl-project/sglang/actions/runs/48253973093)
- **分支**: `yinwei/session-fork`
- **总耗时**: 64.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48253973093

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | NPU 单元测试 test_npu_c128_sidecar_component.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146042078) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146424576) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146424590) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146424622) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146424661) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146424662) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146424669) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146042078







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253973093/job/148146041986) |


## [Run #48253845601](https://github.com/sgl-project/sglang/actions/runs/48253845601)
- **分支**: `jimmy/beam-rust-frontend`
- **总耗时**: 5.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48253845601

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48253845601/job/148130797763) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5s），其余用例均通过；该用例失败使进程以退出码 255 结束，具体报错需查看该用例的 Traceback。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48253845601/job/148130797763

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253845601/job/148130797768) |
| sgl-router-build-aarch64 / Build sgl-router | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253845601/job/148130889542) |


## [Run #48253508274](https://github.com/sgl-project/sglang/actions/runs/48253508274)
- **分支**: `perf/qwen4-qsa`
- **总耗时**: 16.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48253508274

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148129662081) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.6min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示产物上传和清理成功，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020100) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148129662081

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 提供的日志为作业收尾阶段（artifact 上传、post cleanup），未见 Traceback/RuntimeError 或退出码 5 的具体错误。需查看中间省略的测试执行段以确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020100

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148129678186) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020075) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020144) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020207) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020209) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253508274/job/148130020431) |


## [Run #48253210232](https://github.com/sgl-project/sglang/actions/runs/48253210232)
- **分支**: `kvshard/nosync-b3-tree-phases`
- **总耗时**: 23.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48253210232

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148128671190) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148128671190

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148128683150) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148129049948) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148129050075) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148129050113) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148129050132) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148129050142) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48253210232/job/148129056764) |


## [Run #48252703763](https://github.com/sgl-project/sglang/actions/runs/48252703763)
- **分支**: `muse-gfx1250-serve`
- **总耗时**: 21.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48252703763

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148126978451) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148126978451

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148126978262) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148127287939) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148127287951) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148127287965) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148127287995) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148127288026) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252703763/job/148127288365) |


## [Run #48252376561](https://github.com/sgl-project/sglang/actions/runs/48252376561)
- **分支**: `test/npu-rl-phase2`
- **总耗时**: 19.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48252376561

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48252376561/job/148127163421) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48252376561/job/148127163421

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252376561/job/148127163264) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252376561/job/148127506656) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252376561/job/148127506674) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252376561/job/148127506692) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48252376561/job/148127506716) |


## [Run #48249440562](https://github.com/sgl-project/sglang/actions/runs/48249440562)
- **分支**: `step5-preview-basic`
- **总耗时**: 26.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48249440562

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118044331) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118044331

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118044303) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118405282) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118405341) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118405373) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118405386) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118405420) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249440562/job/148118405421) |


## [Run #48249059284](https://github.com/sgl-project/sglang/actions/runs/48249059284)
- **分支**: `step5-preview-basic`
- **总耗时**: 6.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48249059284

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.3min | 其他 | 作业被外部取消，非测试失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48249059284/job/148114863908) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48249059284/job/148115229438) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48249059284/job/148115229477) |

- **extra-a-test-npu**: 日志显示测试均通过（OK），随后出现 'The operation was canceled.'，作业被取消而非用例失败，无 Traceback 或退出码 5 等错误信息。
  链接: https://github.com/sgl-project/sglang/actions/runs/48249059284/job/148114863908



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48249059284/job/148114863814) |


## [Run #48248633802](https://github.com/sgl-project/sglang/actions/runs/48248633802)
- **分支**: `fix-swa-replay-retention`
- **总耗时**: 25.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48248633802

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148113969152) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 6 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148113969152

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148113970476) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148114390507) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148114390580) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148114390590) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148114390604) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148114390650) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48248633802/job/148114390734) |


## [Run #48247003549](https://github.com/sgl-project/sglang/actions/runs/48247003549)
- **分支**: `oss-sync-2f8270b408`
- **总耗时**: 7.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48247003549

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48247003549/job/148108050894) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48247003549/job/148108411894) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48247003549/job/148108411916) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48247003549/job/148108050894



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48247003549/job/148108050843) |


## [Run #48246940548](https://github.com/sgl-project/sglang/actions/runs/48246940548)
- **分支**: `lsyin/session-mm-token-modalities`
- **总耗时**: 7.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48246940548

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | NPU 单元测试 test_npu_c128_sidecar_component.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148107844718) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148108180419) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148108180435) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148108180437) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148108180469) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148108180506) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148108180534) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。需查看该用例的 Traceback 定位具体异常。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148107844718







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48246940548/job/148107844677) |


## [Run #48245641164](https://github.com/sgl-project/sglang/actions/runs/48245641164)
- **分支**: `feat/ling-3.2-vl`
- **总耗时**: 17.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48245641164

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，进程退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103509491) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103889950) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103890053) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103890058) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103890070) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103890087) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103890093) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出，以确认是 setUpClass 阶段 server 启动失败，还是断言失败。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103509491







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48245641164/job/148103513293) |


## [Run #48244814126](https://github.com/sgl-project/sglang/actions/runs/48244814126)
- **分支**: `engram-int8`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48244814126

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48244814126/job/148418666315) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 setUpClass 阶段 server 启动失败）。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48244814126/job/148418666315

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48244814126/job/148418671469) |


## [Run #48243347526](https://github.com/sgl-project/sglang/actions/runs/48243347526)
- **分支**: `dspark-greedy-verify-tail-glue`
- **总耗时**: 7.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48243347526

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.6min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148139) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.6min | 环境问题 | 日志中未见明确错误，但作业失败，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148179) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.6min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148180) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.6min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148187) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.8min | 环境问题 | 日志被截断，未见真实错误，但作业在测试阶段失败并上传了测试日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148233) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148259) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见 artifact 上传与清理，无 Traceback。按背景知识，退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 sglang server 启动失败（host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148139

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志省略了中间关键部分，仅显示 artifact 上传和清理成功，无 Traceback。结合退出码 5 提示，最可能是 setUpClass 时 server 启动失败（如 host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148179

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 提示 unittest errors，最可能是 setUpClass 阶段 server 启动失败（如 host OOM 或进程被 SIGKILL），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148180

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何 Traceback 或测试输出，说明用例脚本未正常产出日志，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致退出码 5。
  链接: https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148187

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见 artifact 上传与清理，无 Traceback。按背景，退出码5多为 setUpClass 时 sglang server 启动失败（host OOM/SIGKILL），需查看上传的 selected-test-logs 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148233

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148096148259

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148095819626) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48243347526/job/148095819705) |


## [Run #48231152695](https://github.com/sgl-project/sglang/actions/runs/48231152695)
- **分支**: `qwen38-ts-qsa-indexer`
- **总耗时**: 32.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48231152695

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 环境问题 | 日志在 checkout 后即结束，未进入测试阶段，疑似 runner 或容器环境异常导致作业中断 | [job link](https://github.com/sgl-project/sglang/actions/runs/48231152695/job/148055451290) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 环境问题 | 作业在 checkout 后执行 k8s 脚本时异常退出，未进入测试阶段 | [job link](https://github.com/sgl-project/sglang/actions/runs/48231152695/job/148055451306) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志仅显示 checkout 完成及 k8s index.js 执行后立即清理孤儿进程，无测试输出与退出码 5 的 unittest 错误，说明作业在启动测试容器前被中断，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/48231152695/job/148055451290

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 checkout 成功后运行 /home/runner/k8s/index.js，仅出现 Node.js 弃用警告，随后清理孤儿进程并结束，无测试输出与退出码 5 的 unittest 错误，疑似 runner/k8s 环境或脚本执行异常导致作业失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/48231152695/job/148055451306

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48231152695/job/148055192462) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48231152695/job/148055192465) |


## [Run #48231142445](https://github.com/sgl-project/sglang/actions/runs/48231142445)
- **分支**: `qwen38-ts-hc-mix`
- **总耗时**: 32.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48231142445

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 环境问题 | 日志在 checkout 后即中断，未进入测试阶段，疑似 runner 或容器环境异常导致作业提前终止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48231142445/job/148055493947) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 环境问题 | 作业在 checkout 后执行 k8s 脚本时异常退出，日志未见测试用例执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48231142445/job/148055494263) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志仅显示 checkout 完成及 k8s 脚本启动，随后出现 Node 弃用警告并清理孤儿进程，无测试执行或 Traceback，未出现退出码 5 相关错误，判断为环境/runner 侧中断。
  链接: https://github.com/sgl-project/sglang/actions/runs/48231142445/job/148055493947

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志仅显示 checkout 成功及运行 /home/runner/k8s/index.js 后立即清理进程，无 Traceback 或测试输出，疑似 runner/k8s 环境或脚本执行异常导致作业中断，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/48231142445/job/148055494263

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48231142445/job/148055183044) |
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48231142445/job/148055183106) |


## [Run #48231137740](https://github.com/sgl-project/sglang/actions/runs/48231137740)
- **分支**: `qwen38-ts-qsa-sparse-attention`
- **总耗时**: 32.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48231137740

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 环境问题 | 作业在 checkout 后执行 k8s 脚本时异常退出，未进入测试阶段 | [job link](https://github.com/sgl-project/sglang/actions/runs/48231137740/job/148055450637) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 环境问题 | 作业在 checkout 后执行 k8s 启动脚本时异常退出，未进入测试阶段 | [job link](https://github.com/sgl-project/sglang/actions/runs/48231137740/job/148055450962) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 checkout 成功后运行 /home/runner/k8s/index.js 即结束，仅有 Node.js 弃用警告，无测试输出或 Traceback，疑似 runner/容器环境或 k8s 启动脚本问题导致作业提前终止。
  链接: https://github.com/sgl-project/sglang/actions/runs/48231137740/job/148055450637

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 checkout 成功后运行 /home/runner/k8s/index.js 即触发清理 orphan 进程并结束，无测试输出与 Traceback，疑似 runner/Pod 环境或启动脚本异常，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/48231137740/job/148055450962

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48231137740/job/148055152690) |
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48231137740/job/148055152727) |


## [Run #48228044643](https://github.com/sgl-project/sglang/actions/runs/48228044643)
- **分支**: `em-dreyer/torch215-cu134`
- **总耗时**: 67.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48228044643

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.5min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153437) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，未见具体Traceback；退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看上传的测试日志artifact确认真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153437

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148044829033) |
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148044829044) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153344) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153359) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153369) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153411) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48228044643/job/148045153428) |


## [Run #48225627297](https://github.com/sgl-project/sglang/actions/runs/48225627297)
- **分支**: `em-dreyer/torch215-cu134`
- **总耗时**: 18.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48225627297

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148037136540) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 17.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148037136589) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 17.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148037136628) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 17.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148037136638) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 17.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148037136664) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148037136699) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148036758829) |
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48225627297/job/148036758865) |


## [Run #48222378748](https://github.com/sgl-project/sglang/actions/runs/48222378748)
- **分支**: `npu-unit-tests`
- **总耗时**: 7.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48222378748

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 7.0min | 其他 | 作业被外部取消，非测试失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148026932423) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.0min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传成功和清理过程，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646506) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 4.8min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646517) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.0min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646543) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.9min | 环境问题 | 日志中未见明确错误，但用例退出码5提示setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646602) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.8min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646637) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.8min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646648) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.8min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见原因是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646672) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 4.8min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示产物上传和清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646759) |

- **extra-a-test-npu**: 日志显示测试用例均通过（OK），在开始第38个用例时出现 'The operation was canceled'，作业被取消而非用例报错，属于流水线被中断/取消。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148026932423

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，无 Traceback/RuntimeError。退出码 5 提示 unittest errors，可能为 setUpClass 中 server 启动失败（如 OOM/SIGKILL），但需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646506

- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 日志仅显示artifact上传与清理，无Traceback。按背景知识，退出码5对应unittest errors，常见于setUpClass中server启动失败（OOM/SIGKILL），需查看被省略的中间日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646517

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5多为setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），属环境问题，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646543

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志被截断，仅见artifact上传与清理，无Traceback。按背景知识，退出码5多为setUpClass时server启动失败（如host OOM或进程被SIGKILL），属环境问题，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646602

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646637

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646648

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中间省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646672

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传（1529字节）和 post job 清理，均正常；中间省略部分才含真实错误。需查看完整日志中退出码5对应的 Traceback/RuntimeError，判断是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148027646759

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48222378748/job/148026954891) |


## [Run #48218625756](https://github.com/sgl-project/sglang/actions/runs/48218625756)
- **分支**: `step5-preview-basic`
- **总耗时**: 21.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48218625756

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.4min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323864) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_moe_runner_backend.py, npu_moe_runner_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323864

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148012981886) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148012981980) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323853) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323882) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323890) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323913) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48218625756/job/148013323998) |


## [Run #48215165669](https://github.com/sgl-project/sglang/actions/runs/48215165669)
- **分支**: `npu-unit-tests`
- **总耗时**: 20.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48215165669

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 10.7min | 超时 | NPU 单元测试作业运行超过 10 分钟被强制超时终止 | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148003447907) |

- **extra-a-test-npu**: 日志显示 'Run NPU unit tests' 在 10 分钟后超时，当时正执行第 53/82 个用例 test_npu_memcache_store.py，前序用例均通过，无报错，属整体耗时超限而非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148003447907

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148003447876) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148004209426) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148004209470) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148004209473) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148004209506) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148004209538) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48215165669/job/148004209542) |


## [Run #48190846753](https://github.com/sgl-project/sglang/actions/runs/48190846753)
- **分支**: `mm-io-thread-base-gpu`
- **总耗时**: 9.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48190846753

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.2min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918580167) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918580167

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918175108) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918175298) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48190846753/job/147918580107) |


## [Run #48161532468](https://github.com/sgl-project/sglang/actions/runs/48161532468)
- **分支**: `fix/ling3-preserve-streamed-text`
- **总耗时**: 5.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48161532468

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 其他 | 作业被外部取消，并非测试失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48161532468/job/147815348311) |

- **extra-a-test-npu**: 日志显示测试用例均通过（OK），在开始第24/27个用例时出现 'The operation was canceled'，随后进入清理流程，属于作业被取消（可能超时或手动取消），非代码或精度问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/48161532468/job/147815348311

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48161532468/job/147815348431) |


## [Run #48143072024](https://github.com/sgl-project/sglang/actions/runs/48143072024)
- **分支**: `mm-io-thread-base-gpu`
- **总耗时**: 10.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48143072024

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.4min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48143072024/job/147750572612) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48143072024/job/147750572612

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48143072024/job/147750010429) |
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48143072024/job/147750010430) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48143072024/job/147750572668) |


---
*Auto-generated by ci_monitor.py*