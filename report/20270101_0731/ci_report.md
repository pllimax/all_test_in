# NPU CI 执行监控（2026-12-31）
**生成时间**: 2027-01-01 07:29
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-31 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 216

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1299 个 | 失败 288 个 | 成功 Job 平均耗时 10.6min
- **Run 执行情况**: 成功 154 个 | 失败 62 个 | 成功 Run 平均耗时 20.0min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (1) | 39.5min | #52902948547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770012) |
| multimodal-gen-test-1-npu-a3 (1) | 38.4min | #52902948547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770101) |
| multimodal-gen-test-1-npu-a3 (0) | 37.9min | #52902948547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770019) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 37.4min | #52902948547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677574) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.9min | #52930461105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892915516) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.0min | #52890409403 | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.8min | #52917987631 | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762951) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.9min | #52930461105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916115) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 30.2min | #52902948547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677521) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 29.9min | #52930461105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916665) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 43.0min | #52902948547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821769997) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.9min | #52914203132 | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401363) |
| multimodal-gen-test-4-npu-a3 (0) | 28.8min | #52890409403 | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744163821) |
| multimodal-gen-test-4-npu-a3 (0) | 27.7min | #52930461105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892913479) |
| multimodal-gen-test-4-npu-a3 (0) | 26.4min | #52914203132 | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509324) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 26.0min | #52913025814 | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482419) |
| multimodal-gen-test-4-npu-a3 (0) | 25.6min | #52893975792 | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755494713) |
| multimodal-gen-test-4-npu-a3 (0) | 21.4min | #52917987631 | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878760259) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.0min | #52916207744 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825885938) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.1min | #52968437753 | [job link](https://github.com/sgl-project/sglang/actions/runs/52968437753/job/163998863119) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-a-test-npu | 214 | 171 | 43 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163738890754)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734252369)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828555302)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810623686)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52886439396/job/163727924480) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 164 | 125 | 5 | 31 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465065)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416161)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067676)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844458)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915462) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 175 | 134 | 5 | 30 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825885938)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416177)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067741)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844539)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405938) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 175 | 133 | 4 | 30 | 8 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416113)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067660)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844459)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761406010) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 164 | 127 | 3 | 31 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067646)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844418)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915514) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 161 | 123 | 3 | 29 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416185)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067728)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405914) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 161 | 125 | 4 | 27 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465053)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416209)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067715)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844482) |
| multimodal-gen-test-4-npu-a3 (0) | 17 | 10 | 6 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52943499433/job/163916196605)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892913479)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878760259)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821769997)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755494713) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 15 | 11 | 0 | 4 | 0 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15 | 11 | 0 | 4 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 14 | 11 | 0 | 3 | 0 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 15 | 13 | 0 | 2 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 13 | 11 | 0 | 2 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 15 | 13 | 0 | 2 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 13 | 11 | 0 | 2 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_ascend_hybrid_linear_attn.py` | 61 | 23 | 38 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163738890754)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734252369)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828555302) |
| `qwen_image_t2i_2npu` | 7 | 0 | 7 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52943499433/job/163916196605)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892913479)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878760259) |
| `npu_ascend_backend.py` | 58 | 54 | 4 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901288290)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902002841)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915467161) |
| `sparsity_driven_kv_offload_config.py` | 63 | 62 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163674967055) |
| `npu_mtp_lifecycle.py` | 13 | 12 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915462) |
| `npu_fused_manager_device.py` | 12 | 11 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915514) |
| `npu_pd_disaggregation.py` | 18 | 17 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825885938) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #52893975792 | `perf/dspark-ring-commit-inject-layout` | 62.8min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52893975792) |
| #52902948547<br>[#46208 [Feat] [NPU] multimodal: support mm_feature_transport=npu_ipc](https://github.com/sgl-project/sglang/pull/46208) | `feat/mm-feature-transport-npu-ipc` | 51.9min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52902948547) |
| #52890409403<br>[#63381 [CI] [NPU] deps: Bump kernel tag to post13 and memfabric-hybrid](https://github.com/sgl-project/sglang/pull/63381) | `main` | 38.5min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52890409403) |
| #52896471241 | `feat/unified-l3-keys-hybrid-swa` | 36.4min | 3 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52896471241) |
| #52914203132 | `codex/dsv41-target-metadata` | 34.3min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52914203132) |
| #52922342865<br>[#61282 [Perf] [NPU] dsa: Stream q_b/w_kc for token-sharded long-context prefill](https://github.com/sgl-project/sglang/pull/61282) | `token_shard_qb_wkc` | 32.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52922342865) |
| #52880244298<br>[#63336 [Perf] kernels/moe: Optimize post_reorder_deepgemm launch grid and TOPK specialization](https://github.com/sgl-project/sglang/pull/63336) | `feat/post-reorder-deepgemm` | 30.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52880244298) |
| #52930461105<br>[#63381 [CI] [NPU] deps: Bump kernel tag to post13 and memfabric-hybrid](https://github.com/sgl-project/sglang/pull/63381) | `main` | 28.8min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52930461105) |
| #52913025814<br>[#61883 [Feat] dsa/spec/cg: Add 1M DSA indexer chunking, breakable prefill CG, and MRoPE/MTP fixes](https://github.com/sgl-project/sglang/pull/61883) | `feat/dsa-spec-cg-infra` | 28.3min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52913025814) |
| #52879573618<br>[#63381 [CI] [NPU] deps: Bump kernel tag to post13 and memfabric-hybrid](https://github.com/sgl-project/sglang/pull/63381) | `main` | 28.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52879573618) |
| #52895975654 | `fix/http-cors-no-credentials` | 27.0min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52895975654) |
| #52876527170<br>[#63375 [Fix] [NPU] dspark: Fix attribute typo in DSpark target-verify graph capture](https://github.com/sgl-project/sglang/pull/63375) | `main` | 26.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52876527170) |
| #52880751390<br>[#54816 [Perf] speculative: Enable seedless EAGLE draft CUDA graph for disaggregated decode](https://github.com/sgl-project/sglang/pull/54816) | `pr-eagle-noseed-pd-admit` | 25.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52880751390) |
| #52901665914<br>[#63432 [Fix] speculative: Reclaim dead Triton graph buffers and bound default max_running_requests](https://github.com/sgl-project/sglang/pull/63432) | `mick/fix-spec-triton-graph-mem-and-cap` | 23.7min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52901665914) |
| #52917987631<br>[#60489 [Perf] [NPU] dspark: Overlap static target verify metadata with draft replay on A5](https://github.com/sgl-project/sglang/pull/60489) | `codex/dsv41-target-metadata` | 23.3min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52917987631) |
| #52882699586 | `codex/dsv41-target-metadata` | 22.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52882699586) |
| #52270061679<br>[#55927 [Perf] [AMD] inkling2: sequence-parallel prefill on ROCm, with fewer small kernels and an FP8 attention-input gather](https://github.com/sgl-project/sglang/pull/55927) | `pr/inkling2-sp-prefill` | 21.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52270061679) |
| #52916207744 | `feat/unified-l3-keys-hybrid-swa` | 21.1min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52916207744) |
| #52888348459<br>[#61883 [Feat] dsa/spec/cg: Add 1M DSA indexer chunking, breakable prefill CG, and MRoPE/MTP fixes](https://github.com/sgl-project/sglang/pull/61883) | `feat/dsa-spec-cg-infra` | 21.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52888348459) |
| #52881716986<br>[#61883 [Feat] dsa/spec/cg: Add 1M DSA indexer chunking, breakable prefill CG, and MRoPE/MTP fixes](https://github.com/sgl-project/sglang/pull/61883) | `feat/dsa-spec-cg-infra` | 20.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52881716986) |
| #52877881548<br>[#62045 [Feat] [MLU] attention: Support speculative decoding for DSA](https://github.com/sgl-project/sglang/pull/62045) | `feat/mlu-dsa-spec-decode` | 19.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52877881548) |
| #52897320868<br>[#63372 [Refactor] spec: Store cross-step `spec_info` state in pool-indexed relay tables](https://github.com/sgl-project/sglang/pull/63372) | `lsyin/batch-l2-spec-slot-state` | 19.2min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52897320868) |
| #52878436324<br>[#61883 [Feat] dsa/spec/cg: Add 1M DSA indexer chunking, breakable prefill CG, and MRoPE/MTP fixes](https://github.com/sgl-project/sglang/pull/61883) | `feat/dsa-spec-cg-infra` | 19.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52878436324) |
| #52270080262<br>[#55902 [Perf] [AMD] inkling2: prefill attention on a Gluon unified-attention kernel on gfx950](https://github.com/sgl-project/sglang/pull/55902) | `pr/inkling2-unified-attention` | 18.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52270080262) |
| #52882661133<br>[#57416 [Feat] activation-monitors: Add activation monitors and async sidecar scorer integration](https://github.com/sgl-project/sglang/pull/57416) | `jimmy/iris-no-revert` | 18.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52882661133) |
| #52878328566<br>[#62882 [Refactor] [MLU] attention: Pack INT8 KV cache pages for efficient cache transfers](https://github.com/sgl-project/sglang/pull/62882) | `refactor/mlu-int8-kv-layout` | 18.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52878328566) |
| #52866473728<br>[#53966 [Perf] model_executor: Add VerifyMetadataRunner to overlap graph-captured target-verify metadata prep](https://github.com/sgl-project/sglang/pull/53966) | `k31/S3-verify-metadata-staging` | 18.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52866473728) |
| #52268707843<br>[#47157 [Perf] [AMD] gdn: Tune the ROCm decode Conv1D update and recurrent state streaming](https://github.com/sgl-project/sglang/pull/47157) | `perf/qwen35-rocm-gdn-decode-tuning` | 18.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52268707843) |
| #52886514597<br>[#53316 [Feat] sail: support MegaMoE fused MoE and MegaGate routing [6/N]](https://github.com/sgl-project/sglang/pull/53316) | `ywj/upstream_sail_megamoe` | 18.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52886514597) |
| #52896669703<br>[#60417 [Perf] [AMD] DSV4.1: Fuse MXFP8 quants into attention and wo_a on gfx950](https://github.com/sgl-project/sglang/pull/60417) | `jacob/dsv41-fused-attn-wo-a` | 17.6min | 5 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52896669703) |
| #52872468866<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 17.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52872468866) |
| #52881878403<br>[#51128 [Perf] [AMD] GLM-5.3-Flash: Faster MoE router on gfx950](https://github.com/sgl-project/sglang/pull/51128) | `jacob/glm53-flash-moe-router-gemm-hip-v2` | 17.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52881878403) |
| #52882644463<br>[#57826 [Feat] hicache: Add optional KV token-origin metadata across device pools, L2, and Mooncake L3](https://github.com/sgl-project/sglang/pull/57826) | `jimmy/iris-c1-pr3b-kv-token-origins` | 16.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52882644463) |
| #52882646748<br>[#57827 [Feat] disaggregation: Transfer optional KV token-origin metadata over Mooncake and NIXL](https://github.com/sgl-project/sglang/pull/57827) | `jimmy/iris-c1-pr4-pd-token-origins` | 16.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52882646748) |
| #52882642881<br>[#57824 [Feat] srt: Add residual capture consumer protocol and forward auxiliary output plumbing](https://github.com/sgl-project/sglang/pull/57824) | `jimmy/iris-c1-pr2a-residual-capture` | 16.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52882642881) |
| #52885405167<br>[#63061 [Chore] deps: Bump FlashInfer to 0.7.8.post1](https://github.com/sgl-project/sglang/pull/63061) | `bump-flashinfer-0.7.8.post1` | 15.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52885405167) |
| #52968437753<br>[#61047 [Perf] vlm/unlimited-ocr: Keep spatial crop shapes on host and directly assemble page vision features](https://github.com/sgl-project/sglang/pull/61047) | `opt/uocr-host-spatial-crop` | 14.0min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52968437753) |
| #52943499433<br>[#63567 [Fix] diffusion: Align eager ring attention merge with sigmoid online-softmax rounding](https://github.com/sgl-project/sglang/pull/63567) | `fix/ring-merge-sigmoid-parity` | 13.5min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52943499433) |
| #52899225954 | `fix/http-cors-no-credentials` | 13.5min | 5 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52899225954) |
| #52887624785<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 12.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52887624785) |
| #52916231729<br>[#50650 [Feat] hicache: Support Mooncake L3 in buffer_only mode under logical-page KV sharding](https://github.com/sgl-project/sglang/pull/50650) | `feat/hicache-l3-kv-sharding` | 12.4min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52916231729) |
| #52883197082<br>[#61526 [Fix] disaggregation/decode: Admit long prompts under unified memory](https://github.com/sgl-project/sglang/pull/61526) | `um-pd/decode-budget` | 11.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52883197082) |
| #52885996477<br>[#62045 [Feat] [MLU] attention: Support speculative decoding for DSA](https://github.com/sgl-project/sglang/pull/62045) | `feat/mlu-dsa-spec-decode` | 10.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52885996477) |
| #52925828286 | `fix/http-cors-no-credentials` | 9.9min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52925828286) |
| #52889710798<br>[#60796 [Refactor] [NPU] deepseek-v4.1: Simplify SWA bounded replay and support prefill CP](https://github.com/sgl-project/sglang/pull/60796) | `dsv41_npu_replay_cleanup` | 9.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52889710798) |
| #52870562134<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 9.4min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52870562134) |
| #52886413956 | `dark/jit-cleanup-hopper-sm90` | 9.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52886413956) |
| #52886418472 | `dark/jit-cleanup-deepseek-v4` | 8.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52886418472) |
| #52886407299 | `dark/jit-cleanup-sm120-sm107` | 8.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52886407299) |
| #52886403376<br>[#63158 [Feat] [NVIDIA] attention: Add PDL tcgen05 exact fallback and deterministic mode for FP4/FP8 LiteTopK prefill](https://github.com/sgl-project/sglang/pull/63158) | `dark/litetopk-fp8-fallback` | 8.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52886403376) |
| #52874771282<br>[#61883 [Feat] dsa/spec/cg: Add 1M DSA indexer chunking, breakable prefill CG, and MRoPE/MTP fixes](https://github.com/sgl-project/sglang/pull/61883) | `feat/dsa-spec-cg-infra` | 8.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52874771282) |
| #52886423293 | `dark/jit-cleanup-gemm-quant-moe-lora` | 7.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52886423293) |
| #52885342925<br>[#63372 [Refactor] spec: Store cross-step `spec_info` state in pool-indexed relay tables](https://github.com/sgl-project/sglang/pull/63372) | `lsyin/batch-l2-spec-slot-state` | 7.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52885342925) |
| #52883977519<br>[#60190 [Fix] deepseek-v4.1: Accept thinking content parts in assistant history](https://github.com/sgl-project/sglang/pull/60190) | `fix/dsv41-thinking-parts` | 7.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52883977519) |
| #52885522079<br>[#51976 [Perf] [NVIDIA] qsa: FlashInfer prims-ts sparse decode attention backend (opt-in)](https://github.com/sgl-project/sglang/pull/51976) | `dhiraj113/qsa-flashinfer-sparse-decode` | 7.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52885522079) |
| #52877783894<br>[#58567 [Feat] [NPU] minimax: Support M3.1 Flash with ModelSlim MXFP8 and DSpark on arch35](https://github.com/sgl-project/sglang/pull/58567) | `feat/minimax-m31-mxfp8-npu` | 7.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52877783894) |
| #52878693016<br>[#63372 [Refactor] spec: Store cross-step `spec_info` state in pool-indexed relay tables](https://github.com/sgl-project/sglang/pull/63372) | `lsyin/batch-l2-spec-slot-state` | 6.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52878693016) |
| #52883539752<br>[#48340 [Feat] hicache: Add a direct_kernel IO backend on page_row for MLA/DSA pools](https://github.com/sgl-project/sglang/pull/48340) | `glm52-page-row-hicache` | 6.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52883539752) |
| #52878569175<br>[#62381 [Refactor] model_runner: Own per-runner execution_config](https://github.com/sgl-project/sglang/pull/62381) | `lsyin/model-role-dcp-exec-config` | 6.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52878569175) |
| #52883619388<br>[#59425 [Feat] [XPU] deepseek-v4.1: Enable DeepSeek-V4.1 XPU serving](https://github.com/sgl-project/sglang/pull/59425) | `dsv4.1_api` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52883619388) |
| #52886439396<br>[#63322 [Perf] [AMD] attention: Opt-in pipelined Triton GQA decode on gfx950](https://github.com/sgl-project/sglang/pull/63322) | `oss-sync-a25ecd54e9` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52886439396) |
| #52268584362<br>[#49605 [Fix] benchmark: Keep the image placeholder token out of random image prompts for processor-less checkpoints](https://github.com/sgl-project/sglang/pull/49605) | `fix/bench-image-token-id-from-config` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52268584362) |

---


## [Run #52968437753](https://github.com/sgl-project/sglang/actions/runs/52968437753)
- **分支**: `opt/uocr-host-spatial-crop`
- **总耗时**: 14.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52968437753

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.1min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52968437753/job/163998863119) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、测试日志 artifact 上传成功及 post job 清理，无 Traceback/RuntimeError/退出码等失败证据，无法定位根因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52968437753/job/163998863119

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52968437753/job/163998435821) |
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52968437753/job/163998435909) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52968437753/job/163998862962) |


## [Run #52943499433](https://github.com/sgl-project/sglang/actions/runs/52943499433)
- **分支**: `fix/ring-merge-sigmoid-parity`
- **总耗时**: 13.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52943499433

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 10.6min | 其他 | 作业失败但日志中未见具体错误，仅上传了 diffusion-failures 产物，疑似测试用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52943499433/job/163916196605) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被截断，仅见 artifact 上传与清理，无 Traceback/RuntimeError。产物名 diffusion-failures-npu-2 表明多模态生成用例失败，需查看被省略的测试输出确认根因。
  - 失败用例: qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52943499433/job/163916196605

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52943499433/job/163915813218) |
| multimodal-gen-test-4-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52943499433/job/163916196585) |


## [Run #52930461105](https://github.com/sgl-project/sglang/actions/runs/52930461105)
- **分支**: `main`
- **总耗时**: 28.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52930461105

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 27.7min | 其他 | 作业日志被截断，仅见产物上传与清理，未见具体失败错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892913479) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中仅显示上传 diffusion-failures-npu-2-part0-3.zip 及 post job cleanup，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志。
  - 失败用例: qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892913479

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892914410) |
| multimodal-gen-test-1-npu-a3 (1) | 20.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892915140) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892915207) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892915434) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892915516) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 23.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892915555) |
| multimodal-gen-test-1-npu-a3 (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892915983) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916045) |
| multimodal-gen-test-4-npu-a3 (1) | 24.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916053) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916115) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916276) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916288) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916503) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 29.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916665) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 27.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916680) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892916972) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 14.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892917080) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52930461105/job/163892917956) |


## [Run #52925828286](https://github.com/sgl-project/sglang/actions/runs/52925828286)
- **分支**: `fix/http-cors-no-credentials`
- **总耗时**: 9.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52925828286

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | 其他 | 日志片段未包含实际失败错误，仅显示测试日志产物上传成功与作业清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163857234136) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.5min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163857234164) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163858564845) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.7min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出且无日志产物上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163858564919) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传（selected-test-logs-extra-b-test-2-npu-a3-part1-1.zip）及 post job cleanup，未出现 Traceback/RuntimeError/退出码 5 等真实错误，需查看被省略的中间日志或测试日志 artifact 才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163857234136

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才可能含 Traceback/退出码 5 的根因，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163857234164

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifacts 上传，且无 Traceback/RuntimeError 等真实错误；结合退出码 5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163858564845

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出，说明测试脚本未正常执行或提前退出（可能 setUpClass 启动 server 失败），需查看被省略的中间日志确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163858564919

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163856836486) |
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163856836540) |
| sgl-router-build-aarch64 / Build sgl-router | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163856937911) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163857234132) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52925828286/job/163857234151) |


## [Run #52922342865](https://github.com/sgl-project/sglang/actions/runs/52922342865)
- **分支**: `token_shard_qb_wkc`
- **总耗时**: 32.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52922342865

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834803) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834824) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834850) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834869) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860835160) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858184163) |
| extra-a-test-npu | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858184197) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532170) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532182) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532196) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532223) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532231) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532250) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532307) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 29.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163858532340) |
| multimodal-gen-test-1-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834243) |
| multimodal-gen-test-4-npu-a3 (1) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834334) |
| multimodal-gen-test-4-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834338) |
| multimodal-gen-test-1-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52922342865/job/163860834424) |


## [Run #52917987631](https://github.com/sgl-project/sglang/actions/runs/52917987631)
- **分支**: `codex/dsv41-target-metadata`
- **总耗时**: 23.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52917987631

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 21.4min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志省略了具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878760259) |

- **multimodal-gen-test-4-npu-a3 (0)**: 作业最终上传了 diffusion-failures-npu-2-part0-3.zip（8个文件），说明测试用例失败；但日志中间被省略，未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看完整日志或产物。
  - 失败用例: qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878760259

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878760731) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878761301) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 28.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762075) |
| multimodal-gen-test-1-npu-a3 (1) | 23.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762315) |
| multimodal-gen-test-1-npu-a3 (0) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762337) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 24.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762586) |
| multimodal-gen-test-4-npu-a3 (1) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762601) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762706) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762747) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762911) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878762951) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878763168) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878763279) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 20.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878763325) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878763512) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878763934) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878764191) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 28.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52917987631/job/163878764429) |


## [Run #52916332705](https://github.com/sgl-project/sglang/actions/runs/52916332705)
- **分支**: `feat/mlu-dsa-spec-decode`
- **总耗时**: 14.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52916332705

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163826326236) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163826326239) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163826326240) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163826326264) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 12.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163826326281) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.2min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163826326283) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163825889336) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916332705/job/163825889411) |


## [Run #52916231729](https://github.com/sgl-project/sglang/actions/runs/52916231729)
- **分支**: `feat/hicache-l3-kv-sharding`
- **总耗时**: 12.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52916231729

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.3min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895363) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895376) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.3min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895522) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.3min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895570) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均正常；中间省略段含实际失败原因，需完整日志确认（如退出码5对应 setUpClass 中 server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895363

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895376

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895522

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行结果，无法定位退出码 5 的具体 Traceback，需查看完整日志或 selected-test-logs 产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895570

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825555121) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825555290) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895445) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916231729/job/163825895454) |


## [Run #52916207744](https://github.com/sgl-project/sglang/actions/runs/52916207744)
- **分支**: `feat/unified-l3-keys-hybrid-swa`
- **总耗时**: 21.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52916207744

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825885938) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825885938

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825525473) |
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825525483) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825885962) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825885990) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825886002) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825886021) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52916207744/job/163825886185) |


## [Run #52914203132](https://github.com/sgl-project/sglang/actions/runs/52914203132)
- **分支**: `codex/dsv41-target-metadata`
- **总耗时**: 34.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52914203132

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.9min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401363) |
| multimodal-gen-test-4-npu-a3 (0) | 26.4min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 失败产物，但日志未显示具体错误堆栈。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509324) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试执行与退出码 5 的 Traceback，无法据此判定具体原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401363

- **multimodal-gen-test-4-npu-a3 (0)**: 作业运行约26分钟后结束，上传了 diffusion-failures-npu-2-part0-2.zip（8个文件），说明测试用例存在失败；但日志中段被省略，未见 Traceback/RuntimeError 等真实错误，无法确定是 server 启动失败还是用例断言失败，需查看完整日志或失败产物。
  - 失败用例: qwen_image_t2i_2npu, qwen_image_t2i_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509324

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163819994532) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820013665) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401279) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401316) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 26.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401317) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 26.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401319) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401362) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401394) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163820401463) |
| multimodal-gen-test-1-npu-a3 (0) | 22.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509305) |
| multimodal-gen-test-4-npu-a3 (1) | 22.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509321) |
| multimodal-gen-test-1-npu-a3 (1) | 23.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509336) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509858) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509933) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509961) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822509975) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52914203132/job/163822510047) |


## [Run #52913025814](https://github.com/sgl-project/sglang/actions/runs/52913025814)
- **分支**: `feat/dsa-spec-cg-infra`
- **总耗时**: 28.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52913025814

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 26.0min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482419) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码，无法定位根因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482419

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815007574) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815032413) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482403) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482439) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482449) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482465) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52913025814/job/163815482481) |


## [Run #52902948547](https://github.com/sgl-project/sglang/actions/runs/52902948547)
- **分支**: `feat/mm-feature-transport-npu-ipc`
- **总耗时**: 51.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52902948547

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 43.0min | 其他 | 作业失败但日志中未见具体错误，仅上传了 diffusion-failures 产物，需查看被省略的中间日志确认根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821769997) |

- **multimodal-gen-test-4-npu-a3 (0)**: 可见日志仅为 runner 初始化、artifact 上传与清理，无 Traceback/RuntimeError；失败原因位于省略段，需查看完整日志或上传的 diffusion-failures-npu-2-part0-2.zip 定位。
  - 失败用例: qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821769997

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819247702) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819247790) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677447) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 30.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677521) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677566) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 37.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677574) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677579) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677611) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677650) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 28.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163819677732) |
| multimodal-gen-test-4-npu-a3 (1) | 39.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770012) |
| multimodal-gen-test-1-npu-a3 (0) | 37.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770019) |
| multimodal-gen-test-1-npu-a3 (1) | 38.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770101) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770543) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770564) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770711) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770722) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52902948547/job/163821770730) |


## [Run #52901665914](https://github.com/sgl-project/sglang/actions/runs/52901665914)
- **分支**: `mick/fix-spec-triton-graph-mem-and-cap`
- **总耗时**: 23.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52901665914

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.9min | 环境问题 | 测试日志文件未生成，作业未产出任何测试日志，疑似测试进程未正常启动或提前退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465053) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.3min | 环境问题 | 测试日志未生成，作业在运行测试脚本阶段即结束，疑似 NPU 环境或 server 启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465065) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出；作业在 k8s 执行阶段后直接进入清理，未见 Traceback，推测 NPU 容器内测试脚本未运行或 server 启动前即失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465053

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 执行步骤后直接进入清理，说明测试脚本未正常产出日志，可能为 NPU 环境/server 启动失败导致提前退出。
  链接: https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465065

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163777971003) |
| extra-a-test-npu | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163777971004) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465029) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465044) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465074) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52901665914/job/163778465089) |


## [Run #52899225954](https://github.com/sgl-project/sglang/actions/runs/52899225954)
- **分支**: `fix/http-cors-no-credentials`
- **总耗时**: 13.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52899225954

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.9min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似测试进程异常退出或未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416113) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.6min | 环境问题 | 测试日志未生成，作业在测试执行阶段即失败，无有效测试输出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416161) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.0min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416177) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.4min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416185) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416193) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.6min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416209) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业直接进入清理阶段，说明测试脚本未正常运行或进程被提前终止，属环境/执行异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416113

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志；作业在 k8s 执行步骤后直接进入清理，缺少 Traceback 等真实错误信息，疑似 runner/容器环境或测试启动阶段异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416161

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出，说明用例未正常执行；结合退出码 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416177

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中未见任何测试执行输出或 Traceback，仅提示 /tmp/test-logs/*.log 未找到，随后直接进入 Post job cleanup，说明测试脚本未实际运行或容器内测试进程未启动，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416185


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中未见 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志，可能 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL）或容器环境异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770416209

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770020672) |
| extra-a-test-npu | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52899225954/job/163770020710) |


## [Run #52897320868](https://github.com/sgl-project/sglang/actions/runs/52897320868)
- **分支**: `lsyin/batch-l2-spec-slot-state`
- **总耗时**: 19.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52897320868

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.4min | 环境问题 | 测试日志未生成，作业在测试执行阶段未产出任何日志文件即结束，疑似 NPU 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067646) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.9min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067660) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.9min | 环境问题 | 测试日志未生成，作业在运行测试脚本前即结束，疑似 NPU 环境或 runner 异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067676) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.0min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067715) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.1min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/k8s 环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067728) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067741) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 执行步骤后直接进入清理阶段，说明测试脚本未正常运行或容器内环境异常，需检查 NPU 容器启动与测试脚本执行情况。
  链接: https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067646

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试执行或 Traceback 输出，说明测试脚本未真正运行，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067660

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理阶段，说明测试脚本未真正运行，属环境/runner 问题而非代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067676

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未产生日志，作业提前结束；结合退出码 5 常见于 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），但本段日志未包含具体 Traceback，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067715

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未产生日志，作业提前退出，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067728

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志；结合退出码 5，最可能是 setUpClass 阶段 server 启动失败（如 host OOM 或进程被 SIGKILL），需查看被省略的中间日志确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163764067741

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163763698869) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52897320868/job/163763698928) |


## [Run #52896669703](https://github.com/sgl-project/sglang/actions/runs/52896669703)
- **分支**: `jacob/dsv41-fused-attn-wo-a`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52896669703

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.5min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行即结束，疑似环境/runner 异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844418) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844455) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.1min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844458) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.4min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似环境/runner 侧问题。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844459) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.1min | 环境问题 | 作业未产生测试日志，测试阶段疑似未正常执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844482) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.5min | 环境问题 | 作业未产生测试日志，测试阶段疑似未正常执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844539) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试输出或 Traceback；上传 artifact 时提示 /tmp/test-logs/*.log 不存在，说明测试阶段未运行或提前退出，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844418


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅见 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试阶段未真正运行，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844458

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅见 'No files were found with /tmp/test-logs/*.log'，说明测试未运行或未生成日志，随后直接进入 post cleanup，属环境/runner 异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844459

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中未见任何 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试脚本未产出日志，疑似 runner/容器环境或测试启动环节异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844482

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试输出或 Traceback；上传产物时提示 /tmp/test-logs/*.log 不存在，说明测试脚本未运行或提前退出，属环境/执行异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764844539

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764492370) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52896669703/job/163764492431) |


## [Run #52896471241](https://github.com/sgl-project/sglang/actions/runs/52896471241)
- **分支**: `feat/unified-l3-keys-hybrid-swa`
- **总耗时**: 36.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52896471241

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.2min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405914) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.0min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常结束，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405938) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.1min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761406010) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 runner 初始化与清理，未出现任何测试输出或 Traceback；上传产物时提示 /tmp/test-logs/*.log 不存在，说明测试脚本未产生日志，作业提前失败，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405914

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即退出（退出码5，unittest errors，常见于 setUpClass 阶段 server 启动失败如 OOM/SIGKILL）。需查看被省略的中间日志确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405938

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifacts 上传；中间省略部分未见 Traceback，仅见 Node 弃用警告与清理流程，疑似测试进程未产出日志即失败（如 server 启动失败/被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761406010

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761024047) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761024058) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405973) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761405974) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52896471241/job/163761406008) |


## [Run #52895975654](https://github.com/sgl-project/sglang/actions/runs/52895975654)
- **分支**: `fix/http-cors-no-credentials`
- **总耗时**: 27.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52895975654

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.4min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似 NPU 环境或 server 启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763133) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.6min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似测试进程异常退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763140) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.8min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763148) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 环境问题 | 作业在容器内执行阶段异常结束，未产生测试日志，疑似 runner/pod 文件传输与清理异常导致。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763151) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 环境问题 | 作业未产生测试日志，测试脚本未实际运行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763162) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.6min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763186) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出，说明用例未正常执行；结合退出码 5，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763133

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未正常执行或提前崩溃（可能 setUpClass 阶段 server 启动失败/进程被 SIGKILL），需查看更早的省略日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763140

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中未见 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志，可能 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL）或容器环境异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763148

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 execCpToPod 校验未收敛（set_output 文件大小不一致）并重试，随后提示 /tmp/test-logs/*.log 未找到、无产物上传，作业随即进入 post cleanup，未见测试实际运行或 Traceback，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763151

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试执行输出；上传产物时提示 /tmp/test-logs/*.log 不存在，说明测试阶段未运行或提前退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763162

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未实际运行，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759763186

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759344298) |
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52895975654/job/163759344396) |


## [Run #52894079572](https://github.com/sgl-project/sglang/actions/runs/52894079572)
- **分支**: `feat/unified-l3-keys-hybrid-swa`
- **总耗时**: 19.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52894079572

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 18.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753485713) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 18.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753485731) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 18.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753485783) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753485802) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753485825) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753485856) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753143976) |
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52894079572/job/163753144078) |


## [Run #52893975792](https://github.com/sgl-project/sglang/actions/runs/52893975792)
- **分支**: `perf/dspark-ring-commit-inject-layout`
- **总耗时**: 62.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52893975792

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753378744) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753378752) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753378769) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753378779) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753378807) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753378810) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753378851) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753380216) |
| multimodal-gen-test-4-npu-a3 (0) | 25.6min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志未显示具体错误 | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755494713) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755495166) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755495184) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755495204) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755495239) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755495293) |









- **multimodal-gen-test-4-npu-a3 (0)**: 作业运行约25分钟后失败，上传了 diffusion-failures-npu-2-part0-2.zip（8个文件），但省略的日志中未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看完整日志或失败产物。
  - 失败用例: qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755494713






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753035587) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163753037224) |
| multimodal-gen-test-4-npu-a3 (1) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755494698) |
| multimodal-gen-test-1-npu-a3 (0) | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755494706) |
| multimodal-gen-test-1-npu-a3 (1) | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52893975792/job/163755494737) |


## [Run #52890409403](https://github.com/sgl-project/sglang/actions/runs/52890409403)
- **分支**: `main`
- **总耗时**: 38.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52890409403

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915462) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见实际失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915514) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915534) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915549) |
| multimodal-gen-test-4-npu-a3 (0) | 28.8min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志省略了具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744163821) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744164603) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、测试日志 artifact 上传成功及 post job 清理，无 Traceback/RuntimeError/退出码等失败证据，无法定位根因，需查看被省略的中间日志。
  - 失败用例: npu_mtp_lifecycle.py, npu_mtp_lifecycle.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915462

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均正常；中间省略段应含真实失败原因（如退出码 5 对应的 setUpClass 中 server 启动失败），需查看完整日志确认。
  - 失败用例: npu_fused_manager_device.py, npu_fused_manager_device.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915514



- **multimodal-gen-test-4-npu-a3 (0)**: 作业运行约28分钟后上传 diffusion-failures-npu-2-part0-2.zip（8个文件），说明测试用例失败并产出失败产物；日志中间部分被省略，未见 Traceback/RuntimeError 等真实错误，无法确定是 server 启动失败还是用例断言失败，需查看完整日志或该 artifact。
  - 失败用例: qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu, qwen_image_t2i_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744163821


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741481924) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741481986) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915570) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915627) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163741915681) |
| multimodal-gen-test-4-npu-a3 (1) | 23.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744163850) |
| multimodal-gen-test-1-npu-a3 (1) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744163880) |
| multimodal-gen-test-1-npu-a3 (0) | 23.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744163920) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744164552) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744164597) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744164643) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52890409403/job/163744164656) |


## [Run #52889710798](https://github.com/sgl-project/sglang/actions/runs/52889710798)
- **分支**: `dsv41_npu_replay_cleanup`
- **总耗时**: 9.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52889710798

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163738890754) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163739228042) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163739228055) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163739228072) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163739228075) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163739228091) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163739228142) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 9s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163738890754







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52889710798/job/163738892638) |


## [Run #52888348459](https://github.com/sgl-project/sglang/actions/runs/52888348459)
- **分支**: `feat/dsa-spec-cg-infra`
- **总耗时**: 21.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52888348459

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734252369) |

- **extra-a-test-npu**: TIMINGS 显示仅 test_npu_ascend_hybrid_linear_attn.py 为 passed:false（耗时 11s），其余 NPU 用例均通过，随后进程以 exit code 255 结束；日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734252369

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734252237) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734744276) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734744315) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734744337) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734744346) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734744374) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52888348459/job/163734744399) |


## [Run #52887624785](https://github.com/sgl-project/sglang/actions/runs/52887624785)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 12.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52887624785

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828555302) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828926675) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828926732) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828926760) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828926765) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828926802) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828926828) |

- **extra-a-test-npu**: TIMINGS 汇总显示仅 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 为 passed:false（耗时16s），其余用例均通过，随后进程以 exit code 255 结束；日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828555302







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52887624785/job/163828555405) |


## [Run #52886514597](https://github.com/sgl-project/sglang/actions/runs/52886514597)
- **分支**: `ywj/upstream_sail_megamoe`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52886514597

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810623686) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该用例的失败输出以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810623686

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810636356) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810988624) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810988636) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810988646) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810988653) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810988668) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886514597/job/163810988697) |


## [Run #52886439396](https://github.com/sgl-project/sglang/actions/runs/52886439396)
- **分支**: `oss-sync-a25ecd54e9`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52886439396

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52886439396/job/163727924480) |

- **extra-a-test-npu**: TIMINGS 汇总显示仅 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 为 passed:false（耗时13s），其余用例均通过，随后进程以 exit code 255 结束；日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52886439396/job/163727924480

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886439396/job/163727924434) |
| sgl-router-build-aarch64 / Build sgl-router | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886439396/job/163728026088) |


## [Run #52886423293](https://github.com/sgl-project/sglang/actions/runs/52886423293)
- **分支**: `dark/jit-cleanup-gemm-quant-moe-lora`
- **总耗时**: 7.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52886423293

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163727870929) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163728346945) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163728346958) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163728346972) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163728346989) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163729591604) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163729591631) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 10s），其余用例均通过；随后进程以 exit code 255 退出。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163727870929







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163727887008) |
| sgl-router-build-aarch64 / Build sgl-router | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886423293/job/163727956280) |


## [Run #52886418472](https://github.com/sgl-project/sglang/actions/runs/52886418472)
- **分支**: `dark/jit-cleanup-deepseek-v4`
- **总耗时**: 8.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52886418472

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163727877562) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163728312377) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163728312418) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163728312441) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163728312442) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163730530728) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163730530878) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 6s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束，日志省略部分未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163727877562







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163727877510) |
| sgl-router-build-aarch64 / Build sgl-router | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886418472/job/163727989194) |


## [Run #52886413956](https://github.com/sgl-project/sglang/actions/runs/52886413956)
- **分支**: `dark/jit-cleanup-hopper-sm90`
- **总耗时**: 9.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52886413956

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163727857477) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163728282201) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163728282213) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163728282270) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163728282303) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163730477729) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163730477791) |

- **extra-a-test-npu**: TIMINGS 汇总显示仅 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 为 passed:false（耗时13s），其余用例均通过；日志省略了该用例的具体 Traceback，需查看该测试的失败输出定位原因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163727857477







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163727857498) |
| sgl-router-build-aarch64 / Build sgl-router | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886413956/job/163727959693) |


## [Run #52886407299](https://github.com/sgl-project/sglang/actions/runs/52886407299)
- **分支**: `dark/jit-cleanup-sm120-sm107`
- **总耗时**: 8.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52886407299

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163727817225) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163728221467) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163728221562) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163728221614) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163728221692) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163730332983) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163730333009) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163727817225







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163727817246) |
| sgl-router-build-aarch64 / Build sgl-router | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886407299/job/163727915263) |


## [Run #52886403376](https://github.com/sgl-project/sglang/actions/runs/52886403376)
- **分支**: `dark/litetopk-fp8-fallback`
- **总耗时**: 8.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52886403376

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163727811266) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163728222979) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163728222995) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163728222996) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163728223001) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163730407545) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163730407560) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163727811266







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163727811190) |
| sgl-router-build-aarch64 / Build sgl-router | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52886403376/job/163727915181) |


## [Run #52885996477](https://github.com/sgl-project/sglang/actions/runs/52885996477)
- **分支**: `feat/mlu-dsa-spec-decode`
- **总耗时**: 10.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52885996477

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726430739) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726846590) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726846629) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726846651) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726846742) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726846757) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726847045) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 6s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726430739







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52885996477/job/163726430778) |


## [Run #52885522079](https://github.com/sgl-project/sglang/actions/runs/52885522079)
- **分支**: `dhiraj113/qsa-flashinfer-sparse-decode`
- **总耗时**: 7.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52885522079

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52885522079/job/163725247274) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885522079/job/163725637478) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885522079/job/163725637498) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 13s），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52885522079/job/163725247274



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52885522079/job/163725277618) |


## [Run #52885405167](https://github.com/sgl-project/sglang/actions/runs/52885405167)
- **分支**: `bump-flashinfer-0.7.8.post1`
- **总耗时**: 15.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52885405167

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724434449) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724807631) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724807675) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724807692) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724807715) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724807719) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724807728) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束，日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724434449







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52885405167/job/163724436126) |


## [Run #52885342925](https://github.com/sgl-project/sglang/actions/runs/52885342925)
- **分支**: `lsyin/batch-l2-spec-slot-state`
- **总耗时**: 7.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52885342925

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724203617) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724659523) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724659543) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724659548) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724659569) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724659577) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724659778) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 14s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724203617







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52885342925/job/163724234580) |


## [Run #52883977519](https://github.com/sgl-project/sglang/actions/runs/52883977519)
- **分支**: `fix/dsv41-thinking-parts`
- **总耗时**: 7.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52883977519

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52883977519/job/163720007340) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883977519/job/163720458940) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883977519/job/163720458958) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 6s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52883977519/job/163720007340



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52883977519/job/163720056279) |


## [Run #52883619388](https://github.com/sgl-project/sglang/actions/runs/52883619388)
- **分支**: `dsv4.1_api`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52883619388

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719020762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719438111) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719438143) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719438173) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719438183) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719438220) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719438379) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 6s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719020762







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52883619388/job/163719020781) |


## [Run #52883539752](https://github.com/sgl-project/sglang/actions/runs/52883539752)
- **分支**: `glm52-page-row-hicache`
- **总耗时**: 6.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52883539752

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163718965175) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163719328740) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163719328755) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163719328787) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163719328788) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163719328818) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163719328835) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 14s），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略部分未给出具体 Traceback，需查看该用例的详细报错输出以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163718965175







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52883539752/job/163718965209) |


## [Run #52883197082](https://github.com/sgl-project/sglang/actions/runs/52883197082)
- **分支**: `um-pd/decode-budget`
- **总耗时**: 11.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52883197082

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717455756) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717824114) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717824166) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717824189) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717824222) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717824248) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717824311) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 14s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束。日志未包含具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717455756







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52883197082/job/163717455792) |


## [Run #52882699586](https://github.com/sgl-project/sglang/actions/runs/52882699586)
- **分支**: `codex/dsv41-target-metadata`
- **总耗时**: 22.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52882699586

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752368424) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767548) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767588) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767618) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767626) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767639) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767675) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767783) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752767842) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 13s），其余 NPU 用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752368424









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52882699586/job/163752368411) |


## [Run #52882661133](https://github.com/sgl-project/sglang/actions/runs/52882661133)
- **分支**: `jimmy/iris-no-revert`
- **总耗时**: 18.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52882661133

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715260619) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715685539) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715685548) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715685554) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715685585) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715685594) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715685618) |

- **extra-a-test-npu**: TIMINGS 显示仅 test_npu_ascend_hybrid_linear_attn.py 为 passed:false（耗时10s），其余 NPU 用例均通过，进程以 exit code 255 结束，属该用例自身执行失败。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715260619







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52882661133/job/163715260618) |


## [Run #52882646748](https://github.com/sgl-project/sglang/actions/runs/52882646748)
- **分支**: `jimmy/iris-c1-pr4-pd-token-origins`
- **总耗时**: 16.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52882646748

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/52882646748/job/163715142670) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882646748/job/163715486506) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882646748/job/163715486538) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882646748/job/163715486540) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882646748/job/163715486556) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52882646748/job/163715142670





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52882646748/job/163715151089) |


## [Run #52882644463](https://github.com/sgl-project/sglang/actions/runs/52882644463)
- **分支**: `jimmy/iris-c1-pr3b-kv-token-origins`
- **总耗时**: 16.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52882644463

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715119205) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715510189) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715510234) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715510296) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715510316) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715510399) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715510425) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715119205







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52882644463/job/163715119180) |


## [Run #52882642881](https://github.com/sgl-project/sglang/actions/runs/52882642881)
- **分支**: `jimmy/iris-c1-pr2a-residual-capture`
- **总耗时**: 16.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52882642881

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715103945) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715431439) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715431451) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715431496) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715431527) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715431528) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715431599) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715103945







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52882642881/job/163715103871) |


## [Run #52881878403](https://github.com/sgl-project/sglang/actions/runs/52881878403)
- **分支**: `jacob/glm53-flash-moe-router-gemm-hip-v2`
- **总耗时**: 17.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52881878403

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764541141) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764920578) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764920612) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764920624) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764920630) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764920646) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764920737) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 10s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位失败断言或异常。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764541141







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52881878403/job/163764541283) |


## [Run #52881716986](https://github.com/sgl-project/sglang/actions/runs/52881716986)
- **分支**: `feat/dsa-spec-cg-infra`
- **总耗时**: 20.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52881716986

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712047175) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712486269) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712486318) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712486334) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712486337) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712486354) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712486368) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束。日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712047175







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52881716986/job/163712053234) |


## [Run #52880751390](https://github.com/sgl-project/sglang/actions/runs/52880751390)
- **分支**: `pr-eagle-noseed-pd-admit`
- **总耗时**: 25.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52880751390

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52880751390/job/163709312987) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880751390/job/163709862301) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880751390/job/163709862399) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 11s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52880751390/job/163709312987



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52880751390/job/163709313016) |


## [Run #52880244298](https://github.com/sgl-project/sglang/actions/runs/52880244298)
- **分支**: `feat/post-reorder-deepgemm`
- **总耗时**: 30.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52880244298

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707164703) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707633203) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707633208) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707633243) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707633313) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707633321) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707633355) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 11s），其余 NPU 用例均通过，进程最终以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707164703







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52880244298/job/163707183226) |


## [Run #52879573618](https://github.com/sgl-project/sglang/actions/runs/52879573618)
- **分支**: `main`
- **总耗时**: 28.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52879573618

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708142799) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558321) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558345) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558380) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558388) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558390) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558539) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558649) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708558787) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708142799









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52879573618/job/163708152018) |


## [Run #52878693016](https://github.com/sgl-project/sglang/actions/runs/52878693016)
- **分支**: `lsyin/batch-l2-spec-slot-state`
- **总耗时**: 6.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52878693016

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702059790) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702461919) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702461920) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702461947) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702461971) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702462011) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702462126) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 10s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702059790







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878693016/job/163702059799) |


## [Run #52878569175](https://github.com/sgl-project/sglang/actions/runs/52878569175)
- **分支**: `lsyin/model-role-dcp-exec-config`
- **总耗时**: 6.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52878569175

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163701607928) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163702059397) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163702059437) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163702059514) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163702059526) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163702059599) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163702059614) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 10s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163701607928







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878569175/job/163701616692) |


## [Run #52878436324](https://github.com/sgl-project/sglang/actions/runs/52878436324)
- **分支**: `feat/dsa-spec-cg-infra`
- **总耗时**: 19.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52878436324

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701237869) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 14s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701237869

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701237846) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701658622) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701658665) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701658681) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701658684) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701658687) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878436324/job/163701658883) |


## [Run #52878328566](https://github.com/sgl-project/sglang/actions/runs/52878328566)
- **分支**: `refactor/mlu-int8-kv-layout`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52878328566

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163700831395) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163700831395

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163700831479) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163701259643) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163701259677) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163701259725) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163701259758) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163701259778) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52878328566/job/163701259817) |


## [Run #52877881548](https://github.com/sgl-project/sglang/actions/runs/52877881548)
- **分支**: `feat/mlu-dsa-spec-decode`
- **总耗时**: 19.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52877881548

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699383893) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 13s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699383893

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699383849) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699848873) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699848880) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699848910) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699848917) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699848925) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877881548/job/163699849019) |


## [Run #52877783894](https://github.com/sgl-project/sglang/actions/runs/52877783894)
- **分支**: `feat/minimax-m31-mxfp8-npu`
- **总耗时**: 7.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52877783894

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724136682) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513392) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513396) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513410) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513471) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513479) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513482) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513494) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724513519) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 10s），其余 NPU 用例均通过；该用例失败使进程以 exit code 255 结束，需查看该用例的 Traceback 定位具体断言或异常。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724136682









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52877783894/job/163724141527) |


## [Run #52876527170](https://github.com/sgl-project/sglang/actions/runs/52876527170)
- **分支**: `main`
- **总耗时**: 26.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52876527170

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163695971584) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该测试的失败输出以定位根因。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163695971584

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163695971587) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163696445672) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163696445687) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163696445729) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163696445762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163696445789) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52876527170/job/163696445806) |


## [Run #52874771282](https://github.com/sgl-project/sglang/actions/runs/52874771282)
- **分支**: `feat/dsa-spec-cg-infra`
- **总耗时**: 8.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52874771282

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689014311) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689485843) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689485844) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689485882) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689485909) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689485991) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689486006) |

- **extra-a-test-npu**: TIMINGS 显示 test_npu_ascend_hybrid_linear_attn.py passed=false（耗时13s），其余 NPU 用例均通过，随后进程以 exit code 255 结束；日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689014311







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52874771282/job/163689014375) |


## [Run #52872468866](https://github.com/sgl-project/sglang/actions/runs/52872468866)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 17.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52872468866

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681322817) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681887917) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681887955) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163684145040) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163684145114) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 12s），其余 NPU 用例均通过；日志未给出具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681322817





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681347404) |
| sgl-router-build-aarch64 / Build sgl-router | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681449781) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681888006) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52872468866/job/163681888118) |


## [Run #52870562134](https://github.com/sgl-project/sglang/actions/runs/52870562134)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 9.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52870562134

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.7min | 代码错误 | 测试用例访问了 SimpleNamespace 中不存在的属性 disaggregation_decode_enable_local_prefill，导致 AttributeError。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163674967055) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163675439119) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163675439135) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163675439149) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163675439182) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163677889157) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163677889179) |

- **extra-a-test-npu**: test_sparsity_driven_kv_offload_config.py 中 10 个用例有 1 个报错：'types.SimpleNamespace' object has no attribute 'disaggregation_decode_enable_local_prefill'，属于测试配置对象缺少该字段，非环境或超时问题。
  - 失败用例: sparsity_driven_kv_offload_config.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163674967055







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163674967142) |
| sgl-router-build-aarch64 / Build sgl-router | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52870562134/job/163675076661) |


## [Run #52866473728](https://github.com/sgl-project/sglang/actions/runs/52866473728)
- **分支**: `k31/S3-verify-metadata-staging`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52866473728

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | NPU 单元测试 test_npu_ascend_hybrid_linear_attn.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661171152) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_hybrid_linear_attn.py 的 passed 为 false（耗时 11s），其余 NPU 用例均通过；进程以 exit code 255 结束，需查看该用例的 Traceback 定位具体断言或异常。
  - 失败用例: npu_ascend_hybrid_linear_attn.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661171152

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661171111) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661738369) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661738411) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661738438) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661738439) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661738447) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52866473728/job/163661738480) |


## [Run #52270080262](https://github.com/sgl-project/sglang/actions/runs/52270080262)
- **分支**: `pr/inkling2-unified-attention`
- **总耗时**: 18.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52270080262

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.7min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901288290) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901288290

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901297314) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901678366) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901678386) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901678406) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901678439) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901678448) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270080262/job/163901678501) |


## [Run #52270061679](https://github.com/sgl-project/sglang/actions/runs/52270061679)
- **分支**: `pr/inkling2-sp-prefill`
- **总耗时**: 21.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52270061679

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | NPU attention 单元测试 test_npu_ascend_backend.py 执行失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902002841) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902002841

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902002836) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902492049) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902492066) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902492088) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902492110) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902492116) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52270061679/job/163902492173) |


## [Run #52268707843](https://github.com/sgl-project/sglang/actions/runs/52268707843)
- **分支**: `perf/qwen35-rocm-gdn-decode-tuning`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52268707843

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | NPU attention 单元测试 test_npu_ascend_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915467161) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认是断言失败还是 setUpClass 阶段 server 启动异常。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915467161

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915467202) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915909575) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915909580) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915909590) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915909612) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915909634) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268707843/job/163915909665) |


## [Run #52268584362](https://github.com/sgl-project/sglang/actions/runs/52268584362)
- **分支**: `fix/bench-image-token-id-from-config`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52268584362

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | NPU 单元测试 test_npu_ascend_backend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52268584362/job/163905346461) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情（可能为 setUpClass 阶段 server 启动失败或断言错误）。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52268584362/job/163905346461

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52268584362/job/163905346468) |


---
*Auto-generated by ci_monitor.py*