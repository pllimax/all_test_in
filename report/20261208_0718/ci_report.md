# NPU CI 执行监控（2026-12-07）
**生成时间**: 2026-12-08 07:17
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-07 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 175

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1009 个 | 失败 65 个 | 成功 Job 平均耗时 7.7min
- **Run 执行情况**: 成功 148 个 | 失败 27 个 | 成功 Run 平均耗时 16.6min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 42.1min | #47697232188 | [job link](https://github.com/sgl-project/sglang/actions/runs/47697232188/job/146235295137) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.9min | #47698260014 | [job link](https://github.com/sgl-project/sglang/actions/runs/47698260014/job/146238374153) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 31.5min | #47735267708 | [job link](https://github.com/sgl-project/sglang/actions/runs/47735267708/job/146523356249) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.9min | #47735267708 | [job link](https://github.com/sgl-project/sglang/actions/runs/47735267708/job/146520533025) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 23.7min | #47841316364 | [job link](https://github.com/sgl-project/sglang/actions/runs/47841316364/job/146710910868) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 23.1min | #47735267708 | [job link](https://github.com/sgl-project/sglang/actions/runs/47735267708/job/146523356405) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.0min | #47287031708 | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466775) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 22.2min | #47698256454 | [job link](https://github.com/sgl-project/sglang/actions/runs/47698256454/job/146237957143) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.2min | #47760766273 | [job link](https://github.com/sgl-project/sglang/actions/runs/47760766273/job/146434946964) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.2min | #47698260014 | [job link](https://github.com/sgl-project/sglang/actions/runs/47698260014/job/146236628338) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 25.1min | #47832131129 | [job link](https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146688388228) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.8min | #47720183572 | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269785) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.8min | #47775880776 | [job link](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146537983264) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.5min | #47796391984 | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762132) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.5min | #47769109725 | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607440) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.4min | #47787635094 | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394633) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.4min | #47787635094 | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394859) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.5min | #47769109725 | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607568) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.5min | #47728641164 | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074185) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.4min | #47728641164 | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074199) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 112 | 98 | 9 | 2 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436467)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879328)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949533)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582787)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/47772164444/job/146471447175) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 18 | 12 | 1 | 4 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146537983264) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 112 | 103 | 2 | 2 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879410)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349477718) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 110 | 104 | 0 | 2 | 4 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 110 | 100 | 0 | 2 | 8 | - |
| extra-a-test-npu | 174 | 172 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146400851934) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 122 | 111 | 0 | 1 | 10 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 122 | 115 | 0 | 1 | 6 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3 | 2 | 0 | 1 | 0 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 2 | 1 | 0 | 1 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 2 | 1 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `dspark_npu_dispatch.py` | 9 | 4 | 5 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394893)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351450264)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349477718) |
| `test_attend_packed_segments_matches_per_segment_calls` | 4 | 0 | 4 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436467)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949533)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582787) |
| `vision_backend_selection.py` | 10 | 6 | 4 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436467)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949533)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582787) |
| `npu_deepseek_v4_flash_w8a8_8p_gpqa.py` | 1 | 0 | 1 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146537983264) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #47775880776<br>[#53273 [Perf] [NPU] deepseek-v4.1: Use CANN MhcPost on non-arch35 NPUs](https://github.com/sgl-project/sglang/pull/53273) | `codex/dsv41-a3-cann-mhc-post` | 170.2min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47775880776) |
| #47832131129<br>[#52616 [Perf] [NPU] dcp: packed rank-major KV read, gather prime, and chunked context gathers](https://github.com/sgl-project/sglang/pull/52616) | `npu-dcp-token-shard-kv-gather` | 31.8min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47832131129) |
| #47734411762<br>[#47271 [Feat] Mistral-Large-4: add model support](https://github.com/sgl-project/sglang/pull/47271) | `new-model-support` | 25.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47734411762) |
| #47287031708<br>[#53474 [Perf] [NPU] dsv4.1: Fuse clipped INT8 MoE activation on A3- #20](https://github.com/sgl-project/sglang/pull/53474) | `swiglu-zpq` | 25.2min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47287031708) |
| #47778169473<br>[#53081 [Feat] WeightCache: Define the weight snapshot protocol, schema, and config](https://github.com/sgl-project/sglang/pull/53081) | `weight-snapshot/protocol-schema-config` | 24.2min | 4 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47778169473) |
| #47840524225<br>[#55725 [Refactor] kimi-k3: Run multi-segment vision SDPA through sdpa_packed_segments](https://github.com/sgl-project/sglang/pull/55725) | `vit-kimi-segment-sdpa` | 21.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47840524225) |
| #47733807729<br>[#54424 [Chore] deepseek: Bump sgl-deepseek-recipe to 0.2.3](https://github.com/sgl-project/sglang/pull/54424) | `feat/bump-deepseek-recipe-023` | 20.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47733807729) |
| #47838624953<br>[#55910 [Fix] parser: Detect guarded thinking defaults in chat templates](https://github.com/sgl-project/sglang/pull/55910) | `fix/template-detection-is-not-defined-default` | 20.4min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47838624953) |
| #47802901614<br>[#55725 [Refactor] kimi-k3: Run multi-segment vision SDPA through sdpa_packed_segments](https://github.com/sgl-project/sglang/pull/55725) | `vit-kimi-segment-sdpa` | 19.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47802901614) |
| #47803028375<br>[#52616 [Perf] [NPU] dcp: packed rank-major KV read, gather prime, and chunked context gathers](https://github.com/sgl-project/sglang/pull/52616) | `npu-dcp-token-shard-kv-gather` | 18.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47803028375) |
| #47734715551<br>[#53081 [Feat] WeightCache: Define the weight snapshot protocol, schema, and config](https://github.com/sgl-project/sglang/pull/53081) | `weight-snapshot/protocol-schema-config` | 18.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47734715551) |
| #47720183572<br>[#46813 [Perf] glm: Gather CP MoE inputs as one packed FP8 payload](https://github.com/sgl-project/sglang/pull/46813) | `cp-moe-fp8-transport` | 17.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47720183572) |
| #47732802414<br>[#55847 [Refactor] aiter: Decide whether AITER is on in one use_aiter() helper](https://github.com/sgl-project/sglang/pull/55847) | `lsyin/backend-pr03` | 17.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47732802414) |
| #47772199908<br>[#55725 [Refactor] kimi-k3: Run multi-segment vision SDPA through sdpa_packed_segments](https://github.com/sgl-project/sglang/pull/55725) | `vit-kimi-segment-sdpa` | 17.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47772199908) |
| #47733755590<br>[#51060 [Perf] hicache: park a finished request's tracking slot instead of waiting on its host-only checkpoint copy](https://github.com/sgl-project/sglang/pull/51060) | `split50156/mamba-park-tracking-slot` | 16.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47733755590) |
| #47796391984<br>[#50958 [Perf] disagg: Send each PP prefill stage's last KV chunk when its forward ends](https://github.com/sgl-project/sglang/pull/50958) | `main-pp-early-last-chunk-send` | 14.0min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47796391984) |
| #47769109725<br>[#53208 [Feat] megakernel: Validate requests in the tokenizer](https://github.com/sgl-project/sglang/pull/53208) | `dev/dlal/megakernel-target-registry` | 13.3min | 3 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47769109725) |
| #47787635094<br>[#55873 [Refactor] layers: Move code that layers import out of model modules](https://github.com/sgl-project/sglang/pull/55873) | `lsyin/backend-pr05` | 13.1min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47787635094) |
| #47728641164<br>[#55842 [Refactor] layers: Move shared helpers out of model modules to their owners](https://github.com/sgl-project/sglang/pull/55842) | `lsyin/backend-pr02` | 12.4min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47728641164) |
| #47730737920<br>[#47693 [Fix] multi-tokenizer: Replay an abort that reaches the router before its generate](https://github.com/sgl-project/sglang/pull/47693) | `fix/multi-tokenizer-abort-broadcast` | 11.7min | 3 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47730737920) |
| #47771728775<br>[#53208 [Feat] megakernel: Validate requests in the tokenizer](https://github.com/sgl-project/sglang/pull/53208) | `dev/dlal/megakernel-target-registry` | 7.8min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47771728775) |
| #47750090686<br>[#55774 [Perf] http_server: Cap torch intra-op threads in the tokenizer process](https://github.com/sgl-project/sglang/pull/55774) | `tokenizer-intra-op-threads` | 7.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47750090686) |
| #47772759755<br>[#53208 [Feat] megakernel: Validate requests in the tokenizer](https://github.com/sgl-project/sglang/pull/53208) | `dev/dlal/megakernel-target-registry` | 7.3min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47772759755) |
| #47770835648<br>[#53208 [Feat] megakernel: Validate requests in the tokenizer](https://github.com/sgl-project/sglang/pull/53208) | `dev/dlal/megakernel-target-registry` | 7.3min | 5 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47770835648) |
| #47751556571 | `test/npu-rl-phase3` | 6.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47751556571) |
| #47772164444<br>[#55725 [Refactor] kimi-k3: Run multi-segment vision SDPA through sdpa_packed_segments](https://github.com/sgl-project/sglang/pull/55725) | `vit-segment-sdpa` | 6.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47772164444) |
| #47737245856<br>[#55520 [Fix] [AMD] dsa: Use two pipeline stages for DCP sparse MLA decode on Triton 3.9](https://github.com/sgl-project/sglang/pull/55520) | `rocm_fix_sparse_mla_pipe_stages` | 5.3min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47737245856) |

---


## [Run #47840524225](https://github.com/sgl-project/sglang/actions/runs/47840524225)
- **分支**: `vit-kimi-segment-sdpa`
- **总耗时**: 21.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47840524225

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | 环境问题 | 日志中未见测试失败的具体错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436467) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分仅显示 checkout、artifact 上传成功及 Node.js 弃用警告，无 Traceback/RuntimeError。退出码 5 提示 unittest 存在 errors，可能为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL），但需查看省略的中间日志确认。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436467

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146702935859) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146702941277) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436489) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436511) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436522) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436638) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47840524225/job/146703436690) |


## [Run #47838624953](https://github.com/sgl-project/sglang/actions/runs/47838624953)
- **分支**: `fix/template-detection-is-not-defined-default`
- **总耗时**: 20.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47838624953

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.1min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879328) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.1min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879410) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出，说明用例脚本未正常执行或提前退出；结合退出码 5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看更早日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879328

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 与 setUpClass 启动失败常见原因，推测 NPU 环境上 server 启动异常（如 OOM 或进程被杀），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879410

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696423599) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696423607) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879123) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879217) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879239) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47838624953/job/146696879958) |


## [Run #47832131129](https://github.com/sgl-project/sglang/actions/runs/47832131129)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 31.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47832131129

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 25.1min | 环境问题 | 精度测试作业失败，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146688388228) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 日志被省略，仅见退出码 5（unittest errors），常见于 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看 artifact 中 Traceback 确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146688388228

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146684859425) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146684880029) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146685266149) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146685266315) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47832131129/job/146688388131) |


## [Run #47803028375](https://github.com/sgl-project/sglang/actions/runs/47803028375)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47803028375

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47803028375/job/146649226231) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47803028375/job/146649226249) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47803028375/job/146645574264) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47803028375/job/146645579619) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47803028375/job/146645994099) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47803028375/job/146645994158) |


## [Run #47802901614](https://github.com/sgl-project/sglang/actions/runs/47802901614)
- **分支**: `vit-kimi-segment-sdpa`
- **总耗时**: 19.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47802901614

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | 环境问题 | 日志中未见明确错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的测试执行段 | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949533) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅显示 checkout、artifact 上传和 post job cleanup 均成功，无 Traceback/RuntimeError。失败发生在被省略的中间测试段，需结合 selected-test-logs artifact 或退出码 5 对应的 setUpClass server 启动失败进一步确认。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949533

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573529492) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573529605) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949480) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949486) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949499) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949516) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47802901614/job/146573949517) |


## [Run #47796391984](https://github.com/sgl-project/sglang/actions/runs/47796391984)
- **分支**: `main-pp-early-last-chunk-send`
- **总耗时**: 14.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47796391984

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762132) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762132

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551324266) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551331497) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762141) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762196) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762277) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762293) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47796391984/job/146551762324) |


## [Run #47787635094](https://github.com/sgl-project/sglang/actions/runs/47787635094)
- **分支**: `lsyin/backend-pr05`
- **总耗时**: 13.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47787635094

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394571) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.4min | 其他 | 日志中未见明确错误，作业正常完成并上传了测试日志产物 | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394633) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394710) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.4min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394859) |


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示测试日志 artifact 成功上传、post job cleanup 正常执行，仅有 Node.js 弃用警告，未出现 Traceback/RuntimeError 或退出码 5 等失败信息，需查看被省略的中间日志或上传的测试日志确认实际失败点。
  链接: https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394633


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394859

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146521944988) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146521958096) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394569) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47787635094/job/146522394686) |


## [Run #47778169473](https://github.com/sgl-project/sglang/actions/runs/47778169473)
- **分支**: `weight-snapshot/protocol-schema-config`
- **总耗时**: 24.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47778169473

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.8min | 环境问题 | 日志中未见明确错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003679) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.0min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003773) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.1min | 其他 | 日志被截断，未见真实错误，无法确定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003815) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.4min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示产物上传和清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491004009) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志省略了中间关键部分，仅显示artifact上传和清理成功，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003679

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003773

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中间省略，仅见 artifact 上传成功与清理步骤，无 Traceback/RuntimeError 或退出码信息，无法判断是否为 setUpClass 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003815

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、下载 action、上传测试日志 artifact 和 post job 清理，均正常；中间省略部分才可能含退出码 5 的 Traceback，需查看完整日志确认 setUpClass 中 server 启动失败原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491004009

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146490616718) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146490618874) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003789) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47778169473/job/146491003888) |


## [Run #47775880776](https://github.com/sgl-project/sglang/actions/runs/47775880776)
- **分支**: `codex/dsv41-a3-cann-mhc-post`
- **总耗时**: 170.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47775880776

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.8min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146537983264) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146537983264

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146534915842) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146534921065) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146535282948) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146535283103) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47775880776/job/146537983171) |


## [Run #47772759755](https://github.com/sgl-project/sglang/actions/runs/47772759755)
- **分支**: `dev/dlal/megakernel-target-registry`
- **总耗时**: 7.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47772759755

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.2min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传和清理成功，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498434) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.2min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498441) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498541) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.2min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498589) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.2min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498594) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.9min | 环境问题 | 日志中未见测试执行失败信息，作业在 artifact 上传后正常清理，失败原因需查看省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498656) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志均为 runner 初始化、下载 action、上传 artifact 和 post-job 清理，未出现 Traceback/RuntimeError 或退出码 5 的上下文；中间省略部分可能含真实错误，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498434

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498441

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 提供的日志为作业收尾阶段（artifact 上传、post cleanup），未见 Traceback/RuntimeError 或退出码 5 的用例错误。需查看中间省略的测试执行段以确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498541

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中间省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498589

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段省略，未见Traceback/RuntimeError。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498594

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅显示 checkout、artifact 上传成功及 post job cleanup，无 Traceback/RuntimeError。退出码 5 提示 unittest errors，常见为 setUpClass 中 sglang server 启动失败（host OOM 或 SIGKILL），但省略部分未提供真实错误，无法确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473498656

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473147237) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772759755/job/146473151390) |


## [Run #47772199908](https://github.com/sgl-project/sglang/actions/runs/47772199908)
- **分支**: `vit-kimi-segment-sdpa`
- **总耗时**: 17.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47772199908

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582787) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中间省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582787

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471233953) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471239721) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582615) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582655) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582698) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582786) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772199908/job/146471582801) |


## [Run #47772164444](https://github.com/sgl-project/sglang/actions/runs/47772164444)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 6.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47772164444

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.0min | 环境问题 | 测试脚本退出码5，unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47772164444/job/146471447175) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见产物上传与清理，未见具体 Traceback。按背景知识，退出码5表示 unittest errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看省略段真实错误确认。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47772164444/job/146471447175

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772164444/job/146471116360) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772164444/job/146471116445) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47772164444/job/146471447088) |


## [Run #47771728775](https://github.com/sgl-project/sglang/actions/runs/47771728775)
- **分支**: `dev/dlal/megakernel-target-registry`
- **总耗时**: 7.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47771728775

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230259) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.1min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230276) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.5min | 环境问题 | 日志中未见明确错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230289) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.4min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230290) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.5min | 环境问题 | 日志中未见测试执行失败的具体错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230314) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.1min | 环境问题 | 日志被截断，缺少真实错误信息，无法定位具体失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230325) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志为作业初始化与收尾阶段，测试执行部分被省略，未见 Traceback/RuntimeError 或退出码 5 的具体错误，无法定位失败根因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230259

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230276

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志省略了中间关键部分，仅显示artifact上传和清理成功，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230289

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志仅显示artifact上传和清理成功，中间省略部分含真实错误。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看省略日志中的Traceback确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230290

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅显示 checkout、artifact 上传和 post job cleanup 均成功，无 Traceback/RuntimeError。失败点位于省略的中间测试阶段，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）导致退出码 5。
  链接: https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230314

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略部分才含测试失败信息。按背景，退出码5多为 setUpClass 中 sglang server 启动失败（如 host OOM、SIGKILL），需查看省略段 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146470230325

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146469883789) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47771728775/job/146469883844) |


## [Run #47770835648](https://github.com/sgl-project/sglang/actions/runs/47770835648)
- **分支**: `dev/dlal/megakernel-target-registry`
- **总耗时**: 7.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47770835648

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.7min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254685) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.6min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254814) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.5min | 环境问题 | 测试日志文件未生成，测试用例未正常执行 | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254837) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.5min | 环境问题 | 测试日志文件未生成，测试脚本未产出 /tmp/test-logs/*.log，疑似测试进程异常退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254900) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254905) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.6min | 环境问题 | 测试日志文件未生成，测试用例未实际执行或提前退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254924) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码 5 的常见原因，可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），但日志中未捕获具体 Traceback，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254685

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致 unittest errors，而非用例未收集。
  链接: https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254814

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传，说明测试脚本未产生日志，可能 setUpClass 阶段 server 启动失败或进程异常退出，需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254837

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未生成日志文件，可能 setUpClass 阶段 server 启动失败或进程被 SIGKILL，导致无日志产出，作业失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254900


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未产生日志即结束，疑似 setUpClass 阶段 server 启动失败或进程被终止，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146467254924

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146466954191) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47770835648/job/146466956350) |


## [Run #47769109725](https://github.com/sgl-project/sglang/actions/runs/47769109725)
- **分支**: `dev/dlal/megakernel-target-registry`
- **总耗时**: 13.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47769109725

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607412) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607440) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.5min | 环境问题 | 测试脚本退出码5，unittest 出现 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607568) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 作业在artifact上传后正常清理，中间省略部分应含测试失败Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607412

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607440

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，未见具体 Traceback；退出码 5 表示 unittest 存在 errors，最常见为 setUpClass 时 sglang server 启动失败（如 host OOM、进程被 SIGKILL）。需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607568

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461236483) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461250837) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607428) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607523) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47769109725/job/146461607714) |


## [Run #47751556571](https://github.com/sgl-project/sglang/actions/runs/47751556571)
- **分支**: `test/npu-rl-phase3`
- **总耗时**: 6.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47751556571

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47751556571/job/146460433455) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47751556571/job/146460433477) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47751556571/job/146460433503) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47751556571/job/146460433517) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47751556571/job/146460151035) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47751556571/job/146460164745) |


## [Run #47750090686](https://github.com/sgl-project/sglang/actions/runs/47750090686)
- **分支**: `tokenizer-intra-op-threads`
- **总耗时**: 7.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47750090686

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146400851934) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146401103154) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146401103159) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146401103215) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146401103239) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146401103330) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146401103586) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_tokenizer_intra_op_threads.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146400851934







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47750090686/job/146400871521) |


## [Run #47737245856](https://github.com/sgl-project/sglang/actions/runs/47737245856)
- **分支**: `rocm_fix_sparse_mla_pipe_stages`
- **总耗时**: 5.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47737245856

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 其他 | 作业在运行第21个测试文件时被外部取消，并非测试失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47737245856/job/146360195736) |

- **extra-a-test-npu**: 日志显示前20个测试文件均通过（如45个用例OK），第21个测试 test_fp4_moe_methods.py 刚开始即出现 'The operation was canceled'，随后清理进程，属于作业被取消而非用例报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/47737245856/job/146360195736

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47737245856/job/146360196441) |


## [Run #47734715551](https://github.com/sgl-project/sglang/actions/runs/47734715551)
- **分支**: `weight-snapshot/protocol-schema-config`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47734715551

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394893) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分显示测试日志已成功上传、post job cleanup 正常执行，无 Traceback 或退出码信息；失败点位于被省略的中间段，需结合完整日志确认（如 setUpClass 中 server 启动失败或 OOM）。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394893

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352108367) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352108766) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394780) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394799) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394817) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394825) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734715551/job/146352394867) |


## [Run #47734411762](https://github.com/sgl-project/sglang/actions/runs/47734411762)
- **分支**: `new-model-support`
- **总耗时**: 25.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47734411762

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | 环境问题 | 日志中未见明确错误，但作业失败疑为 setUpClass 阶段 sglang server 启动失败（退出码 5） | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351450264) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志省略了关键错误段，仅见 artifact 上传与清理正常。按背景，退出码 5 多为 unittest errors，常见于 setUpClass 中 server 启动失败（host OOM 或进程被 SIGKILL），需查看被省略的 Traceback 确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351450264

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351142043) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351142162) |
| sgl-router-build-aarch64 / Build sgl-router | 3.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351217449) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351450241) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351450267) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146351450284) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146352441415) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47734411762/job/146352441544) |


## [Run #47733807729](https://github.com/sgl-project/sglang/actions/runs/47733807729)
- **分支**: `feat/bump-deepseek-recipe-023`
- **总耗时**: 20.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47733807729

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349477718) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见 artifact 上传与清理，无 Traceback。退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349477718

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349194916) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349194951) |
| sgl-router-build-aarch64 / Build sgl-router | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349252890) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349477623) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349477668) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146349477673) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146351043465) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733807729/job/146351043630) |


## [Run #47733755590](https://github.com/sgl-project/sglang/actions/runs/47733755590)
- **分支**: `split50156/mamba-park-tracking-slot`
- **总耗时**: 16.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47733755590

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349294749) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349294749

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349049341) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349051047) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349294734) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349294735) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349294738) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349294750) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47733755590/job/146349294890) |


## [Run #47732802414](https://github.com/sgl-project/sglang/actions/runs/47732802414)
- **分支**: `lsyin/backend-pr03`
- **总耗时**: 17.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47732802414

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146346326625) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5对应unittest errors，常见于setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认具体异常。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146346326625

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146345955480) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146345961531) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146346326548) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146346326570) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146346326580) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146346326600) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47732802414/job/146346326643) |


## [Run #47730737920](https://github.com/sgl-project/sglang/actions/runs/47730737920)
- **分支**: `fix/multi-tokenizer-abort-broadcast`
- **总耗时**: 11.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47730737920

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.8min | 环境问题 | 日志被截断，无法看到真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159207) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.8min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159209) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.6min | 环境问题 | 日志被截断，无法看到真实错误，但作业在测试阶段失败并上传了测试日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159225) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159207

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，未见具体Traceback；退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL）。需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159209

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载和 artifact 上传，中间省略部分包含实际测试输出。退出码 5 提示 unittest 存在 errors，常见于 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看省略的 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159225

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146342960506) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146342960508) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159235) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159238) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47730737920/job/146343159265) |


## [Run #47728641164](https://github.com/sgl-project/sglang/actions/runs/47728641164)
- **分支**: `lsyin/backend-pr02`
- **总耗时**: 12.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47728641164

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.5min | 环境问题 | 测试脚本退出码5，unittest 出现 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074185) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.4min | 环境问题 | 日志片段未包含实际测试失败的错误信息，仅显示产物上传成功和清理过程 | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074199) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中用例执行后上传了 selected-test-logs 工件，但作业失败；退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看工件内 Traceback 确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074185

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 提供的日志被截断，缺少测试执行阶段的 Traceback/RuntimeError。可见部分仅显示 artifact 上传成功、Node.js 弃用警告和清理，无法定位退出码 5 的具体原因，需查看完整日志中 setUpClass/server 启动部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074199

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146332789979) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146332791636) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074165) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074196) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074198) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47728641164/job/146333074204) |


## [Run #47720183572](https://github.com/sgl-project/sglang/actions/runs/47720183572)
- **分支**: `cp-moe-fp8-transport`
- **总耗时**: 17.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47720183572

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.8min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269785) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269785

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306041706) |
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306041711) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269801) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269813) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269834) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269868) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47720183572/job/146306269874) |


## [Run #47287031708](https://github.com/sgl-project/sglang/actions/runs/47287031708)
- **分支**: `swiglu-zpq`
- **总耗时**: 25.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47287031708

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146382220465) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146382220503) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146382220574) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146382220645) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146382220648) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380196123) |
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380196129) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466743) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466775) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466776) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466787) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466832) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466839) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47287031708/job/146380466936) |


---
*Auto-generated by ci_monitor.py*