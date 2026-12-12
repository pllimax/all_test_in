# NPU CI 执行监控（2026-12-12）
**生成时间**: 2026-12-13 07:17
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-12 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 128

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 585 个 | 失败 94 个 | 成功 Job 平均耗时 7.1min
- **Run 执行情况**: 成功 68 个 | 失败 60 个 | 成功 Run 平均耗时 13.9min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 60.4min | #48951135950 | [job link](https://github.com/sgl-project/sglang/actions/runs/48951135950/job/150560160211) |
| multimodal-gen-test-4-npu-a3 (0) | 41.8min | #48943828179 | [job link](https://github.com/sgl-project/sglang/actions/runs/48943828179/job/150543333958) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.8min | #48924331309 | [job link](https://github.com/sgl-project/sglang/actions/runs/48924331309/job/150478361489) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.6min | #48943828179 | [job link](https://github.com/sgl-project/sglang/actions/runs/48943828179/job/150542594106) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 31.4min | #48943828179 | [job link](https://github.com/sgl-project/sglang/actions/runs/48943828179/job/150543334319) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.8min | #48961393104 | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815584) |
| multimodal-gen-test-4-npu-a3 (0) | 27.2min | #48924331309 | [job link](https://github.com/sgl-project/sglang/actions/runs/48924331309/job/150479422795) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 23.4min | #48943828179 | [job link](https://github.com/sgl-project/sglang/actions/runs/48943828179/job/150543334272) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.3min | #48924331309 | [job link](https://github.com/sgl-project/sglang/actions/runs/48924331309/job/150478361482) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.1min | #48961393104 | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815571) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.6min | #48957152118 | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122475) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | #48957152118 | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122497) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | #48957152118 | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122500) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.7min | #48956502695 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014361) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | #48956502695 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014426) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.7min | #48947539639 | [job link](https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549553168) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | #48956502695 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014381) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.6min | #48956502695 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014386) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.0min | #48935438538 | [job link](https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529335394) |
| extra-a-test-npu | 5.0min | #48831939470 | [job link](https://github.com/sgl-project/sglang/actions/runs/48831939470/job/150148729764) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-a-test-npu | 128 | 72 | 56 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591589576)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150506868533)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606295904)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431087541)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501171632) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 92 | 81 | 2 | 7 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549553168)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529335394) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 92 | 84 | 0 | 6 | 2 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 93 | 85 | 0 | 6 | 2 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 93 | 87 | 0 | 5 | 1 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6 | 4 | 0 | 2 | 0 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6 | 4 | 0 | 2 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 5 | 4 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_dsv41_low_ratio_backend.py` | 59 | 24 | 35 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606295904)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431087541)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501171632) |
| `dspark_npu_worker_lifecycle.py` | 24 | 6 | 18 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868) |
| `static-True-False-False-2` | 18 | 0 | 18 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868) |
| `compact-False-False-False-2` | 18 | 0 | 18 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868) |
| `compact-True-False-False-1` | 18 | 0 | 18 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868) |
| `compact-True-False-True-2` | 18 | 0 | 18 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868) |
| `compact-True-True-True-2` | 18 | 0 | 18 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868) |
| `npu_pd_top_logprobs.py` | 2 | 0 | 2 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549553168)<br>[extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529335394) |
| `npu_deepseek_v2_attention_mla.py` | 23 | 22 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591589576) |
| `dspark_npu_compact.py` | 6 | 5 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150506868533) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #48961393104<br>[#44321 [Perf] [NPU] DSA: Enable token sharding with DCP KV gathering](https://github.com/sgl-project/sglang/pull/44321) | `npu-dcp-token-shard-kv-gather` | 32.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48961393104) |
| #48855297085<br>[#56903 [Refactor] logits: Introduce unified LogitsLayout contract](https://github.com/sgl-project/sglang/pull/56903) | `refactor/logits-layout-contract` | 18.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48855297085) |
| #48855200121<br>[#51604 [Perf] dspark: Split the eager verify accept over a TP2 group, keep verify logits as vocab shards](https://github.com/sgl-project/sglang/pull/51604) | `chunan/dspark-tp2-split-accept` | 17.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48855200121) |
| #48821254149<br>[#46927 [Feat] clover: Add native serving and self-speculative decoding](https://github.com/sgl-project/sglang/pull/46927) | `feature/clover-support` | 16.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48821254149) |
| #48896334609<br>[#57313 [Perf] multimodal: Encode a long Qwen3-VL video by frame group when the cache cannot hold it](https://github.com/sgl-project/sglang/pull/57313) | `qwen3-vl-video-frame-group-encode` | 16.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48896334609) |
| #48787954008<br>[#55236 [Perf] [NVIDIA] minimax-m3: SM90 FP8-KV sparse prefill attention, dense paths](https://github.com/sgl-project/sglang/pull/55236) | `minimax-m31-sm90-fp8-v2-prefill-kernel` | 15.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48787954008) |
| #48824780149<br>[#56728 [Fix] [SM100] flashinfer-autotune: Skip solo warmup forward on elastic-EP joiners](https://github.com/sgl-project/sglang/pull/56728) | `fix/sm100-elastic-ep-joiner-flashinfer-autotune` | 15.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48824780149) |
| #48800547564<br>[#49814 [Fix] deterministic: Put DSA k-pool prefill chunk ends on the chunked-prefill grid](https://github.com/sgl-project/sglang/pull/49814) | `deterministic-dsa-prefill-chunk-grid` | 15.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48800547564) |
| #48829922725 | `dflash-narrow-draft` | 15.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48829922725) |
| #48827704554<br>[#57317 [Fix] multimodal: Warm every DP replica and every data-parallel encoder rank at startup](https://github.com/sgl-project/sglang/pull/57317) | `vlm-warmup-every-dp-encoder-rank` | 15.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48827704554) |
| #48821789105 | `feat/amazon-ergo-wave4-megamoe` | 15.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48821789105) |
| #48903712246<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 15.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48903712246) |
| #48878527955<br>[#56728 [Fix] [SM100] flashinfer-autotune: Skip solo warmup forward on elastic-EP joiners](https://github.com/sgl-project/sglang/pull/56728) | `fix/sm100-elastic-ep-joiner-flashinfer-autotune` | 15.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48878527955) |
| #48822246364<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 15.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48822246364) |
| #48904427034<br>[#54381 [Refactor] dspark: Remove optimizations owned by the NVIDIA megakernel](https://github.com/sgl-project/sglang/pull/54381) | `dsv41-move/dspark-delete-moved` | 15.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48904427034) |
| #48901289110<br>[#54381 [Refactor] dspark: Remove optimizations owned by the NVIDIA megakernel](https://github.com/sgl-project/sglang/pull/54381) | `dsv41-move/dspark-delete-moved` | 15.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48901289110) |
| #48757235579<br>[#53316 [Feat] sail: support MegaMoE fused MoE and MegaGate routing [6/N]](https://github.com/sgl-project/sglang/pull/53316) | `ywj/upstream_pla` | 15.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48757235579) |
| #48849523023<br>[#55074 [Feat] model: Add DeepGEMM MegaMoE adapter for Amazon Ergo](https://github.com/sgl-project/sglang/pull/55074) | `feat/amazon-ergo-wave4-megamoe` | 15.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48849523023) |
| #48863342877<br>[#51303 [Perf] [AMD] kernels: Update gfx950 TLX ops to upstream and add opt-in Muse Spark paths](https://github.com/sgl-project/sglang/pull/51303) | `tlx-ops-gfx950-triton` | 15.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48863342877) |
| #48906451084<br>[#44565 [Perf] [AMD] Qwen3-Next: reach the Gluon TP4 AR+norm+quant kernel from the boundary](https://github.com/sgl-project/sglang/pull/44565) | `feat/qwen3-next-ffn-fused-quant-wiring` | 15.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48906451084) |
| #48847393631<br>[#57317 [Fix] multimodal: Warm every DP replica and every data-parallel encoder rank at startup](https://github.com/sgl-project/sglang/pull/57317) | `vlm-warmup-every-dp-encoder-rank` | 15.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48847393631) |
| #48894922910<br>[#55303 [Feat] mem_cache: Support post-capture KV sizing for MLA and DSA KV pools (2/6)](https://github.com/sgl-project/sglang/pull/55303) | `yuwei/kv-auto-1-post-capture-headroom` | 15.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48894922910) |
| #48915421878<br>[#56017 [Fix] pixtral: fix multi-image attention/processor and fuse vision encoder ops](https://github.com/sgl-project/sglang/pull/56017) | `ml4-pr1-pixtral-vision` | 14.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48915421878) |
| #48912165794<br>[#56874 [Feat] mistral-large-4: Model fast paths, tiled SSMax, KV-sharing PP stages and mixed NVFP4/FP8 experts](https://github.com/sgl-project/sglang/pull/56874) | `ml4-l2-model-quant` | 14.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48912165794) |
| #48891374003<br>[#57313 [Perf] multimodal: Encode a long Qwen3-VL video by frame group when the cache cannot hold it](https://github.com/sgl-project/sglang/pull/57313) | `qwen3-vl-video-frame-group-encode` | 14.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48891374003) |
| #48800519144<br>[#50078 [Feat] [AMD] deterministic: Allow the dsa attention backend for GLM-5.3 on gfx950](https://github.com/sgl-project/sglang/pull/50078) | `rocm-deterministic-allow-dsa` | 14.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48800519144) |
| #48897336856<br>[#56903 [Refactor] logits: Introduce unified LogitsLayout contract](https://github.com/sgl-project/sglang/pull/56903) | `refactor/logits-layout-contract` | 14.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48897336856) |
| #48881638926<br>[#57371 [Perf] vision: Pick the fastest attention kernel per shape by timing it](https://github.com/sgl-project/sglang/pull/57371) | `mick/vit-attention-auto` | 14.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48881638926) |
| #48865520817<br>[#57032 [Perf] startup: Add --flashinfer-autotune-mode (tune/replay/off) with ReplayCoverage](https://github.com/sgl-project/sglang/pull/57032) | `cold-start-jit-opt` | 13.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48865520817) |
| #48908514097<br>[#57397 [Fix] mooncake: Keep a per-request error from killing the prefill transfer worker](https://github.com/sgl-project/sglang/pull/57397) | `mooncake-transfer-worker-survive-v2` | 13.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48908514097) |
| #48837893347<br>[#54787 [Feat] model/ergo: Add explicit all-reduce EP, BF16 router GEMM, and breakable prefill CUDA graphs](https://github.com/sgl-project/sglang/pull/54787) | `feat/amazon-ergo-wave2b-a2a-none` | 13.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48837893347) |
| #48830393364<br>[#56735 [Fix] moe: Cap max_running_requests at NIXL low-latency dispatch limit](https://github.com/sgl-project/sglang/pull/56735) | `fix/nixl-ll-cap-max-running-requests` | 13.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48830393364) |
| #48884018740<br>[#57313 [Perf] multimodal: Encode a long Qwen3-VL video by frame group when the cache cannot hold it](https://github.com/sgl-project/sglang/pull/57313) | `qwen3-vl-video-frame-group-encode` | 13.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48884018740) |
| #48935202158<br>[#56519 [Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | `perf/dspark-host-cpu-and-bubbles` | 13.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48935202158) |
| #48912432473<br>[#57317 [Fix] multimodal: Warm every DP replica and every data-parallel encoder rank at startup](https://github.com/sgl-project/sglang/pull/57317) | `vlm-warmup-every-dp-encoder-rank` | 13.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48912432473) |
| #48901012524<br>[#57313 [Perf] multimodal: Encode a long Qwen3-VL video by frame group when the cache cannot hold it](https://github.com/sgl-project/sglang/pull/57313) | `qwen3-vl-video-frame-group-encode` | 13.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48901012524) |
| #48872954264<br>[#57371 [Perf] vision: Pick the fastest attention kernel per shape by timing it](https://github.com/sgl-project/sglang/pull/57371) | `mick/vit-attention-auto` | 13.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48872954264) |
| #48838603595<br>[#55653 [Fix] mem_cache: Free hybrid window rows that no stored state reads](https://github.com/sgl-project/sglang/pull/55653) | `fix/hybrid-stateless-window-eviction` | 13.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48838603595) |
| #48861393935 | `xpu/weekly-simple-model-enablement-2026-12-07` | 13.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48861393935) |
| #48827482110<br>[#56395 [Feat] spec: Generate a --speculative-token-map list from a profiling run](https://github.com/sgl-project/sglang/pull/56395) | `qfv/spec-token-freq-pgo` | 13.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48827482110) |
| #48770809781<br>[#50797 [Fix] [AMD] quark: enable MiniMax-M3.1-Flash-Quark-MXFP4 on gfx942](https://github.com/sgl-project/sglang/pull/50797) | `amd/fix-minimax-m3-gfx942-w4a16` | 12.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48770809781) |
| #48957152118<br>[#55888 [Perf] startup: Read the checkpoint into the page cache during startup and slim the Qwen4 weight load](https://github.com/sgl-project/sglang/pull/55888) | `qfv/fast-startup-main` | 9.6min | 3 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48957152118) |
| #48869365716<br>[#56178 [Perf] [AMD] dflash: Kimi-K3.1 MI35x runtime master with draft KV and conv fusions](https://github.com/sgl-project/sglang/pull/56178) | `kevin/amd-rocm-runtime-defaults` | 9.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48869365716) |
| #48947539639<br>[#52586 [Test] [NPU] disaggregation: Cover configurable top-logprobs capacity](https://github.com/sgl-project/sglang/pull/52586) | `npu-pd-top-logprobs-tests` | 7.7min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48947539639) |
| #48956502695<br>[#55888 [Perf] startup: Read the checkpoint into the page cache during startup and slim the Qwen4 weight load](https://github.com/sgl-project/sglang/pull/55888) | `qfv/fast-startup-main` | 7.5min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48956502695) |
| #48898665522<br>[#44321 [Perf] [NPU] DSA: Enable token sharding with DCP KV gathering](https://github.com/sgl-project/sglang/pull/44321) | `npu-dcp-token-shard-kv-gather` | 7.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48898665522) |
| #48850166778<br>[#57245 [Feat] multimodal: copy embeddings the device LRU evicts to a pinned host ring (SGLANG_VLM_HOST_CACHE_SIZE_MB, default off)](https://github.com/sgl-project/sglang/pull/57245) | `oss-sync-4428e1e23d` | 7.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48850166778) |
| #48935438538<br>[#52586 [Test] [NPU] disaggregation: Cover configurable top-logprobs capacity](https://github.com/sgl-project/sglang/pull/52586) | `npu-pd-top-logprobs-tests` | 7.0min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48935438538) |
| #48896247201<br>[#57254 [Perf] vision: Batch equal-length SDPA segments and skip the per-block readback](https://github.com/sgl-project/sglang/pull/57254) | `mick/vit-sdpa-equal-segments` | 6.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48896247201) |
| #48896328729<br>[#55671 [Perf] vision: Batch equal short segments in per-segment SDPA](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48896328729) |
| #48865123473<br>[#55671 [Perf] vision: Batch equal short segments in per-segment SDPA](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48865123473) |
| #48857449717<br>[#55504 [Fix] multimodal: Decode on the serving GPU in legacy io threads](https://github.com/sgl-project/sglang/pull/55504) | `mm-io-thread-base-gpu` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48857449717) |
| #48831939470<br>[#57176 [Fix] diffusion: Stop the head-group pipeline's output waits from holding an SM while later groups attend](https://github.com/sgl-project/sglang/pull/57176) | `mick/h3-pipeline-one-output-wait` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48831939470) |
| #48816012438<br>[#56348 [Perf] [AMD] quark: Build the W4A16 MoE expert routing in one Triton kernel](https://github.com/sgl-project/sglang/pull/56348) | `amd/quark-w4a16-routing-kernel` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48816012438) |
| #48825108962<br>[#57313 [Perf] multimodal: Encode a long Qwen3-VL video by frame group when the cache cannot hold it](https://github.com/sgl-project/sglang/pull/57313) | `qwen3-vl-video-frame-group-encode` | 5.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48825108962) |
| #48898419901<br>[#56150 [Perf] [NVIDIA] dspark: Build the top-p accept target probs with a tie-preserving softmax in one kernel call](https://github.com/sgl-project/sglang/pull/56150) | `up/dspark-topp-accept` | 5.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48898419901) |
| #48699127515<br>[#56758 [Perf] fla: Reuse u in-place for v_new and free intermediates early in GDN/KDA chunk forward](https://github.com/sgl-project/sglang/pull/56758) | `perf/fla-gdn-kda-chunk-inplace-vnew-free-intermediates` | 5.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48699127515) |
| #48805544118<br>[#55344 [Perf] [AMD] minimax: Enable the sparse prefill MFMA configs and SUB_K tiling on gfx942](https://github.com/sgl-project/sglang/pull/55344) | `amd/minimax-sparse-prefill-gfx942` | 5.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48805544118) |
| #48721604906<br>[#56176 [Perf] [NVIDIA] deepseek_ocr: Fuse the SAM global-block relative-position attention](https://github.com/sgl-project/sglang/pull/56176) | `sam-fused-rel-pos-attn` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48721604906) |
| #48896882645<br>[#57391 [Refactor] benchmark: Rename the three entries and remove `offline_throughput`](https://github.com/sgl-project/sglang/pull/57391) | `lsyin/bench-entries` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48896882645) |

---


## [Run #48961393104](https://github.com/sgl-project/sglang/actions/runs/48961393104)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 32.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48961393104

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 代码错误 | NPU 单元测试 test_npu_deepseek_v2_attention_mla.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591589576) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/modules/test_npu_deepseek_v2_attention_mla.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略段未给出该用例的 Traceback，需查看该用例详细输出以定位具体断言或异常。
  - 失败用例: npu_deepseek_v2_attention_mla.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591589576

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591589518) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815552) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815558) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815571) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815581) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815584) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815586) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48961393104/job/150591815618) |


## [Run #48957152118](https://github.com/sgl-project/sglang/actions/runs/48957152118)
- **分支**: `qfv/fast-startup-main`
- **总耗时**: 9.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48957152118

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.6min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122475) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122497) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122500) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅含runner初始化、action下载、artifact上传和清理，无Traceback/RuntimeError。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122475

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL）。需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122497

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122500

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150577919986) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150577919987) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48957152118/job/150578122513) |


## [Run #48956502695](https://github.com/sgl-project/sglang/actions/runs/48956502695)
- **分支**: `qfv/fast-startup-main`
- **总耗时**: 7.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48956502695

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.7min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014361) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014381) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.6min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014386) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014426) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014361

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014381

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常结束；中间省略部分才含测试执行与错误，需查看完整日志中的 Traceback/RuntimeError 及退出码。
  链接: https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014386

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅含 runner 初始化、action 下载、artifact 上传与清理，无 Traceback。按背景知识，退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看省略段中的真实异常确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150576014426

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150575769338) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48956502695/job/150575771333) |


## [Run #48947539639](https://github.com/sgl-project/sglang/actions/runs/48947539639)
- **分支**: `npu-pd-top-logprobs-tests`
- **总耗时**: 7.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48947539639

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.7min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549553168) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志为作业初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；省略部分才可能含退出码 5 的 unittest errors 与 Traceback，需查看完整日志确认 setUpClass 中 server 启动失败原因。
  - 失败用例: npu_pd_top_logprobs.py, npu_pd_top_logprobs.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549553168

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549345458) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549353160) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48947539639/job/150549553216) |


## [Run #48935438538](https://github.com/sgl-project/sglang/actions/runs/48935438538)
- **分支**: `npu-pd-top-logprobs-tests`
- **总耗时**: 7.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48935438538

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.0min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5失败，疑似 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529335394) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 artifact 上传与清理，无 Traceback。按背景知识，退出码5多为 unittest errors，常见于 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看被省略的测试日志确认。
  - 失败用例: npu_pd_top_logprobs.py, npu_pd_top_logprobs.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529335394

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529132624) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529132629) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935438538/job/150529335280) |


## [Run #48935202158](https://github.com/sgl-project/sglang/actions/runs/48935202158)
- **分支**: `perf/dspark-host-cpu-and-bubbles`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48935202158

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | test_dspark_npu_compact.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150506868533) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束，具体报错需查看该用例的 Traceback。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150506868533

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150506868458) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150507077023) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150507077026) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150507077027) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48935202158/job/150507077030) |


## [Run #48915421878](https://github.com/sgl-project/sglang/actions/runs/48915421878)
- **分支**: `ml4-pr1-pixtral-vision`
- **总耗时**: 14.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48915421878

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.3min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606295904) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606295904

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606299491) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606515984) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606515998) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606516008) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48915421878/job/150606516015) |


## [Run #48912432473](https://github.com/sgl-project/sglang/actions/runs/48912432473)
- **分支**: `vlm-warmup-every-dp-encoder-rank`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48912432473

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.3min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431087541) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言失败。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431087541

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431087646) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431407886) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431407892) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431407923) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912432473/job/150431407958) |


## [Run #48912165794](https://github.com/sgl-project/sglang/actions/runs/48912165794)
- **分支**: `ml4-l2-model-quant`
- **总耗时**: 14.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48912165794

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501171632) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501171632

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501171599) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501365325) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501365346) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501365351) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48912165794/job/150501365456) |


## [Run #48908514097](https://github.com/sgl-project/sglang/actions/runs/48908514097)
- **分支**: `mooncake-transfer-worker-survive-v2`
- **总耗时**: 13.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48908514097

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48908514097/job/150417727213) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看该文件的具体报错（可能是 setUpClass 中 server 启动失败或断言失败）以定位根因。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48908514097/job/150417727213

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48908514097/job/150417748194) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48908514097/job/150418035300) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48908514097/job/150418035397) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48908514097/job/150418035430) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48908514097/job/150418035480) |


## [Run #48906451084](https://github.com/sgl-project/sglang/actions/runs/48906451084)
- **分支**: `feat/qwen3-next-ffn-fused-quant-wiring`
- **总耗时**: 15.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48906451084

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48906451084/job/150410775909) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过；该用例失败使脚本以非零退出码结束，作业报 Process completed with exit code 255。日志未给出具体 Traceback，需查看该用例详细输出以定位是 setUpClass 中 server 启动失败还是断言失败。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48906451084/job/150410775909

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48906451084/job/150410775822) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48906451084/job/150411044901) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48906451084/job/150411044907) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48906451084/job/150411044932) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48906451084/job/150411044969) |


## [Run #48904427034](https://github.com/sgl-project/sglang/actions/runs/48904427034)
- **分支**: `dsv41-move/dspark-delete-moved`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48904427034

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48904427034/job/150403729299) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48904427034/job/150403729299

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904427034/job/150403729171) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904427034/job/150404040690) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904427034/job/150404040710) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904427034/job/150404040751) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48904427034/job/150404040778) |


## [Run #48903712246](https://github.com/sgl-project/sglang/actions/runs/48903712246)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48903712246

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48903712246/job/150401255756) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 6 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体断言或异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48903712246/job/150401255756

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48903712246/job/150401255633) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48903712246/job/150401682333) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48903712246/job/150401682345) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48903712246/job/150401682357) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48903712246/job/150401683130) |


## [Run #48901289110](https://github.com/sgl-project/sglang/actions/runs/48901289110)
- **分支**: `dsv41-move/dspark-delete-moved`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48901289110

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48901289110/job/150392909293) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言失败。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48901289110/job/150392909293

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901289110/job/150392916982) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901289110/job/150393228369) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901289110/job/150393228411) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901289110/job/150393228436) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901289110/job/150393228626) |


## [Run #48901012524](https://github.com/sgl-project/sglang/actions/runs/48901012524)
- **分支**: `qwen3-vl-video-frame-group-encode`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48901012524

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48901012524/job/150391932673) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略段未给出具体 Traceback，需查看该用例的报错详情。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48901012524/job/150391932673

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901012524/job/150391945247) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901012524/job/150392302657) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901012524/job/150392302674) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901012524/job/150392302709) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48901012524/job/150392302829) |


## [Run #48898665522](https://github.com/sgl-project/sglang/actions/runs/48898665522)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 7.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48898665522

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150383990016) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150384369126) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150384369129) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150384369181) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150384369187) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150384369220) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150386538558) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150386538598) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例输出确认是断言失败还是 setUpClass 中 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150383990016








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150384006241) |
| sgl-router-build-aarch64 / Build sgl-router | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48898665522/job/150384082735) |


## [Run #48898419901](https://github.com/sgl-project/sglang/actions/runs/48898419901)
- **分支**: `up/dspark-topp-accept`
- **总耗时**: 5.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48898419901

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48898419901/job/150383129131) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48898419901/job/150383129131

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48898419901/job/150383129204) |
| sgl-router-build-aarch64 / Build sgl-router | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48898419901/job/150383209508) |


## [Run #48897336856](https://github.com/sgl-project/sglang/actions/runs/48897336856)
- **分支**: `refactor/logits-layout-contract`
- **总耗时**: 14.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48897336856

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48897336856/job/150379347801) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过；该用例失败使进程以退出码 255 结束。日志省略段未给出具体 Traceback，需查看该用例的详细报错以定位是 setUpClass 中 server 启动失败还是断言失败。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48897336856/job/150379347801

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48897336856/job/150379347837) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48897336856/job/150379704526) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48897336856/job/150379704527) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48897336856/job/150379704559) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48897336856/job/150379704653) |


## [Run #48896882645](https://github.com/sgl-project/sglang/actions/runs/48896882645)
- **分支**: `lsyin/bench-entries`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48896882645

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.1min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150377841011) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150378689216) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150378689225) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150378689245) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150378689262) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150378689280) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150378689297) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150377841011







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896882645/job/150377841060) |


## [Run #48896334609](https://github.com/sgl-project/sglang/actions/runs/48896334609)
- **分支**: `qwen3-vl-video-frame-group-encode`
- **总耗时**: 16.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48896334609

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48896334609/job/150375925183) |

- **extra-a-test-npu**: 日志显示该用例 passed:false（耗时5秒），其余 NPU 用例均通过；进程以 exit code 255 结束。失败原因需查看该用例的 Traceback/RuntimeError，可能为 setUpClass 阶段 server 启动失败或断言错误。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48896334609/job/150375925183

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896334609/job/150375925160) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896334609/job/150376283833) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896334609/job/150376283868) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896334609/job/150376283919) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896334609/job/150376284090) |


## [Run #48896328729](https://github.com/sgl-project/sglang/actions/runs/48896328729)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48896328729

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48896328729/job/150375886287) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 6 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出定位是断言失败还是 setUpClass 中 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48896328729/job/150375886287

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896328729/job/150375886282) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896328729/job/150376246309) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896328729/job/150376246362) |


## [Run #48896247201](https://github.com/sgl-project/sglang/actions/runs/48896247201)
- **分支**: `mick/vit-sdpa-equal-segments`
- **总耗时**: 6.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48896247201

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48896247201/job/150375630586) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48896247201/job/150375630586

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896247201/job/150375630598) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896247201/job/150376039672) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48896247201/job/150376039861) |


## [Run #48894922910](https://github.com/sgl-project/sglang/actions/runs/48894922910)
- **分支**: `yuwei/kv-auto-1-post-capture-headroom`
- **总耗时**: 15.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48894922910

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.2min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48894922910/job/150371083752) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略段未给出具体 Traceback，需查看该用例的报错详情（可能为 setUpClass 阶段 server 启动失败或断言失败）。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48894922910/job/150371083752

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48894922910/job/150371083909) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48894922910/job/150371436461) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48894922910/job/150371436463) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48894922910/job/150371436526) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48894922910/job/150371436612) |


## [Run #48891374003](https://github.com/sgl-project/sglang/actions/runs/48891374003)
- **分支**: `qwen3-vl-video-frame-group-encode`
- **总耗时**: 14.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48891374003

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48891374003/job/150358710123) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略段未给出具体 Traceback，需查看该用例的详细报错以定位是断言失败还是 setUpClass 阶段 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48891374003/job/150358710123

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48891374003/job/150358726737) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48891374003/job/150359106361) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48891374003/job/150359106385) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48891374003/job/150359106396) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48891374003/job/150359106419) |


## [Run #48884018740](https://github.com/sgl-project/sglang/actions/runs/48884018740)
- **分支**: `qwen3-vl-video-frame-group-encode`
- **总耗时**: 13.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48884018740

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.3min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48884018740/job/150333047889) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略段未给出具体 Traceback，需查看该用例的详细报错以定位是断言失败还是 setUpClass 阶段 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48884018740/job/150333047889

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48884018740/job/150333048036) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48884018740/job/150333562222) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48884018740/job/150333562264) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48884018740/job/150333562271) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48884018740/job/150333562460) |


## [Run #48881638926](https://github.com/sgl-project/sglang/actions/runs/48881638926)
- **分支**: `mick/vit-attention-auto`
- **总耗时**: 14.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48881638926

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48881638926/job/150324718926) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过；该用例失败使进程以退出码 255 结束。日志省略段未给出具体 Traceback，需查看该用例的详细报错以定位是断言失败还是 setUpClass 阶段 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48881638926/job/150324718926

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48881638926/job/150324719028) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48881638926/job/150325140182) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48881638926/job/150325140230) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48881638926/job/150325140376) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48881638926/job/150325140485) |


## [Run #48878527955](https://github.com/sgl-project/sglang/actions/runs/48878527955)
- **分支**: `fix/sm100-elastic-ep-joiner-flashinfer-autotune`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48878527955

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48878527955/job/150326080016) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48878527955/job/150326080016

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48878527955/job/150326080035) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48878527955/job/150326534233) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48878527955/job/150326534266) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48878527955/job/150326534270) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48878527955/job/150326534331) |


## [Run #48872954264](https://github.com/sgl-project/sglang/actions/runs/48872954264)
- **分支**: `mick/vit-attention-auto`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48872954264

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48872954264/job/150294332125) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件输出定位是断言失败还是 setUpClass 中 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48872954264/job/150294332125

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48872954264/job/150294333372) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48872954264/job/150294793056) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48872954264/job/150294793189) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48872954264/job/150294793246) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48872954264/job/150294793630) |


## [Run #48869365716](https://github.com/sgl-project/sglang/actions/runs/48869365716)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 9.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48869365716

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.3min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48869365716/job/150290785056) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48869365716/job/150290786619) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因（可能是断言失败或 setUpClass 异常）。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48869365716/job/150290785056


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48869365716/job/150290786481) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48869365716/job/150290786567) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48869365716/job/150290786621) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48869365716/job/150290788605) |


## [Run #48865520817](https://github.com/sgl-project/sglang/actions/runs/48865520817)
- **分支**: `cold-start-jit-opt`
- **总耗时**: 13.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48865520817

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.2min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48865520817/job/150289254064) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略段未给出具体 Traceback，需查看该用例的详细报错以定位是断言失败还是 setUpClass 阶段 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48865520817/job/150289254064

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865520817/job/150289254144) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865520817/job/150289707192) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865520817/job/150289707201) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865520817/job/150289707244) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865520817/job/150289707245) |


## [Run #48865123473](https://github.com/sgl-project/sglang/actions/runs/48865123473)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48865123473

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48865123473/job/150266513546) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是断言失败还是 setUpClass 阶段 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48865123473/job/150266513546

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865123473/job/150266513513) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865123473/job/150266946918) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48865123473/job/150266946938) |


## [Run #48863342877](https://github.com/sgl-project/sglang/actions/runs/48863342877)
- **分支**: `tlx-ops-gfx950-triton`
- **总耗时**: 15.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48863342877

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48863342877/job/150260429917) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略段未给出具体 Traceback，需查看该用例的详细报错（可能是 setUpClass 阶段 server 启动失败或断言失败）。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48863342877/job/150260429917

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48863342877/job/150260429844) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48863342877/job/150260954275) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48863342877/job/150260954286) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48863342877/job/150260954318) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48863342877/job/150260954378) |


## [Run #48861393935](https://github.com/sgl-project/sglang/actions/runs/48861393935)
- **分支**: `xpu/weekly-simple-model-enablement-2026-12-07`
- **总耗时**: 13.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48861393935

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48861393935/job/150253259101) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48861393935/job/150253259101

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48861393935/job/150253259043) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48861393935/job/150253772517) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48861393935/job/150253772615) |


## [Run #48857449717](https://github.com/sgl-project/sglang/actions/runs/48857449717)
- **分支**: `mm-io-thread-base-gpu`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48857449717

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48857449717/job/150239230431) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48857449717/job/150239743984) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48857449717/job/150239744056) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48857449717/job/150239744078) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48857449717/job/150239744111) |

- **extra-a-test-npu**: TIMINGS 显示 test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的报错详情（可能为 setUpClass 阶段 server 启动失败或断言错误）。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48857449717/job/150239230431





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48857449717/job/150239230270) |


## [Run #48855297085](https://github.com/sgl-project/sglang/actions/runs/48855297085)
- **分支**: `refactor/logits-layout-contract`
- **总耗时**: 18.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48855297085

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | test_npu_dsv41_low_ratio_backend.py 用例失败，进程退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48855297085/job/150231639761) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855297085/job/150232196238) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855297085/job/150232196365) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855297085/job/150232196369) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855297085/job/150232196388) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 单测均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看该文件的具体报错（可能是 setUpClass 中 server 启动失败或断言失败）。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48855297085/job/150231639761





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48855297085/job/150231639804) |


## [Run #48855200121](https://github.com/sgl-project/sglang/actions/runs/48855200121)
- **分支**: `chunan/dspark-tp2-split-accept`
- **总耗时**: 17.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48855200121

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.2min | 代码错误 | test_npu_dsv41_low_ratio_backend.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48855200121/job/150231263796) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855200121/job/150231741102) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855200121/job/150231741151) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855200121/job/150231741197) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48855200121/job/150231741293) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体错误。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48855200121/job/150231263796





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48855200121/job/150231263826) |


## [Run #48850166778](https://github.com/sgl-project/sglang/actions/runs/48850166778)
- **分支**: `oss-sync-4428e1e23d`
- **总耗时**: 7.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48850166778

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.9min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48850166778/job/150213428848) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48850166778/job/150213932274) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48850166778/job/150213932343) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48850166778/job/150213932413) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略段未给出具体 Traceback，需查看该用例的详细报错（可能是 setUpClass 阶段 server 启动失败或断言错误）。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48850166778/job/150213428848




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48850166778/job/150213437739) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48850166778/job/150213932385) |


## [Run #48849523023](https://github.com/sgl-project/sglang/actions/runs/48849523023)
- **分支**: `feat/amazon-ergo-wave4-megamoe`
- **总耗时**: 15.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48849523023

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48849523023/job/150211201201) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看完整日志确认是断言失败还是 setUpClass 阶段 server 启动异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48849523023/job/150211201201

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48849523023/job/150211201036) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48849523023/job/150211724201) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48849523023/job/150211724216) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48849523023/job/150211724244) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48849523023/job/150211724319) |


## [Run #48847393631](https://github.com/sgl-project/sglang/actions/runs/48847393631)
- **分支**: `vlm-warmup-every-dp-encoder-rank`
- **总耗时**: 15.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48847393631

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48847393631/job/150203726749) |

- **extra-a-test-npu**: TIMINGS 显示仅 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 为 passed:false（耗时6秒），其余用例均通过；该用例失败使进程以 exit code 255 结束，具体报错需查看该用例的 Traceback。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48847393631/job/150203726749

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48847393631/job/150203740763) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48847393631/job/150204234939) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48847393631/job/150204235000) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48847393631/job/150204235038) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48847393631/job/150204235157) |


## [Run #48838603595](https://github.com/sgl-project/sglang/actions/runs/48838603595)
- **分支**: `fix/hybrid-stateless-window-eviction`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48838603595

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48838603595/job/150172379066) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 6 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位是 setUpClass 阶段 server 启动失败还是断言失败。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48838603595/job/150172379066

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48838603595/job/150172379007) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48838603595/job/150172893174) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48838603595/job/150172893194) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48838603595/job/150172893203) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48838603595/job/150172893309) |


## [Run #48837893347](https://github.com/sgl-project/sglang/actions/runs/48837893347)
- **分支**: `feat/amazon-ergo-wave2b-a2a-none`
- **总耗时**: 13.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48837893347

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU attention 单元测试 test_npu_dsv41_low_ratio_backend.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48837893347/job/150169821351) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py 的 passed 为 false（耗时 5s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件输出定位失败原因。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48837893347/job/150169821351

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48837893347/job/150169821704) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48837893347/job/150170338179) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48837893347/job/150170338323) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48837893347/job/150170338326) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48837893347/job/150170338356) |


## [Run #48831939470](https://github.com/sgl-project/sglang/actions/runs/48831939470)
- **分支**: `mick/h3-pipeline-one-output-wait`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48831939470

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 日志下载失败 | HTTPSConnectionPool(host='productionresultssa16.blob.core.windows.net', port=443): Read timed out. | [job link](https://github.com/sgl-project/sglang/actions/runs/48831939470/job/150148729764) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48831939470/job/150148738007) |


## [Run #48830393364](https://github.com/sgl-project/sglang/actions/runs/48830393364)
- **分支**: `fix/nixl-ll-cap-max-running-requests`
- **总耗时**: 13.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48830393364

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束，需查看该用例的 Traceback 以定位具体错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274778

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289274759) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289741583) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289741638) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289741644) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48830393364/job/150289741743) |


## [Run #48829922725](https://github.com/sgl-project/sglang/actions/runs/48829922725)
- **分支**: `dflash-narrow-draft`
- **总耗时**: 15.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48829922725

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位失败原因（可能是 worker 生命周期相关断言或异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254516544

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150254540401) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150255012272) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150255012308) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150255012396) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48829922725/job/150255012411) |


## [Run #48827704554](https://github.com/sgl-project/sglang/actions/runs/48827704554)
- **分支**: `vlm-warmup-every-dp-encoder-rank`
- **总耗时**: 15.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48827704554

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出确认是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133624868

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150133650833) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150134169842) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150134169968) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150134170136) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827704554/job/150134170310) |


## [Run #48827482110](https://github.com/sgl-project/sglang/actions/runs/48827482110)
- **分支**: `qfv/spec-token-freq-pgo`
- **总耗时**: 13.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48827482110

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48827482110/job/150132862999) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出，以确认是 setUpClass 阶段 server 启动失败还是断言失败。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48827482110/job/150132862999

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827482110/job/150132890135) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827482110/job/150133391987) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827482110/job/150133392047) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827482110/job/150133392089) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48827482110/job/150133392273) |


## [Run #48825108962](https://github.com/sgl-project/sglang/actions/runs/48825108962)
- **分支**: `qwen3-vl-video-frame-group-encode`
- **总耗时**: 5.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48825108962

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48825108962/job/150124387524) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看其详细输出定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48825108962/job/150124387524

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48825108962/job/150124408626) |


## [Run #48824780149](https://github.com/sgl-project/sglang/actions/runs/48824780149)
- **分支**: `fix/sm100-elastic-ep-joiner-flashinfer-autotune`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48824780149

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48824780149/job/150289371725) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束，需查看该用例的 Traceback 定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48824780149/job/150289371725

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48824780149/job/150289371604) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48824780149/job/150289842731) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48824780149/job/150289842735) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48824780149/job/150289842744) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48824780149/job/150289842834) |


## [Run #48822246364](https://github.com/sgl-project/sglang/actions/runs/48822246364)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48822246364

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48822246364/job/150114258152) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48822246364/job/150114258152

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48822246364/job/150114279376) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48822246364/job/150114903873) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48822246364/job/150114903900) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48822246364/job/150114904004) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48822246364/job/150114904599) |


## [Run #48821789105](https://github.com/sgl-project/sglang/actions/runs/48821789105)
- **分支**: `feat/amazon-ergo-wave4-megamoe`
- **总耗时**: 15.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48821789105

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48821789105/job/150112654706) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体原因需查看其 Traceback，日志中未给出。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48821789105/job/150112654706

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821789105/job/150112654694) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821789105/job/150113194541) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821789105/job/150113194580) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821789105/job/150113194598) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821789105/job/150113194620) |


## [Run #48821254149](https://github.com/sgl-project/sglang/actions/runs/48821254149)
- **分支**: `feature/clover-support`
- **总耗时**: 16.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48821254149

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48821254149/job/150472210710) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体原因需查看其 Traceback，可能为 worker 生命周期相关断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48821254149/job/150472210710

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821254149/job/150472223641) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821254149/job/150472446982) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821254149/job/150472447018) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821254149/job/150472447021) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48821254149/job/150472447024) |


## [Run #48816012438](https://github.com/sgl-project/sglang/actions/runs/48816012438)
- **分支**: `amd/quark-w4a16-routing-kernel`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48816012438

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48816012438/job/150126463085) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48816012438/job/150126463085

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48816012438/job/150126463560) |


## [Run #48805544118](https://github.com/sgl-project/sglang/actions/runs/48805544118)
- **分支**: `amd/minimax-sparse-prefill-gfx942`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48805544118

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | 测试用例 test_dspark_npu_worker_lifecycle.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48805544118/job/150126067661) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48805544118/job/150126067661

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48805544118/job/150126067749) |


## [Run #48800547564](https://github.com/sgl-project/sglang/actions/runs/48800547564)
- **分支**: `deterministic-dsa-prefill-chunk-grid`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48800547564

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48800547564/job/150470881598) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 3 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48800547564/job/150470881598

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800547564/job/150470881662) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800547564/job/150471126970) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800547564/job/150471126973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800547564/job/150471126992) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800547564/job/150471127136) |


## [Run #48800519144](https://github.com/sgl-project/sglang/actions/runs/48800519144)
- **分支**: `rocm-deterministic-allow-dsa`
- **总耗时**: 14.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48800519144

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48800519144/job/150471219753) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48800519144/job/150471219753

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800519144/job/150471219665) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800519144/job/150471458434) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800519144/job/150471458459) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800519144/job/150471458470) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800519144/job/150471458503) |


## [Run #48787954008](https://github.com/sgl-project/sglang/actions/runs/48787954008)
- **分支**: `minimax-m31-sm90-fp8-v2-prefill-kernel`
- **总耗时**: 15.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48787954008

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48787954008/job/150606113502) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以确认是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48787954008/job/150606113502

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787954008/job/150606113569) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787954008/job/150606312846) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787954008/job/150606312849) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787954008/job/150606312883) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787954008/job/150606312911) |


## [Run #48770809781](https://github.com/sgl-project/sglang/actions/runs/48770809781)
- **分支**: `amd/fix-minimax-m3-gfx942-w4a16`
- **总耗时**: 12.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48770809781

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48770809781/job/150126826936) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48770809781/job/150126826936

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770809781/job/150126826895) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770809781/job/150127318271) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770809781/job/150127318288) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770809781/job/150127318370) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770809781/job/150127318395) |


## [Run #48757235579](https://github.com/sgl-project/sglang/actions/runs/48757235579)
- **分支**: `ywj/upstream_pla`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48757235579

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48757235579/job/150348936490) |

- **extra-a-test-npu**: TIMINGS 显示仅 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（如 setUpClass 中 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48757235579/job/150348936490

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48757235579/job/150348936365) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48757235579/job/150349418404) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48757235579/job/150349418405) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48757235579/job/150349418446) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48757235579/job/150349418507) |


## [Run #48721604906](https://github.com/sgl-project/sglang/actions/runs/48721604906)
- **分支**: `sam-fused-rel-pos-attn`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48721604906

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48721604906/job/150606155677) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48721604906/job/150606155677

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721604906/job/150606162104) |


## [Run #48699127515](https://github.com/sgl-project/sglang/actions/runs/48699127515)
- **分支**: `perf/fla-gdn-kda-chunk-inplace-vnew-free-intermediates`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48699127515

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48699127515/job/150209272264) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48699127515/job/150209272264

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48699127515/job/150209272304) |


---
*Auto-generated by ci_monitor.py*