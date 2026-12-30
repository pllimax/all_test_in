# NPU CI 执行监控（2026-12-30）
**生成时间**: 2026-12-31 07:20
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-30 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 166

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1188 个 | 失败 125 个 | 成功 Job 平均耗时 11.6min
- **Run 执行情况**: 成功 144 个 | 失败 22 个 | 成功 Run 平均耗时 40.2min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 48.9min | #52664327355 | [job link](https://github.com/sgl-project/sglang/actions/runs/52664327355/job/162980772997) |
| multimodal-gen-test-4-npu-a3 (0) | 43.7min | #52586810105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52586810105/job/162769669083) |
| multimodal-gen-test-4-npu-a3 (1) | 38.5min | #52586810105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52586810105/job/162769669226) |
| multimodal-gen-test-1-npu-a3 (1) | 38.0min | #52586810105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52586810105/job/162769669184) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.2min | #52752361289 | [job link](https://github.com/sgl-project/sglang/actions/runs/52752361289/job/163273205839) |
| multimodal-gen-test-1-npu-a3 (0) | 36.0min | #52586810105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52586810105/job/162769669177) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.7min | #52671129816 | [job link](https://github.com/sgl-project/sglang/actions/runs/52671129816/job/163004598655) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.7min | #52586810105 | [job link](https://github.com/sgl-project/sglang/actions/runs/52586810105/job/162767430896) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.6min | #52673351373 | [job link](https://github.com/sgl-project/sglang/actions/runs/52673351373/job/163011302969) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.1min | #52602715206 | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700200) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (1) | 45.3min | #52610747815 | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616109) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 36.0min | #52744977920 | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592482) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 22.5min | #52767168547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523084) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.4min | #52767168547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523276) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.3min | #52767168547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523371) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 22.2min | #52767168547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523455) |
| multimodal-gen-test-4-npu-a3 (1) | 18.8min | #52744977920 | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250662893) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 17.5min | #52767168547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397327) |
| multimodal-gen-test-1-npu-a3 (0) | 17.3min | #52767168547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396723) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 17.3min | #52767168547 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397416) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 134 | 114 | 1 | 6 | 13 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467418) |
| extra-a-test-npu | 166 | 157 | 6 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163244475828)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163160728683)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164140331)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119001001)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079175870) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 124 | 102 | 0 | 5 | 17 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 124 | 102 | 0 | 5 | 17 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 122 | 102 | 0 | 5 | 15 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 135 | 114 | 0 | 5 | 16 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 122 | 100 | 0 | 5 | 17 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 32 | 22 | 0 | 4 | 6 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 32 | 21 | 0 | 4 | 7 | - |
| multimodal-gen-test-4-npu-a3 (1) | 29 | 21 | 2 | 0 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616109)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408479) |
| multimodal-gen-test-1-npu-a3 (0) | 17 | 13 | 1 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408530) |
| multimodal-gen-test-1-npu-a3 (1) | 17 | 13 | 1 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408358) |
| multimodal-gen-test-4-npu-a3 (0) | 29 | 23 | 1 | 0 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408380) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 28 | 23 | 1 | 0 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409265) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 29 | 23 | 1 | 0 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409689) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `moe_runner_ascend.py` | 22 | 20 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163160728683)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163132875517) |
| `npu_eplb.py` | 25 | 24 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079175870) |
| `npu_dsa_indexer_mixins.py` | 24 | 23 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163244475828) |
| `ascend_ops.py` | 23 | 22 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164140331) |
| `dspark_npu_graph_folding.py` | 20 | 19 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119001001) |
| `npu_pd_disaggregation.py` | 8 | 7 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467418) |
| `minimax_h3_t2va_2npu` | 3 | 2 | 1 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616109) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #52610747815<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 52.4min | 1 | multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52610747815) |
| #52744977920<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 46.4min | 2 | extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52744977920) |
| #52602715206<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 37.1min | 6 | multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52602715206) |
| #52767168547<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 25.2min | 10 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52767168547) |
| #52560844069<br>[#61073 [Perf] multimodal/cache: Generalize image preprocess caching across VLM processors](https://github.com/sgl-project/sglang/pull/61073) | `mick/mm-preprocess-cache-generic` | 21.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52560844069) |
| #52733442783<br>[#62831 [Feat] multimodal: Enable multi-turn video preprocess caching via MediaArtifactCacheMixin](https://github.com/sgl-project/sglang/pull/62831) | `mick/vlm-video-preprocess-cache` | 21.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52733442783) |
| #52689455214<br>[#62626 [Feat] [AMD] kernel_plugins: Select a model forward backend on ROCm](https://github.com/sgl-project/sglang/pull/62626) | `kevin/amd-forward-53207` | 21.3min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52689455214) |
| #52705020565<br>[#59425 [Feat] [XPU] deepseek-v4.1: Enable DeepSeek-V4.1 XPU serving](https://github.com/sgl-project/sglang/pull/59425) | `dsv4.1_api` | 20.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52705020565) |
| #52686766739<br>[#62650 [Feat] pd: Support out-of-tree KV transfer backends through SRT plugins](https://github.com/sgl-project/sglang/pull/62650) | `feat/oot-pd-transfer-backends` | 16.1min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52686766739) |
| #52743044249<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 13.4min | 10 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52743044249) |
| #52687851554<br>[#62626 [Feat] [AMD] kernel_plugins: Select a model forward backend on ROCm](https://github.com/sgl-project/sglang/pull/62626) | `kevin/amd-forward-53207` | 13.2min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52687851554) |
| #52685761296<br>[#62626 [Feat] [AMD] kernel_plugins: Select a model forward backend on ROCm](https://github.com/sgl-project/sglang/pull/62626) | `kevin/amd-forward-53207` | 12.8min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52685761296) |
| #52766974937<br>[#62409 [Refactor] cleanup: Fix ROCm arch-gate leaks, remove dead code and hot-path double checks, and deduplicate tests](https://github.com/sgl-project/sglang/pull/62409) | `bbuf/cleanup-codebase-gates-dead-code-and-tests` | 10.1min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52766974937) |
| #52743902527<br>[#61282 [Perf] [NPU] dsa: Stream q_b/w_kc for token-sharded long-context prefill](https://github.com/sgl-project/sglang/pull/61282) | `token_shard_qb_wkc` | 9.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52743902527) |
| #52675836693 | `feat/npu-glm52-w4a8-pp2-cp-megamoe-eplb` | 7.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52675836693) |
| #52601675629<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 6.4min | 8 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52601675629) |
| #52523680908<br>[#62455 [Feat] [Ascend] MiniMax-M3: Enable official MXFP8 weights on A5](https://github.com/sgl-project/sglang/pull/62455) | `WangX/minimax-m3-npu-pr1` | 6.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52523680908) |
| #52718766913<br>[#62455 [Feat] [Ascend] MiniMax-M3: Enable official MXFP8 weights on A5](https://github.com/sgl-project/sglang/pull/62455) | `WangX/minimax-m3-npu-pr1` | 6.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52718766913) |
| #52714529043<br>[#63084 [Fix] [Ascend] eplb: Support dynamic EPLB with PP and arch22 MegaMoE](https://github.com/sgl-project/sglang/pull/63084) | `feat/npu-glm52-w4a8-pp2-cp-megamoe-eplb` | 5.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/52714529043) |
| #52748575282<br>[#57043 [Fix] parser: Recover template-opened skipped-think answers on natural EOS](https://github.com/sgl-project/sglang/pull/57043) | `fix/glm45-eos-skipped-think` | 5.5min | 5 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52748575282) |
| #52742293987<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 5.3min | 5 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52742293987) |
| #52766357720<br>[#62576 [Perf] [NPU] diffusion: Optimize MAGI-2 on Ascend 950](https://github.com/sgl-project/sglang/pull/62576) | `feat/magi2-ascend-day1` | 5.1min | 6 | extra-a-test-npu, extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/52766357720) |

---


## [Run #52767168547](https://github.com/sgl-project/sglang/actions/runs/52767168547)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 25.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52767168547

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 22.5min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523084) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.4min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523276) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.3min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523371) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 22.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523455) |
| multimodal-gen-test-4-npu-a3 (0) | 17.1min | 其他 | 多模态生成测试失败，上传了 diffusion-failures-npu-2 失败产物，但日志中未显示具体错误堆栈。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396548) |
| multimodal-gen-test-1-npu-a3 (1) | 17.2min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396609) |
| multimodal-gen-test-4-npu-a3 (1) | 17.1min | 环境问题 | multimodal-gen 测试失败并上传了 diffusion-failures 产物，日志中未见具体报错，疑似 setUpClass 阶段 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396618) |
| multimodal-gen-test-1-npu-a3 (0) | 17.3min | 其他 | 多模态生成测试失败，失败用例产物已上传，但日志未显示具体错误堆栈 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396723) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 17.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397327) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 17.3min | 其他 | 日志被截断，未见真实错误信息，仅显示产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397416) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/RuntimeError 及退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523084

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物和 post job cleanup，均成功；中间省略段才含实际测试输出，无法定位退出码 5 的具体 Traceback，需查看完整日志或产物 zip。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523276

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段应含真正失败点（如退出码 5 对应的 unittest errors / server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523371

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均正常；中间省略段可能含退出码 5 的 unittest errors（如 setUpClass 阶段 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523455

- **multimodal-gen-test-4-npu-a3 (0)**: 作业运行约17分钟后失败，上传了 diffusion-failures-npu-2-part0-1.zip（2个文件），说明测试用例执行失败；但日志省略部分未包含 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看失败产物或完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396548

- **multimodal-gen-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-1-part1-1.zip）和 post job cleanup，均正常；中间省略段才含真实失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 errors 详情。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396609

- **multimodal-gen-test-4-npu-a3 (1)**: 作业最终上传了 diffusion-failures-npu-2-part1-1.zip 失败产物，说明用例执行阶段出现失败；日志省略部分未显示 Traceback，结合退出码 5 推断为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题，需查看失败产物确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396618

- **multimodal-gen-test-1-npu-a3 (0)**: 作业运行约17分钟后失败，上传了 diffusion-failures-npu-1-part0-1.zip（2个文件），但省略的日志中未见 Traceback/RuntimeError，无法定位具体原因，需查看失败产物或完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326396723

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均正常；中间省略段含真实失败原因，需查看完整日志或 artifact 中的测试日志确认（如 setUpClass 启动 server 失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397327

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 可见日志只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略部分未包含 Traceback/RuntimeError，无法判断是性能回归、环境问题还是代码错误，需查看完整日志或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397416

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163322933071) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163322933239) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523190) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523203) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523302) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163323523383) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397310) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397407) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52767168547/job/163326397514) |


## [Run #52766974937](https://github.com/sgl-project/sglang/actions/runs/52766974937)
- **分支**: `bbuf/cleanup-codebase-gates-dead-code-and-tests`
- **总耗时**: 10.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52766974937

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013247) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.7min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013259) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.2min | 其他 | 日志被截断，未见具体错误，仅显示测试日志已上传且作业清理完成，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013303) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | 环境问题 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息，无法定位具体原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013309) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.6min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013335) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013336) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013247

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段应含实际失败原因（如退出码 5 对应的 unittest errors / server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013259

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、artifact 上传和 post-job 清理，缺少 unittest 报错/Traceback 或退出码信息，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013303

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；失败点位于省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 启动失败信息。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013309

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略段应含实际失败信息（如退出码5对应的 unittest errors / setUpClass 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013335

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163323013336

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163322077041) |
| Recommend tests from coverage | 1.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52766974937/job/163322077213) |


## [Run #52766357720](https://github.com/sgl-project/sglang/actions/runs/52766357720)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 5.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52766357720

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 其他 | 作业在测试执行过程中被外部取消，非测试用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320045446) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 3.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625089) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625119) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 runner 执行异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625170) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625391) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.4min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常结束，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625400) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似测试进程未正常启动或提前退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625559) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320626616) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320639319) |

- **extra-a-test-npu**: 日志显示 test_dspark_npu_graph_overlap.py 前3个用例已 PASSED，随后出现 'The operation was canceled.'，作业被取消并清理孤儿进程，无 Traceback 或断言失败，属外部取消/超时中断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320045446


- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未正常执行或提前退出，疑似 runner/容器环境异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625119

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示未找到 /tmp/test-logs/*.log，测试脚本未产生任何日志，作业在 k8s 执行步骤后直接进入清理，无 Traceback 或退出码信息，疑似 NPU 环境/runner 异常导致测试未真正运行。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625170

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未实际运行或日志目录未挂载，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625391

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即退出；结合退出码5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625400

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未产生日志，作业随即进入清理阶段；未见 Traceback 或 RuntimeError，推测为 NPU 环境/容器内测试进程启动失败或提前终止，需查看被省略的中间日志确认退出码与真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320625559



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52766357720/job/163320045422) |


## [Run #52748575282](https://github.com/sgl-project/sglang/actions/runs/52748575282)
- **分支**: `fix/glm45-eos-skipped-think`
- **总耗时**: 5.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52748575282

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 其他 | 作业在测试执行中途被外部取消（The operation was canceled），非用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163259830215) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 环境问题 | 作业在测试脚本执行前即结束，未生成任何测试日志，疑似 runner/容器环境异常导致测试未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417472) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 NPU 环境或 runner 异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417542) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 环境问题 | 自托管 runner 的自定义容器实现执行失败，jobPod 未创建，测试未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417548) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 环境问题 | 日志仅显示 runner 准备与代码检出阶段，未出现测试执行或错误信息，作业在清理孤儿进程后结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417646) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417878) |

- **extra-a-test-npu**: 日志显示 test_dspark_npu_graph_overlap.py 前3个用例均 PASSED，随后出现 ##[error]The operation was canceled，作业被取消并进入清理阶段，无 Traceback 或断言失败，属外部取消/超时中断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163259830215

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中仅有 runner 初始化、action 下载与 git 清理，随后提示 /tmp/test-logs/*.log 未找到并直接进入 post job cleanup，未见任何测试执行或 Traceback，说明测试阶段未真正运行，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417472

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 执行后直接进入清理阶段，说明测试脚本未真正运行，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417542

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志报错“Executing the custom container implementation failed”及“jobPod must be set - ensure prepareJob completed successfully”，说明 k8s runner 准备 Pod 阶段失败，属基础设施/环境问题，非用例代码问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417548

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志止于 checkout 与 k8s index.js 执行，无 Traceback/RuntimeError，也无退出码 5 的 unittest 输出；失败原因需查看被省略的中间日志（如 server 启动或 OOM）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163260417646


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52748575282/job/163259829957) |


## [Run #52744977920](https://github.com/sgl-project/sglang/actions/runs/52744977920)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 46.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52744977920

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 36.0min | 环境问题 | 自托管 runner 的容器实现执行失败，jobPod 未成功创建，导致作业中止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592482) |
| multimodal-gen-test-4-npu-a3 (1) | 18.8min | 其他 | 日志被截断，未包含实际失败错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250662893) |

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 日志显示 'Executing the custom container implementation failed' 及 'jobPod must be set - ensure prepareJob completed successfully'，说明 k8s runner 准备 Pod 阶段失败，属基础设施/环境问题，非用例代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592482

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-1.zip）和 post job 清理，均成功；中间省略部分才含真实错误，无法据此判定失败原因，需查看完整日志中的 Traceback/RuntimeError。
  链接: https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250662893

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248072605) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248082305) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592357) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 23.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592365) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 26.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592383) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592448) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592452) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592507) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163248592516) |
| multimodal-gen-test-4-npu-a3 (0) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663000) |
| multimodal-gen-test-1-npu-a3 (1) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663082) |
| multimodal-gen-test-1-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663147) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663761) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663778) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663813) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663835) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52744977920/job/163250663861) |


## [Run #52743902527](https://github.com/sgl-project/sglang/actions/runs/52743902527)
- **分支**: `token_shard_qb_wkc`
- **总耗时**: 9.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52743902527

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU 单元测试 test_npu_dsa_indexer_mixins.py 执行失败（exit code 1） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163244475828) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245027650) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245027726) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245027814) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245027889) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245027913) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245027958) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245028002) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163245028044) |

- **extra-a-test-npu**: extra-a-test-npu 作业中，test/registered/unit/npu/test_npu_dsa_indexer_mixins.py 运行失败（passed:false，耗时5秒），其余 NPU 单测均通过，最终进程以退出码255结束。日志未显示具体 Traceback，需查看该用例详细输出定位。
  - 失败用例: npu_dsa_indexer_mixins.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163244475828









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52743902527/job/163244479774) |


## [Run #52743044249](https://github.com/sgl-project/sglang/actions/runs/52743044249)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 13.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52743044249

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.4min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762001) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 10.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762073) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762114) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762154) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762171) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.5min | 其他 | 日志被截断，缺少实际失败错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762207) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | 其他 | 日志被截断，未见真实错误，仅显示测试日志 artifact 上传成功与清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762233) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.4min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762265) |
| multimodal-gen-test-1-npu-a3 (1) | 1.7min | 环境问题 | 作业未产生任何测试失败产物，diffusion-failures 目录不存在，疑似测试未实际执行或提前退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244186474) |
| multimodal-gen-test-4-npu-a3 (0) | 6.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244186493) |
| multimodal-gen-test-4-npu-a3 (1) | 6.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244186549) |
| multimodal-gen-test-1-npu-a3 (0) | 1.4min | 环境问题 | 自托管 runner 的自定义容器实现执行失败，jobPod 未设置，作业在准备阶段即中止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244186622) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 6.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244187079) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 6.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244187085) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 6.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244187115) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 4.2min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244187129) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 6.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244187142) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762001


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762114

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；中间省略段才含真正失败点，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762154

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为正常步骤（下载 action、上传 selected-test-logs artifact、post job cleanup），无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的中间日志定位真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762171

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略部分才含测试执行与报错，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 阶段错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762207

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传（19938 字节）及 post job 清理，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段或下载 selected-test-logs artifact 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762233

- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 可见部分均为 runner 初始化、artifact 上传和 post job 清理，均成功；失败原因位于被省略的中间日志（如 setUpClass 启动 server 报错），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241762265

- **multimodal-gen-test-1-npu-a3 (1)**: 日志中无 Traceback/RuntimeError，仅见 upload-artifact 提示 'No files were found with the provided path: diffusion-failures/'，随后直接进入 post job cleanup，说明测试步骤未产出失败用例目录，可能用例未运行或环境准备阶段异常退出。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244186474



- **multimodal-gen-test-1-npu-a3 (0)**: 日志显示 'Executing the custom container implementation failed' 及 'jobPod must be set - ensure prepareJob completed successfully'，说明 k8s runner 的 prepareJob 未成功创建 Pod，属 runner/容器环境问题，非用例代码问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244186622




- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与清理，未见 Traceback/RuntimeError 或退出码 5 的用例报错，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163244187129


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241256885) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52743044249/job/163241261404) |


## [Run #52742293987](https://github.com/sgl-project/sglang/actions/runs/52742293987)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 5.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52742293987

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 其他 | 作业在测试执行中途被外部取消（The operation was canceled），非用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163238569947) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 3.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098106) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.8min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，未上传任何日志产物。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098178) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.8min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似 NPU 环境或容器内测试进程异常退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098192) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098201) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 3.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098236) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.7min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098239) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098242) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.3min | 环境问题 | 自托管 runner 的自定义容器实现执行失败，jobPod 未创建成功，导致作业在准备阶段即中止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098244) |

- **extra-a-test-npu**: 日志显示 test_dspark_npu_graph_overlap.py 前3个用例均 PASSED，随后出现 ##[error]The operation was canceled，作业被取消并清理孤儿进程，无 Traceback/RuntimeError，属外部取消而非代码或环境错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163238569947


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传，说明测试脚本未正常产出日志（可能 setUpClass 阶段 server 启动失败或进程被终止），需查看更早的省略日志确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098178

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未正常执行或容器内进程被提前终止（如 OOM/SIGKILL），属环境/基础设施问题，非用例收集问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098192



- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中未见任何测试执行或 Traceback，仅提示 /tmp/test-logs/*.log 未找到，随后直接进入 post job cleanup，说明测试脚本未产出日志，可能为 runner 或容器环境问题，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098239


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志报错 'Executing the custom container implementation failed' 及 'jobPod must be set - ensure prepareJob completed successfully'，说明 k8s runner 未能成功创建作业 Pod，属于 runner/容器环境问题，非测试代码或性能问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163239098244

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52742293987/job/163238606214) |


## [Run #52733442783](https://github.com/sgl-project/sglang/actions/runs/52733442783)
- **分支**: `mick/vlm-video-preprocess-cache`
- **总耗时**: 21.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52733442783

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52733442783/job/163209334342) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52733442783/job/163208798344) |
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52733442783/job/163208798373) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52733442783/job/163209334225) |


## [Run #52718766913](https://github.com/sgl-project/sglang/actions/runs/52718766913)
- **分支**: `WangX/minimax-m3-npu-pr1`
- **总耗时**: 6.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52718766913

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_moe_runner_ascend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163160728683) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377561) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377602) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377608) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377655) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377674) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377772) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377780) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163161377873) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/moe/test_moe_runner_ascend.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: moe_runner_ascend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163160728683









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52718766913/job/163160767684) |


## [Run #52714529043](https://github.com/sgl-project/sglang/actions/runs/52714529043)
- **分支**: `feat/npu-glm52-w4a8-pp2-cp-megamoe-eplb`
- **总耗时**: 5.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52714529043

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_ascend_ops.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164140331) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742029) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742146) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742154) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742209) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742225) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742249) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742355) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164742415) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/moe/test_ascend_ops.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位断言或异常。
  - 失败用例: ascend_ops.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164140331









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52714529043/job/163164140260) |


## [Run #52705020565](https://github.com/sgl-project/sglang/actions/runs/52705020565)
- **分支**: `dsv4.1_api`
- **总耗时**: 20.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52705020565

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | NPU 图折叠测试 test_dspark_npu_graph_folding.py 失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119001001) |

- **extra-a-test-npu**: TIMINGS 显示仅 test/registered/unit/npu/graph_runner/test_dspark_npu_graph_folding.py 为 passed:false（耗时5s），其余 NPU 用例均通过，随后进程以 exit code 255 退出；日志省略部分未给出具体 Traceback，需查看该用例的失败输出定位。
  - 失败用例: dspark_npu_graph_folding.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119001001

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119000913) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119502527) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119502534) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119502544) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119502580) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119502633) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52705020565/job/163119503049) |


## [Run #52689455214](https://github.com/sgl-project/sglang/actions/runs/52689455214)
- **分支**: `kevin/amd-forward-53207`
- **总耗时**: 21.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52689455214

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.4min | 环境问题 | 日志被截断，未见真实错误，仅见 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328864) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 16.0min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328931) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328946) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.3min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328966) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段可能含 Traceback/RuntimeError，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328864

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均正常结束；失败原因位于省略的中间段（如退出码 5 对应的 unittest errors / server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328931

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码等失败证据，无法定位原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328946

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段才含真实失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328966

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163062939883) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163062939946) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328819) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52689455214/job/163063328890) |


## [Run #52687851554](https://github.com/sgl-project/sglang/actions/runs/52687851554)
- **分支**: `kevin/amd-forward-53207`
- **总耗时**: 13.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52687851554

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048693) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.5min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048737) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.8min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048739) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.1min | 其他 | 日志片段仅含作业收尾与产物上传，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048768) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.5min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048803) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.2min | 环境问题 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段正常结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048831) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常；失败原因位于被省略的中间日志（如退出码 5 对应的 unittest errors / setUpClass 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048693

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段应含实际失败点（如退出码 5 与 Traceback），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048737

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未正常执行或容器内测试进程未启动，属环境/执行异常，非用例收集问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048739

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048768

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应的 setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048803

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行段的 Traceback/RuntimeError，无法定位具体失败原因，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163058048831

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163057634633) |
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52687851554/job/163057634647) |


## [Run #52686766739](https://github.com/sgl-project/sglang/actions/runs/52686766739)
- **分支**: `feat/oot-pd-transfer-backends`
- **总耗时**: 16.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52686766739

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251891) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251898) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.9min | 环境问题 | 日志片段未包含实际测试失败信息，仅见 runner 初始化与 artifact 上传，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251943) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.2min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251991) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251891

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传测试日志 artifact 和 post job 清理，均成功；中间省略段才含真正失败原因（如退出码 5 对应的 unittest errors / server 启动失败），需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251898

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志只有 runner 启动、action 下载、artifact 上传和清理，缺少 Traceback/RuntimeError 等真实错误；需查看被省略的测试执行段确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251943

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略部分才含测试执行与退出码 5 的 Traceback，需查看完整日志或 selected-test-logs 产物确认 setUpClass 阶段 server 启动失败原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251991

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163053902071) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163053902092) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251947) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52686766739/job/163054251994) |


## [Run #52685761296](https://github.com/sgl-project/sglang/actions/runs/52685761296)
- **分支**: `kevin/amd-forward-53207`
- **总耗时**: 12.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52685761296

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969188) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969219) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969261) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.0min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969271) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.1min | 其他 | 日志片段未包含实际测试失败信息，仅见 artifact 上传与清理等正常收尾步骤。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969276) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969362) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据；需查看被省略的中间测试执行日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969188

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifacts 上传；中间测试输出被省略，未见 Traceback。结合退出码 5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969219

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常结束；中间省略段才含测试执行与退出码 5 的 Traceback，需补充完整日志（尤其 setUpClass/server 启动报错）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969261

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段才含真正失败点，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969271

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，未出现 Traceback/RuntimeError 或退出码 5 的用例错误，无法定位失败原因，需查看被省略的中间测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969276

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际测试输出，需查看完整日志定位退出码 5 的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050969362

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050606281) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52685761296/job/163050606290) |


## [Run #52675836693](https://github.com/sgl-project/sglang/actions/runs/52675836693)
- **分支**: `feat/npu-glm52-w4a8-pp2-cp-megamoe-eplb`
- **总耗时**: 7.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52675836693

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.9min | 代码错误 | test_npu_eplb.py 单元测试执行失败，退出码 1 | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079175870) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592082) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592092) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592120) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592155) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592164) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592192) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592247) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079592255) |

- **extra-a-test-npu**: extra-a-test-npu 作业中仅 test_npu_eplb.py 失败（exit code 1，耗时5秒），其余9个NPU单测均通过；日志省略了具体 Traceback，需查看该用例详细报错定位。
  - 失败用例: npu_eplb.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079175870









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52675836693/job/163079177698) |


## [Run #52664909045](https://github.com/sgl-project/sglang/actions/runs/52664909045)
- **分支**: `mick/streaming-session-overlap`
- **总耗时**: 33.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52664909045

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 31.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982728889) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982728907) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 31.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982728920) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 31.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982728929) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 31.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982728975) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 31.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982729045) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982290599) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52664909045/job/162982290633) |


## [Run #52659572561](https://github.com/sgl-project/sglang/actions/runs/52659572561)
- **分支**: `feat/glm-loop-kernels`
- **总耗时**: 78.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52659572561

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 76.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162965000792) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 76.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162965000863) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 76.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162965000873) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 76.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162965000904) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 76.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162965000913) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 76.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162965000931) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162964487904) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52659572561/job/162964487982) |


## [Run #52659460432](https://github.com/sgl-project/sglang/actions/runs/52659460432)
- **分支**: `pr/npu-dsa-mxfp4-kv-cache`
- **总耗时**: 10.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52659460432

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048543) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048548) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048558) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048571) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048591) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048606) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048643) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162974048747) |
| multimodal-gen-test-4-npu-a3 (1) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162975773016) |
| multimodal-gen-test-4-npu-a3 (0) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162975773046) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162975773557) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162975773580) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162975773613) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162975773652) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162975773704) |
















### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162973564474) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52659460432/job/162973586845) |


## [Run #52657475825](https://github.com/sgl-project/sglang/actions/runs/52657475825)
- **分支**: `fix/omni-image-understanding`
- **总耗时**: 12.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52657475825

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162958028238) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162958028239) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162958028306) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162958028318) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162958028372) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162958028382) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162957583008) |
| extra-a-test-npu | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52657475825/job/162957583077) |


## [Run #52656953559](https://github.com/sgl-project/sglang/actions/runs/52656953559)
- **分支**: `pr/npu-dsa-mxfp4-kv-cache`
- **总耗时**: 22.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52656953559

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455811) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455838) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455839) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455897) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455899) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455909) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455946) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 20.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162963455955) |
| multimodal-gen-test-4-npu-a3 (1) | 17.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162965259969) |
| multimodal-gen-test-4-npu-a3 (0) | 17.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162965260019) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162965260441) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 17.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162965260467) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 17.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162965260503) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 17.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162965260521) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 17.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162965260553) |
















### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162962923087) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52656953559/job/162962959437) |


## [Run #52654706377](https://github.com/sgl-project/sglang/actions/runs/52654706377)
- **分支**: `fix/eagle-min-p-support`
- **总耗时**: 58.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52654706377

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 56.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958396242) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 56.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958396244) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 56.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958396253) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 56.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958396284) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 56.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958396294) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 56.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958396299) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958037065) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52654706377/job/162958037292) |


## [Run #52610747815](https://github.com/sgl-project/sglang/actions/runs/52610747815)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 52.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52610747815

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 45.3min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616109) |

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-1.zip）和 post job cleanup，缺少 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看被省略的中间日志。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616109

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800368304) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800380654) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913703) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913761) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 27.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913792) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 23.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913818) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913831) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913846) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913937) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162800913977) |
| multimodal-gen-test-1-npu-a3 (1) | 25.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616095) |
| multimodal-gen-test-4-npu-a3 (0) | 25.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616163) |
| multimodal-gen-test-1-npu-a3 (0) | 25.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616286) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803616946) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803617114) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803617176) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803617207) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52610747815/job/162803617251) |


## [Run #52602715206](https://github.com/sgl-project/sglang/actions/runs/52602715206)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 37.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52602715206

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-1-npu-a3 (1) | 3.0min | 环境问题 | 日志中未出现测试用例的实际执行与报错信息，作业在准备/清理阶段结束，且未找到 diffusion-failures 产物。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408358) |
| multimodal-gen-test-4-npu-a3 (0) | 3.9min | 环境问题 | 日志中未见测试执行与真实报错，仅显示未找到 diffusion-failures 目录，作业失败原因无法从可见日志确认。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408380) |
| multimodal-gen-test-4-npu-a3 (1) | 3.9min | 环境问题 | 日志中未出现测试用例执行或失败信息，仅见 artifact 未找到与清理步骤，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408479) |
| multimodal-gen-test-1-npu-a3 (0) | 2.6min | 环境问题 | 作业日志被截断，未见测试执行与真实报错，仅显示未找到 diffusion-failures 目录导致无产物上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408530) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 4.2min | 环境问题 | 作业未产生任何测试日志，测试阶段疑似未执行或提前失败，导致无日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409265) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 2.9min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似测试容器/环境异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409689) |

- **multimodal-gen-test-1-npu-a3 (1)**: 日志仅含 runner 初始化、action 下载、git 清理与 Node 弃用警告，无 Traceback/RuntimeError 或退出码 5 的用例错误；diffusion-failures 目录不存在，说明测试未产出失败产物，疑似环境/runner 侧问题或日志被截断，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408358

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被截断，仅见 runner 初始化、代理配置、弃用警告及 'No files were found with the provided path: diffusion-failures/'，无 Traceback/RuntimeError 等真实错误，无法判定为用例收集问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408380

- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，可见部分只有 runner 初始化、代理配置、DeprecationWarning 和 'No files were found with the provided path: diffusion-failures/'，没有 Traceback/RuntimeError 或退出码 5 的上下文，需查看完整日志确认 server 启动是否失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408479

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中仅有 runner 初始化、代理配置、Node 弃用警告及 'No files were found with the provided path: diffusion-failures/'，缺少用例执行与 Traceback/RuntimeError 等真实错误，无法定位为代码或精度问题，需查看完整日志确认 server 启动是否失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776408530

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 日志中仅见 runner 初始化与清理，未出现测试脚本输出或 Traceback；上传 artifact 时提示 /tmp/test-logs/*.log 不存在，说明测试用例未运行或运行环境/容器启动异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409265

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 日志显示上传 /tmp/test-logs/*.log 时无文件，说明测试脚本未产生日志；作业在 k8s 步骤后直接进入清理，未见 Traceback 或退出码 5 的 unittest 错误，推测为 NPU 测试环境或容器启动异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409689

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773028876) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773030166) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773699990) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 28.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700003) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700024) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700052) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700057) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700087) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700200) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162773700421) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409415) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409522) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52602715206/job/162776409557) |


## [Run #52601675629](https://github.com/sgl-project/sglang/actions/runs/52601675629)
- **分支**: `feat/magi2-ascend-day1`
- **总耗时**: 6.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52601675629

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.2min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 runner 侧异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017623) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.2min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017639) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.3min | 环境问题 | 作业未产生测试日志，测试脚本未实际执行即结束，疑似 runner 环境/容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017652) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 4.3min | 环境问题 | 作业未产生测试日志，疑似测试脚本未执行或提前退出，导致无日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017670) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.2min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017701) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 3.5min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017722) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017769) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.2min | 环境问题 | 作业未生成任何测试日志，测试脚本未实际执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017938) |
| multimodal-gen-test-1-npu-a3 (0) | 0.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162772147273) |
| multimodal-gen-test-4-npu-a3 (0) | 0.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162772147278) |
| multimodal-gen-test-1-npu-a3 (1) | 0.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162772147288) |
| multimodal-gen-test-4-npu-a3 (1) | 0.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162772147519) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162772147953) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 0.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162772147999) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162772148036) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“未找到 /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未产生日志，可能为 runner/容器环境异常或测试进程提前退出，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017623

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中未见 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志，可能 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL）或容器环境异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017639

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无 Traceback 或测试输出，仅提示 /tmp/test-logs/*.log 未找到，随后直接进入 post job cleanup，说明测试阶段未运行或提前退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017652

- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，未见任何 Traceback/RuntimeError，说明测试阶段未生成日志，可能为 runner/容器环境或脚本启动异常，非用例收集问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017670

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即退出；中间省略部分可能含 setUpClass 启动失败或进程被杀，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017701

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未实际运行或提前退出，属环境/runner 问题，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017722

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；中间省略部分未见 Traceback，仅见 Node 弃用警告与清理流程，疑似测试进程未产出日志即失败（可能 server 启动失败或 host OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017769

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何 Traceback 或测试输出，作业在 k8s 执行阶段即结束，疑似 runner/容器环境异常导致测试未运行。
  链接: https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162770017938








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162769421348) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52601675629/job/162769436748) |


## [Run #52560844069](https://github.com/sgl-project/sglang/actions/runs/52560844069)
- **分支**: `mick/mm-preprocess-cache-generic`
- **总耗时**: 21.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52560844069

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467418) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467418

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162627768296) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162627820375) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467323) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467427) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467454) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467474) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52560844069/job/162628467497) |


## [Run #52523680908](https://github.com/sgl-project/sglang/actions/runs/52523680908)
- **分支**: `WangX/minimax-m3-npu-pr1`
- **总耗时**: 6.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/52523680908

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_moe_runner_ascend.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163132875517) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163133334696) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163133334737) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163133334743) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163133334818) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163133334857) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163133334902) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/moe/test_moe_runner_ascend.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位根因。
  - 失败用例: moe_runner_ascend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163132875517







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/52523680908/job/163132880321) |


---
*Auto-generated by ci_monitor.py*