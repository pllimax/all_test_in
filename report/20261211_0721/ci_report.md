# NPU CI 执行监控（2026-12-10）
**生成时间**: 2026-12-11 07:21
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-10 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 206

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1125 个 | 失败 154 个 | 成功 Job 平均耗时 7.6min
- **Run 执行情况**: 成功 172 个 | 失败 34 个 | 成功 Run 平均耗时 15.5min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 49.9min | #48503319592 | [job link](https://github.com/sgl-project/sglang/actions/runs/48503319592/job/149007029902) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.8min | #48503319592 | [job link](https://github.com/sgl-project/sglang/actions/runs/48503319592/job/149004953645) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 30.9min | #48345688539 | [job link](https://github.com/sgl-project/sglang/actions/runs/48345688539/job/148453140741) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 30.1min | #48503319592 | [job link](https://github.com/sgl-project/sglang/actions/runs/48503319592/job/149007030966) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 27.7min | #48455139623 | [job link](https://github.com/sgl-project/sglang/actions/runs/48455139623/job/148843042150) |
| multimodal-gen-test-1-npu-a3 (0) | 26.3min | #48503319592 | [job link](https://github.com/sgl-project/sglang/actions/runs/48503319592/job/149007030056) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 24.0min | #48503319592 | [job link](https://github.com/sgl-project/sglang/actions/runs/48503319592/job/149004953454) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.0min | #48455139623 | [job link](https://github.com/sgl-project/sglang/actions/runs/48455139623/job/148843042227) |
| multimodal-gen-test-4-npu-a3 (1) | 23.4min | #48503319592 | [job link](https://github.com/sgl-project/sglang/actions/runs/48503319592/job/149007029867) |
| multimodal-gen-test-1-npu-a3 (1) | 23.1min | #48503319592 | [job link](https://github.com/sgl-project/sglang/actions/runs/48503319592/job/149007029908) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.0min | #48420172569 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728994) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | #48420566445 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336595) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.2min | #48420566445 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336557) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.0min | #48345928281 | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017079) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.2min | #48532083283 | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561882) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | #48345928281 | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017087) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.6min | #48435770749 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892677) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.5min | #48435770749 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892655) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | #48435770749 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892698) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | #48435770749 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892736) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 127 | 104 | 4 | 16 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149135153449)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121454854)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112285840)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728994) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 148 | 126 | 2 | 17 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728900)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017087) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 139 | 118 | 2 | 17 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474793)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268318) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 127 | 103 | 1 | 18 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474651) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 148 | 127 | 1 | 17 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030014) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 139 | 117 | 1 | 17 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728927) |
| extra-a-test-npu | 206 | 189 | 17 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48545569492/job/149149033669)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149139769451)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112462360)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48501310026/job/149020679749)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004538204) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 4 | 2 | 0 | 2 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 4 | 2 | 0 | 2 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_ascend_dsv4_backend_unit.py` | 21 | 18 | 3 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48545569492/job/149149033669)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48501310026/job/149020679749)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858217549) |
| `npu_dp_attention.py` | 8 | 6 | 2 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474651)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268303) |
| `npu_dsa_cache_layer_split.py` | 24 | 23 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112462360) |
| `npu_deepseek_v2_attention_mla.py` | 19 | 18 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149139769451) |
| `npu_flash_mla.py` | 22 | 21 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `npu_ascend_backend_unit.py` | 18 | 17 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004538204) |
| `npu_c128_sidecar_component.py` | 17 | 16 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874534354) |
| `npu_pd_disaggregation.py` | 10 | 9 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728994) |
| `npu_update_weights_from_tensor.py` | 11 | 10 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728927) |
| `npu_moe_runner_backend.py` | 13 | 12 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268318) |
| `npu_tp2_bf16.py` | 11 | 10 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474793) |
| `npu_gptq_moe.py` | 10 | 9 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728900) |
| `True-None-False-False-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-None-False-True-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-None-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-None-True-False-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-None-True-True-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-None-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-0-False-False-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-0-False-True-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-0-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-0-True-False-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-0-True-True-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-0-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-1-False-False-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-1-False-True-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-1-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-1-True-False-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-1-True-True-False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `True-1-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| `npu_cudagraph_backend_capture.py` | 6 | 5 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017087) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #48497187628<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 43.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48497187628) |
| #48533559471<br>[#49271 [Feat] [NPU] dcp: Switch MLA and DSA to token sharding](https://github.com/sgl-project/sglang/pull/49271) | `exp/npu-dsa-token-dcp-pd` | 34.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48533559471) |
| #48475667254 | `jimmy/beam-rust-frontend` | 33.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48475667254) |
| #48541285570<br>[#52675 [Perf] [NVIDIA] cuda-graph: Capture CUDA graphs at SGLANG_PLB_STREAM_PRIORITY](https://github.com/sgl-project/sglang/pull/52675) | `qwen35-gb300-pr/eg1` | 21.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48541285570) |
| #48537527277<br>[#56906 [Chore] deps: Bump FlashInfer to 0.7.7](https://github.com/sgl-project/sglang/pull/56906) | `bump-flashinfer-0.7.7` | 21.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48537527277) |
| #48534843217<br>[#55888 [Perf] startup: Read the checkpoint into the page cache during startup, read only the MTP draft's shards, and slim the Qwen4 weight load](https://github.com/sgl-project/sglang/pull/55888) | `qfv/fast-startup-main` | 20.3min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48534843217) |
| #48531028353<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 19.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48531028353) |
| #48420172569<br>[#56097 [Perf] [AMD] muse-spark: Fuse the attention all-reduce with the attention boundary on gfx950](https://github.com/sgl-project/sglang/pull/56097) | `skyopt/muse-attn-allreduce-boundary` | 19.4min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48420172569) |
| #48501310026<br>[#52427 [Feat] [NPU] deepseek-v4.1: Capture low-ratio sources and attention in the prefill graph](https://github.com/sgl-project/sglang/pull/52427) | `dsv41-a5-graph` | 19.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48501310026) |
| #48345928281<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 18.0min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48345928281) |
| #48265076656<br>[#56721 [Feat] Elastic EP: support prefill CUDA graphs](https://github.com/sgl-project/sglang/pull/56721) | `feat/elastic-ep-live-serving` | 17.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48265076656) |
| #48532083283<br>[#55888 [Perf] startup: Read the checkpoint into the page cache during startup, read only the MTP draft's shards, and slim the Qwen4 weight load](https://github.com/sgl-project/sglang/pull/55888) | `qfv/fast-startup-main` | 16.5min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48532083283) |
| #48420334192<br>[#52593 [Feat] models: Support Ling-3.2 VLM with native MTP and DSpark](https://github.com/sgl-project/sglang/pull/52593) | `feat/ling-3.2-vl` | 16.1min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48420334192) |
| #48460671854<br>[#54844 [Perf] [AMD] dsv4: aiter MegaMoEv2 fused routes and ROCm router gate for V4.1 DEP on HIP](https://github.com/sgl-project/sglang/pull/54844) | `dsv41/aiter-megamoe-dep-routes` | 16.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48460671854) |
| #48494492730<br>[#52276 [Feat] nemotron_shortcut: Support Nemotron Shortcut models](https://github.com/sgl-project/sglang/pull/52276) | `elvischenv/nemotron-shortcut` | 15.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48494492730) |
| #48422532703<br>[#43603 [Feat] offloader: Add a public weight offloader factory and post-load hook](https://github.com/sgl-project/sglang/pull/43603) | `feat/plugin-weight-offloader` | 15.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48422532703) |
| #48420566445<br>[#51667 [Refactor] scheduler: Split SchedulePolicy into per-policy rankers and SchedulePlanner](https://github.com/sgl-project/sglang/pull/51667) | `lsyin/schedule-policy-split` | 14.4min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48420566445) |
| #48492408741<br>[#56952 [Feat] router: Add adaptive TTFT-aware load_based scheduling with L3 telemetry](https://github.com/sgl-project/sglang/pull/56952) | `feat/router-load-based-adaptive` | 13.7min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48492408741) |
| #48492115604<br>[#46841 [Fix] dsa: avoid KPool JIT specialization by page-table width](https://github.com/sgl-project/sglang/pull/46841) | `fix/dsa-kpool-runtime-page-table-width` | 13.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48492115604) |
| #48460733792<br>[#56082 [Perf] [AMD] dsv4: Pass the V4.1 shared expert to aiter MegaMoEv2 fused routes](https://github.com/sgl-project/sglang/pull/56082) | `dsv41/aiter-megamoe-shared-in` | 13.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48460733792) |
| #48478298746<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 12.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48478298746) |
| #48435770749<br>[#49855 [Refactor] scheduler: Retract through RequestRetirer.retract](https://github.com/sgl-project/sglang/pull/49855) | `lsyin/sched-pr45` | 11.8min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48435770749) |
| #48545569492<br>[#52427 [Feat] [NPU] deepseek-v4.1: Capture low-ratio sources and attention in the prefill graph](https://github.com/sgl-project/sglang/pull/52427) | `dsv41-a5-graph` | 11.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48545569492) |
| #48479125993<br>[#56395 [Feat] spec: Generate a --speculative-token-map list from a profiling run](https://github.com/sgl-project/sglang/pull/56395) | `qfv/spec-token-freq-pgo` | 10.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48479125993) |
| #48479101351<br>[#55746 [Perf] multimodal: Take MiniMax-M3 and DeepSeek-V4.1 per-image work off the tokenizer event loop](https://github.com/sgl-project/sglang/pull/55746) | `mick/mm-loop-per-image-work` | 9.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48479101351) |
| #48418895607<br>[#51667 [Refactor] scheduler: Split SchedulePolicy into per-policy rankers and SchedulePlanner](https://github.com/sgl-project/sglang/pull/51667) | `lsyin/schedule-policy-split` | 9.7min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48418895607) |
| #48479077345<br>[#55646 [Perf] multimodal: Resume the tokenizer once per request's media loads](https://github.com/sgl-project/sglang/pull/55646) | `mick/mm-io-single-wakeup` | 9.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48479077345) |
| #48480670483<br>[#56933 [Fix] ci: mamba1 TypeError and muse test __main__ entry breaking CI](https://github.com/sgl-project/sglang/pull/56933) | `fix/mamba1-intermediate-state-indices` | 9.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48480670483) |
| #48434528170<br>[#49855 [Refactor] scheduler: Retract through RequestRetirer.retract](https://github.com/sgl-project/sglang/pull/49855) | `lsyin/sched-pr45` | 8.7min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48434528170) |
| #47983979235<br>[#54891 [Perf] pd: Async D2H for prefill EAGLE/MTP draft inputs and DSA/Mamba state indices](https://github.com/sgl-project/sglang/pull/54891) | `perf/prefill-mtp-dsa-zerosync-d2h` | 8.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47983979235) |
| #48484479022<br>[#54981 [Fix] parser: Keep DeepSeek output when a length finish splits UTF-8](https://github.com/sgl-project/sglang/pull/54981) | `fix/deepseek-recipe-utf8-finish` | 7.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48484479022) |
| #48542903092<br>[#44321 [Perf] [NPU] DSA: Enable token sharding with DCP KV gathering](https://github.com/sgl-project/sglang/pull/44321) | `npu-dcp-token-shard-kv-gather` | 7.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48542903092) |
| #48479512005<br>[#56933 [Fix] ci: mamba1 TypeError and muse test __main__ entry breaking CI](https://github.com/sgl-project/sglang/pull/56933) | `fix/mamba1-intermediate-state-indices` | 6.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48479512005) |
| #48460093298<br>[#52849 [Feat] [NPU] DSpark: Enable DeepSeek V4.1 compact verify on Ascend A3 and A5](https://github.com/sgl-project/sglang/pull/52849) | `dsv41-a5-compact-summit` | 5.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48460093298) |

---


## [Run #48545569492](https://github.com/sgl-project/sglang/actions/runs/48545569492)
- **分支**: `dsv41-a5-graph`
- **总耗时**: 11.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48545569492

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.5min | 代码错误 | NPU 单元测试 test_npu_ascend_dsv4_backend_unit.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48545569492/job/149149033669) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48545569492/job/149149458115) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48545569492/job/149149458194) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_dsv4_backend_unit.py 的 passed 为 false（耗时 6 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件详细输出以定位断言或异常原因。
  - 失败用例: npu_ascend_dsv4_backend_unit.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48545569492/job/149149033669



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48545569492/job/149149033747) |


## [Run #48542903092](https://github.com/sgl-project/sglang/actions/runs/48542903092)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 7.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48542903092

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.9min | 代码错误 | NPU 单元测试 test_npu_deepseek_v2_attention_mla.py 执行失败（exit code 1） | [job link](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149139769451) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149140256706) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149140256723) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149140256760) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149140256889) |

- **extra-a-test-npu**: 该用例在 6 秒内失败，其余 NPU 用例均通过，说明是此测试文件自身断言或代码问题，而非环境或超时；日志省略了具体 Traceback，需查看该用例输出定位。
  - 失败用例: npu_deepseek_v2_attention_mla.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149139769451





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48542903092/job/149139783153) |


## [Run #48541285570](https://github.com/sgl-project/sglang/actions/runs/48541285570)
- **分支**: `qwen35-gb300-pr/eg1`
- **总耗时**: 21.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48541285570

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149135153282) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149135153360) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | 环境问题 | 测试日志文件未生成，用例脚本异常退出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149135153449) |



- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码 5 提示 unittest 存在 errors，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149135153449

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149134743946) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149134744001) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48541285570/job/149135153781) |


## [Run #48537527277](https://github.com/sgl-project/sglang/actions/runs/48537527277)
- **分支**: `bump-flashinfer-0.7.7`
- **总耗时**: 21.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48537527277

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.6min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121454854) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未生成日志，结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致用例未正常执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121454854

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121013801) |
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121013990) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121454893) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121454954) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121454986) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121455000) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48537527277/job/149121455055) |


## [Run #48534843217](https://github.com/sgl-project/sglang/actions/runs/48534843217)
- **分支**: `qfv/fast-startup-main`
- **总耗时**: 20.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48534843217

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.3min | 环境问题 | 测试日志文件未生成，用例脚本异常退出（退出码5），疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112285840) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致 unittest 出现 errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112285840

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149111782690) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149111790626) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112285596) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112285645) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112285723) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112285913) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48534843217/job/149112286016) |


## [Run #48533559471](https://github.com/sgl-project/sglang/actions/runs/48533559471)
- **分支**: `exp/npu-dsa-token-dcp-pd`
- **总耗时**: 34.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48533559471

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.2min | 代码错误 | test_npu_dsa_cache_layer_split.py 测试失败，退出码 1 | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112462360) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980075) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980184) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980210) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980244) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980261) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980319) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980335) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112980433) |

- **extra-a-test-npu**: 83 个测试中仅 7 个通过，test_npu_dsa_cache_layer_split.py 返回退出码 1 导致作业失败，日志未显示具体 Traceback，需查看该用例详细输出定位原因。
  - 失败用例: npu_dsa_cache_layer_split.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112462360









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48533559471/job/149112462425) |


## [Run #48532083283](https://github.com/sgl-project/sglang/actions/runs/48532083283)
- **分支**: `qfv/fast-startup-main`
- **总耗时**: 16.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48532083283

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.2min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见原因是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561882) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，未见Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561882

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102057055) |
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102057215) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561684) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561693) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561742) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561755) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48532083283/job/149102561777) |


## [Run #48531028353](https://github.com/sgl-project/sglang/actions/runs/48531028353)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 19.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48531028353

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030014) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030103) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030160) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 无文件可上传，说明测试脚本未产生日志，结合退出码 5 推断 unittest 存在 errors，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030014



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149098489757) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149098490124) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030050) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030080) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48531028353/job/149099030149) |


## [Run #48501310026](https://github.com/sgl-project/sglang/actions/runs/48501310026)
- **分支**: `dsv41-a5-graph`
- **总耗时**: 19.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48501310026

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | test_npu_ascend_dsv4_backend_unit.py 用例执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48501310026/job/149020679749) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48501310026/job/149021092765) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48501310026/job/149021092849) |

- **extra-a-test-npu**: TIMINGS 显示仅 test_npu_ascend_dsv4_backend_unit.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: npu_ascend_dsv4_backend_unit.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48501310026/job/149020679749



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48501310026/job/149020684273) |


## [Run #48497187628](https://github.com/sgl-project/sglang/actions/runs/48497187628)
- **分支**: `UnlimitedOCR`
- **总耗时**: 43.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48497187628

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | test_npu_ascend_backend_unit.py 单元测试失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004538204) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956647) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956665) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956685) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956694) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956727) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956810) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956836) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004956981) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/attention/test_npu_ascend_backend_unit.py 的 passed 为 false（elapsed 5s），其余用例均通过，最终进程以 exit code 255 结束。省略部分未包含具体 Traceback，需查看该用例的详细报错（可能是 setUpClass 中 server 启动失败或断言错误）。
  - 失败用例: npu_ascend_backend_unit.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004538204









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48497187628/job/149004538104) |


## [Run #48494492730](https://github.com/sgl-project/sglang/actions/runs/48494492730)
- **分支**: `elvischenv/nemotron-shortcut`
- **总耗时**: 15.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48494492730

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | test_npu_flash_mla.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974405105) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974405116) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974405130) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974405184) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974405229) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974405250) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/attention/test_npu_flash_mla.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以退出码 255 结束。该用例本身执行失败，需查看其 Traceback 定位具体错误。
  - 失败用例: True-None-False-False-False, True-None-False-True-False, True-None-False-True-True, True-None-True-False-False, True-None-True-True-False
  链接: https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011073







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48494492730/job/148974011054) |


## [Run #48492408741](https://github.com/sgl-project/sglang/actions/runs/48492408741)
- **分支**: `feat/router-load-based-adaptive`
- **总耗时**: 13.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48492408741

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148966915580) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148966915635) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148966915809) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148968987084) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148968987129) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148966521538) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148966521571) |
| sgl-router-build-aarch64 / Build sgl-router | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148966632895) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48492408741/job/148966915683) |


## [Run #48492115604](https://github.com/sgl-project/sglang/actions/runs/48492115604)
- **分支**: `fix/dsa-kpool-runtime-page-table-width`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48492115604

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965634481) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965968510) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965968597) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965968603) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965968608) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965968696) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965968779) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_dsa_kpool.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，进程退出码 1。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965634481







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48492115604/job/148965634517) |


## [Run #48484479022](https://github.com/sgl-project/sglang/actions/runs/48484479022)
- **分支**: `fix/deepseek-recipe-utf8-finish`
- **总耗时**: 7.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48484479022

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940539705) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940807849) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940807891) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940807898) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940807919) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148942826493) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148942826495) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940539705







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940539704) |
| sgl-router-build-aarch64 / Build sgl-router | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48484479022/job/148940664146) |


## [Run #48480670483](https://github.com/sgl-project/sglang/actions/runs/48480670483)
- **分支**: `fix/mamba1-intermediate-state-indices`
- **总耗时**: 9.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48480670483

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927386725) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927681105) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927681132) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927681146) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927681155) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927681156) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927681172) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，进程退出码 1。
  链接: https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927386725







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48480670483/job/148927386716) |


## [Run #48479512005](https://github.com/sgl-project/sglang/actions/runs/48479512005)
- **分支**: `fix/mamba1-intermediate-state-indices`
- **总耗时**: 6.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48479512005

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923491285) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923782959) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923782991) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923783022) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923783029) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923783032) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923783079) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923491285







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48479512005/job/148923491296) |


## [Run #48479125993](https://github.com/sgl-project/sglang/actions/runs/48479125993)
- **分支**: `qfv/spec-token-freq-pgo`
- **总耗时**: 10.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48479125993

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922172968) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922488217) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922488251) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922488280) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922488298) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922488330) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922488381) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922172968







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48479125993/job/148922176690) |


## [Run #48479101351](https://github.com/sgl-project/sglang/actions/runs/48479101351)
- **分支**: `mick/mm-loop-per-image-work`
- **总耗时**: 9.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48479101351

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922089894) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922396512) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922396565) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922396575) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922396594) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922396602) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922396606) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该 pytest 风格文件补充 sys.exit(pytest.main([__file__, "-v"]))。
  链接: https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922089894







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48479101351/job/148922097062) |


## [Run #48479077345](https://github.com/sgl-project/sglang/actions/runs/48479077345)
- **分支**: `mick/mm-io-single-wakeup`
- **总耗时**: 9.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48479077345

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922037727) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922375702) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922375737) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922375782) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922375786) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922375805) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922375822) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，进程退出码 1。需为该 pytest 风格文件补充 sys.exit(pytest.main([__file__, "-v"]))。
  链接: https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922037727







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48479077345/job/148922041657) |


## [Run #48478298746](https://github.com/sgl-project/sglang/actions/runs/48478298746)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 12.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48478298746

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919417415) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919786205) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919786217) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919786220) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919786221) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919786242) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919786281) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，进程退出码 1。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919417415







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48478298746/job/148919417458) |


## [Run #48475667254](https://github.com/sgl-project/sglang/actions/runs/48475667254)
- **分支**: `jimmy/beam-rust-frontend`
- **总耗时**: 33.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48475667254

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910658699) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910942902) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910942973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910942977) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910943052) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910943105) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910943150) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_muse_structured_output.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，进程退出码 1。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910658699







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48475667254/job/148910658656) |


## [Run #48460733792](https://github.com/sgl-project/sglang/actions/runs/48460733792)
- **分支**: `dsv41/aiter-megamoe-shared-in`
- **总耗时**: 13.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48460733792

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860663387) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860358389) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860358415) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860663201) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860663216) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860663232) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860663265) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460733792/job/148860663283) |


## [Run #48460671854](https://github.com/sgl-project/sglang/actions/runs/48460671854)
- **分支**: `dsv41/aiter-megamoe-dep-routes`
- **总耗时**: 16.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48460671854

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860545891) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860147166) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860160196) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860545750) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860545782) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860545791) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860545820) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460671854/job/148860545833) |


## [Run #48460093298](https://github.com/sgl-project/sglang/actions/runs/48460093298)
- **分支**: `dsv41-a5-compact-summit`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48460093298

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.1min | 代码错误 | test_npu_ascend_dsv4_backend_unit.py 单元测试失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858217549) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858534614) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858534717) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858534723) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858534765) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_dsv4_backend_unit.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看该文件的具体报错（可能是断言失败或 setUpClass 异常）。
  - 失败用例: npu_ascend_dsv4_backend_unit.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858217549





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48460093298/job/148858223101) |


## [Run #48435770749](https://github.com/sgl-project/sglang/actions/runs/48435770749)
- **分支**: `lsyin/sched-pr45`
- **总耗时**: 11.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48435770749

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.5min | 环境问题 | 日志中未见明确错误，作业在清理阶段结束，疑似测试脚本退出码5导致失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892655) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.6min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传和清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892677) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892698) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | 其他 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892736) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892754) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.4min | 环境问题 | 日志中未见测试失败的具体错误信息，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892838) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志被截断，未显示真实Traceback。根据背景，退出码5多为setUpClass阶段sglang server启动失败（如host OOM、进程被SIGKILL），属环境问题，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892655

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志均为 runner 初始化、下载 action、上传 artifact 和 post job 清理，未出现 Traceback/RuntimeError 或退出码 5 的用例错误，无法从该片段定位失败原因，需查看被省略的中间测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892677

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志仅显示artifact上传和清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892698

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，未出现 Traceback/RuntimeError 或退出码 5 的用例错误，需查看被省略的中间测试执行日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892736

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志仅显示artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass中sglang server启动失败（如host OOM或进程被SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892754

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志仅显示 runner 启动、下载 action、上传 artifact 和 post job cleanup，均正常完成，无 Traceback/RuntimeError。退出码 5 对应的 unittest errors 详情位于省略的中间段，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774892838

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774443488) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48435770749/job/148774443589) |


## [Run #48434528170](https://github.com/sgl-project/sglang/actions/runs/48434528170)
- **分支**: `lsyin/sched-pr45`
- **总耗时**: 8.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48434528170

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | 环境问题 | 日志中未见测试执行失败的具体错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328312) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示产物上传和清理过程。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328390) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.0min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328396) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.9min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328405) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.0min | 其他 | 日志片段仅显示产物上传与清理成功，未见失败错误信息，无法定位原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328432) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.0min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328459) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅包含 runner 初始化、action 下载、artifact 上传和 post job cleanup，均正常完成，未出现 Traceback/RuntimeError 或退出码 5 等失败信息。失败点位于省略的中间测试执行段，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328312

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、下载 action、上传测试日志 artifact 和 post job 清理，未出现 Traceback/RuntimeError 或退出码 5 的上下文，无法定位具体失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328390

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328396

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分显示 artifact 上传成功、post job cleanup 正常，无 Traceback/RuntimeError。失败点位于省略的测试执行段，需结合退出码 5 与 setUpClass 阶段 server 启动日志（如 OOM/SIGKILL）进一步确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328405

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 提供的日志为作业收尾阶段（artifact 上传、post job cleanup），未包含测试执行或错误堆栈。需查看中间省略部分中 unittest 的 Traceback/RuntimeError 及退出码 5 对应的 setUpClass 失败信息。
  链接: https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328432

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，未见 Traceback/RuntimeError 或退出码 5 的用例错误。需查看被省略的中间段或上传的 selected-test-logs artifact 才能确定失败原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148770328459

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148769907821) |
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48434528170/job/148769907829) |


## [Run #48422532703](https://github.com/sgl-project/sglang/actions/runs/48422532703)
- **分支**: `feat/plugin-weight-offloader`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48422532703

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148729169030) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148729169104) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148728658721) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148728658969) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148729168916) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148729168923) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148729169234) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48422532703/job/148729169239) |


## [Run #48420566445](https://github.com/sgl-project/sglang/actions/runs/48420566445)
- **分支**: `lsyin/schedule-policy-split`
- **总耗时**: 14.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48420566445

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.2min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336557) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336595) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看selected-test-logs中的真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336557

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336595

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148720851166) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148720851489) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336593) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336594) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336824) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420566445/job/148721336843) |


## [Run #48420334192](https://github.com/sgl-project/sglang/actions/runs/48420334192)
- **分支**: `feat/ling-3.2-vl`
- **总耗时**: 16.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48420334192

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.9min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474651) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474793) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474651

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_tp2_bf16.py, npu_tp2_bf16.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474793

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148719848944) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148719849000) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474693) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474733) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474745) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420334192/job/148720474917) |


## [Run #48420172569](https://github.com/sgl-project/sglang/actions/runs/48420172569)
- **分支**: `skyopt/muse-attn-allreduce-boundary`
- **总耗时**: 19.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48420172569

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728900) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.3min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728927) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.0min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728994) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_gptq_moe.py, npu_gptq_moe.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728900

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_update_weights_from_tensor.py, npu_update_weights_from_tensor.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728927

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728994

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719223559) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719244523) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728814) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719728905) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48420172569/job/148719729047) |


## [Run #48418895607](https://github.com/sgl-project/sglang/actions/runs/48418895607)
- **分支**: `lsyin/schedule-policy-split`
- **总耗时**: 9.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48418895607

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.7min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传和清理成功，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268140) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.8min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示产物上传和清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268189) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理正常结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268192) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268222) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.7min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268303) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268318) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 提供的日志为作业开始与收尾阶段，中间省略部分才含真实错误。按退出码5推测可能是 setUpClass 阶段 sglang server 启动失败（如 OOM/SIGKILL），但需查看省略段 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268140

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、下载 action、上传测试日志 artifact 和 post job 清理，均成功；中间省略部分才可能含退出码 5 的 Traceback，无法据此判定具体原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268189

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、下载 action、上传测试日志 artifact 和 post job cleanup，未出现 Traceback/RuntimeError 或退出码 5 的上下文，无法定位具体失败原因，需查看被省略的中间测试执行日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268192

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，仅见 artifact 上传与清理，无 Traceback。退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268222

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268303

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_moe_runner_backend.py, npu_moe_runner_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148715268318

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148714741753) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48418895607/job/148714753265) |


## [Run #48345928281](https://github.com/sgl-project/sglang/actions/runs/48345928281)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 18.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48345928281

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017079) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017087) |


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见 artifact 上传与清理，无 Traceback。退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看完整日志确认。
  - 失败用例: npu_cudagraph_backend_capture.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017087

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148453291249) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148453291406) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017037) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017148) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017149) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48345928281/job/148454017160) |


## [Run #48265076656](https://github.com/sgl-project/sglang/actions/runs/48265076656)
- **分支**: `feat/elastic-ep-live-serving`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48265076656

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | test_npu_c128_sidecar_component.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874534354) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/dsv4/test_npu_c128_sidecar_component.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体异常未在日志片段中体现，需查看该用例的 Traceback 以定位根因。
  - 失败用例: npu_c128_sidecar_component.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874534354

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874534331) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874896919) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874896921) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874896960) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874897014) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874897016) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48265076656/job/148874897028) |


## [Run #47983979235](https://github.com/sgl-project/sglang/actions/runs/47983979235)
- **分支**: `perf/prefill-mtp-dsa-zerosync-d2h`
- **总耗时**: 8.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47983979235

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47983979235/job/148963710905) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47983979235/job/148963710921) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47983979235/job/148963711042) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47983979235/job/148963711199) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47983979235/job/148963365186) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47983979235/job/148963369608) |


---
*Auto-generated by ci_monitor.py*