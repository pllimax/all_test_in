# NPU CI 执行监控（2026-12-25）
**生成时间**: 2026-12-26 07:21
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-25 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 204

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1313 个 | 失败 76 个 | 成功 Job 平均耗时 8.4min
- **Run 执行情况**: 成功 182 个 | 失败 22 个 | 成功 Run 平均耗时 17.5min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 43.4min | #51741719492 | [job link](https://github.com/sgl-project/sglang/actions/runs/51741719492/job/159956813868) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 41.1min | #51713993334 | [job link](https://github.com/sgl-project/sglang/actions/runs/51713993334/job/159868444710) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.4min | #51737623337 | [job link](https://github.com/sgl-project/sglang/actions/runs/51737623337/job/159985984014) |
| multimodal-gen-test-4-npu-a3 (0) | 33.0min | #51712680951 | [job link](https://github.com/sgl-project/sglang/actions/runs/51712680951/job/159987053634) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.8min | #51741306855 | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967189555) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.0min | #51781289840 | [job link](https://github.com/sgl-project/sglang/actions/runs/51781289840/job/160108076431) |
| multimodal-gen-test-4-npu-a3 (1) | 30.6min | #51712680951 | [job link](https://github.com/sgl-project/sglang/actions/runs/51712680951/job/159987053753) |
| multimodal-gen-test-4-npu-a3 (0) | 29.6min | #51741719492 | [job link](https://github.com/sgl-project/sglang/actions/runs/51741719492/job/159956813101) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.8min | #51712680951 | [job link](https://github.com/sgl-project/sglang/actions/runs/51712680951/job/159985004848) |
| multimodal-gen-test-4-npu-a3 (0) | 28.8min | #51706423342 | [job link](https://github.com/sgl-project/sglang/actions/runs/51706423342/job/160029757587) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.6min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627821) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.9min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627770) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 18.9min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627902) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | #51763668773 | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336415) |
| multimodal-gen-test-1-npu-a3 (1) | 15.9min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522212) |
| multimodal-gen-test-1-npu-a3 (0) | 15.9min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522234) |
| multimodal-gen-test-4-npu-a3 (1) | 15.8min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522175) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 15.8min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522869) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 15.8min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522902) |
| multimodal-gen-test-4-npu-a3 (0) | 15.7min | #51738885751 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522253) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 139 | 129 | 0 | 8 | 2 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 138 | 130 | 3 | 4 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094587)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901778001)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 135 | 127 | 1 | 6 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274654) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 139 | 129 | 1 | 6 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559407) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 138 | 131 | 1 | 5 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198257) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 135 | 125 | 0 | 5 | 5 | - |
| extra-a-test-npu | 203 | 199 | 4 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004077754)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941308391)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159859948503)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032528445) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 14 | 12 | 0 | 2 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 19 | 16 | 0 | 2 | 1 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 19 | 16 | 0 | 2 | 1 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 15 | 14 | 0 | 1 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 14 | 13 | 0 | 1 | 0 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 14 | 12 | 0 | 1 | 1 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 14 | 12 | 0 | 1 | 1 | - |
| sgl-router-build-aarch64 / Build sgl-router | 4 | 3 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941410815) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_decode_resident_admission.py` | 20 | 17 | 3 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004077754)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941308391)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159859948503) |
| `npu_eagle3.py` | 13 | 12 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198257) |
| `npu_gptq_moe.py` | 14 | 13 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094587) |
| `npu_update_weights_from_tensor.py` | 11 | 10 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559407) |
| `npu_lim_topk.py` | 2 | 1 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| `test_dense_sparse_threshold_graph_replay` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901778001) |
| `npu_threshold_roundtrip_full.py` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901778001) |
| `2048-4096` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| `2049-4096` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| `4095-4096` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| `4096-4096` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| `4097-4096` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| `test_adapter_lim_topk_compact_pd_non_identity_mapping` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |
| `test_adapter_lim_topk_mtp_partial_reject_reselect` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #51741306855 | `feat/mm-feature-transport-npu-ipc` | 41.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51741306855) |
| #51713639036<br>[#58567 [Feat] [NPU] minimax: Support M3.1 Flash with ModelSlim MXFP8 and DSpark on arch35](https://github.com/sgl-project/sglang/pull/58567) | `feat/minimax-m31-mxfp8-npu` | 35.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51713639036) |
| #51738885751<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 22.9min | 11 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51738885751) |
| #51725179682<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 21.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51725179682) |
| #51784345747<br>[#56508 [Fix] weight_cache: Prepare the model config the same way on the daem…](https://github.com/sgl-project/sglang/pull/56508) | `weight-cache/daemon-config-prep` | 20.7min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51784345747) |
| #51712199744<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 20.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51712199744) |
| #51709130234<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 19.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51709130234) |
| #51763668773<br>[#61415 [Perf] [AMD] GLM-5.x: One-launch MoE front and striped shared-expert fusion under EP on gfx950](https://github.com/sgl-project/sglang/pull/61415) | `amd/glm5-moe-front-shared-ep-fusion` | 19.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51763668773) |
| #51712495873<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 19.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51712495873) |
| #51716680217<br>[#61053 [Perf] [NPU] dsv41: Use DeepGEMM-Ascend for DSV4.1 projections](https://github.com/sgl-project/sglang/pull/61053) | `perf/npu-dsv41-deepgemm` | 19.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51716680217) |
| #51745079859<br>[#57953 [Perf] [AMD] dsa: Fuse the MLA KV store into the gfx950 FP4 indexer front](https://github.com/sgl-project/sglang/pull/57953) | `rocm/k31-dsa-fp4-front-kv` | 18.9min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51745079859) |
| #51765754994 | `oss-sync-c50702bcf9` | 17.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51765754994) |
| #51692923642<br>[#53207 [Feat] megakernel: Install and dispatch out-of-tree providers](https://github.com/sgl-project/sglang/pull/53207) | `dev/dlal/oot-megakernel-lifecycle` | 17.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51692923642) |
| #51328798257<br>[#55945 [Fix] [AMD] mem_cache: Order KV row frees after the in-flight forward on ROCm](https://github.com/sgl-project/sglang/pull/55945) | `rocm-swa-window-free-fence` | 17.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51328798257) |
| #51699017169<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 16.9min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51699017169) |
| #51757254438<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 15.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51757254438) |
| #51766023479<br>[#53003 [Perf] [AMD] kimi-k3: Fuse the DSA decode/verify prologue on gfx950 (Hyperloom)](https://github.com/sgl-project/sglang/pull/53003) | `perf/kimi-k3-rocm-fused-dsa-prologue` | 15.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51766023479) |
| #51312266112<br>[#54126 [Fix] [AMD] minimax: Enable plain TP8 for MiniMax-M3.1 Quark export](https://github.com/sgl-project/sglang/pull/54126) | `fix/minimax-m31-quark-attn-tp-kv-replication` | 14.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51312266112) |
| #51737692751<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 14.2min | 2 | extra-a-test-npu, sgl-router-build-aarch64 / Build sgl-router | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51737692751) |
| #51733532931<br>[#61402 [Feat] speculative: Support DFly2.1 decoding for Hy4.1-flash](https://github.com/sgl-project/sglang/pull/61402) | `hy4-w6-pr4-dfly` | 13.5min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51733532931) |
| #51715135707<br>[#50829 [Feat] [Intel] disaggregation: Support PD incremental KV transfer on XPU](https://github.com/sgl-project/sglang/pull/50829) | `jeeja/xpu-pd-incremental-kv-transfer` | 10.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51715135707) |
| #51808254266<br>[#60061 [Fix] constrained: Bound grammar compilation queue, deduplicate in-flight compiles, and cap input size](https://github.com/sgl-project/sglang/pull/60061) | `fix/bound-grammar-cache-queue` | 6.4min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51808254266) |

---


## [Run #51808254266](https://github.com/sgl-project/sglang/actions/runs/51808254266)
- **分支**: `fix/bound-grammar-cache-queue`
- **总耗时**: 6.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51808254266

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.9min | 环境问题 | 日志被截断，未见真实错误，仅见 artifact 上传与清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605700) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.3min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605713) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.3min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605733) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.3min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605772) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605783) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.8min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似环境/启动阶段异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605788) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传（178字节）和 post-job 清理，无 Traceback/RuntimeError；退出码5疑为 setUpClass 阶段 server 启动失败，需查看被省略的测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605700

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载与 artifact 上传，无 Traceback/RuntimeError。退出码5表示 unittest 存在 errors，最常见为 setUpClass 中 server 启动失败（host OOM 或进程被 SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605713

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物（178 字节）及 post job 清理，均成功；失败原因位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605733

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传（178字节）和 post job 清理，均成功；中间省略段应含实际失败信息（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605772

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605783

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试未真正运行或提前退出，属环境/基础设施问题，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167605788

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167234690) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51808254266/job/160167238809) |


## [Run #51784345747](https://github.com/sgl-project/sglang/actions/runs/51784345747)
- **分支**: `weight-cache/daemon-config-prep`
- **总耗时**: 20.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51784345747

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091496541) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091130619) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091139416) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091496617) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091496632) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091496688) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091496762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51784345747/job/160091497645) |


## [Run #51766023479](https://github.com/sgl-project/sglang/actions/runs/51766023479)
- **分支**: `perf/kimi-k3-rocm-fused-dsa-prologue`
- **总耗时**: 15.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51766023479

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032779438) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032779448) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032779479) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032779490) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032779500) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032779513) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032413812) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51766023479/job/160032413835) |


## [Run #51765754994](https://github.com/sgl-project/sglang/actions/runs/51765754994)
- **分支**: `oss-sync-c50702bcf9`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51765754994

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51765754994/job/160031791825) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51765754994/job/160031791913) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51765754994/job/160031445895) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51765754994/job/160031446000) |


## [Run #51763668773](https://github.com/sgl-project/sglang/actions/runs/51763668773)
- **分支**: `amd/glm5-moe-front-shared-ep-fusion`
- **总耗时**: 19.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51763668773

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336415) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；中间省略段可能含真实失败原因（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336415

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160039947500) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160039960131) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336354) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336397) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336403) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336444) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51763668773/job/160040336486) |


## [Run #51757254438](https://github.com/sgl-project/sglang/actions/runs/51757254438)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51757254438

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004077754) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004495566) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160006500855) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160006500900) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_decode_resident_admission.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位断言或异常。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004077754




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004077792) |
| sgl-router-build-aarch64 / Build sgl-router | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004184698) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004495560) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004495572) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51757254438/job/160004495588) |


## [Run #51745079859](https://github.com/sgl-project/sglang/actions/runs/51745079859)
- **分支**: `rocm/k31-dsa-fp4-front-kv`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51745079859

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559407) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_update_weights_from_tensor.py, npu_update_weights_from_tensor.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559407

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965126863) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965126908) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559318) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559345) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559414) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559463) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51745079859/job/159965559482) |


## [Run #51741306855](https://github.com/sgl-project/sglang/actions/runs/51741306855)
- **分支**: `feat/mm-feature-transport-npu-ipc`
- **总耗时**: 41.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51741306855

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.9min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094587) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_gptq_moe.py, npu_gptq_moe.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094587

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159964661472) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159964661551) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094479) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094506) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094577) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094593) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094596) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094617) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159965094621) |
| multimodal-gen-test-1-npu-a3 (0) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967188892) |
| multimodal-gen-test-4-npu-a3 (1) | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967188902) |
| multimodal-gen-test-4-npu-a3 (0) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967188940) |
| multimodal-gen-test-1-npu-a3 (1) | 26.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967188949) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 19.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967189517) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967189527) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967189555) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967189578) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51741306855/job/159967189590) |


## [Run #51738885751](https://github.com/sgl-project/sglang/actions/runs/51738885751)
- **分支**: `UnlimitedOCR`
- **总耗时**: 22.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51738885751

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627770) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.6min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627821) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 18.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627902) |
| multimodal-gen-test-4-npu-a3 (1) | 15.8min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522175) |
| multimodal-gen-test-1-npu-a3 (1) | 15.9min | 其他 | 日志被截断，未见真实错误信息，仅显示上传了 diffusion-failures 产物，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522212) |
| multimodal-gen-test-1-npu-a3 (0) | 15.9min | 其他 | 日志被截断，仅见产物上传与清理，未见具体失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522234) |
| multimodal-gen-test-4-npu-a3 (0) | 15.7min | 其他 | 多模态生成测试失败，失败产物已上传，但日志省略了关键错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522253) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 15.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522869) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 15.8min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522902) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 14.8min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522907) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 15.7min | 环境问题 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522993) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；失败原因位于省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627770

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627821

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需查看完整日志或 selected-test-logs 附件确认退出码 5 对应的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627902

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2.zip）和 post job cleanup，缺少 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522175

- **multimodal-gen-test-1-npu-a3 (1)**: 可见日志仅为 runner 初始化、artifact 上传与清理阶段，中间省略部分未包含 Traceback/RuntimeError；需查看完整日志中退出码 5 对应的 setUpClass 报错（如 server 启动失败/OOM）。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522212

- **multimodal-gen-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-1-part0-2.zip）和 post job cleanup，缺少测试执行与 Traceback/退出码信息，无法定位根因，需查看完整日志中段。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522234

- **multimodal-gen-test-4-npu-a3 (0)**: 作业上传了 diffusion-failures-npu-2-part0-2.zip 失败产物，说明测试用例失败；但日志中间部分被省略，未见 Traceback/RuntimeError 等真实错误，无法确定是 server 启动失败还是用例断言失败，需查看完整日志或失败产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522253

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含真实失败原因，需查看完整日志或退出码 5 对应的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522869

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略部分才含测试执行与退出码 5 的 Traceback，需提供完整日志（尤其 setUpClass/server 启动段）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522902

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522907

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分均为 runner 初始化、artifact 上传和 post-job 清理，均成功；中间省略段可能含 Traceback/RuntimeError，需查看完整日志或 selected-test-logs 产物确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522993

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945251075) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945252390) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627798) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627799) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627835) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627859) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159945627880) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51738885751/job/159947522889) |


## [Run #51737692751](https://github.com/sgl-project/sglang/actions/runs/51737692751)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 14.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51737692751

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.8min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941308391) |
| sgl-router-build-aarch64 / Build sgl-router | 4.5min | 代码错误 | sgl-router 编译失败：SelectedWorkers 结构体初始化缺少新增字段 | [job link](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941410815) |

- **extra-a-test-npu**: 日志显示该用例 passed=false（耗时4秒），其余 NPU 用例均通过；进程以 exit code 255 结束。日志未给出具体 Traceback，需查看该用例详细输出定位失败原因。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941308391

- **sgl-router-build-aarch64 / Build sgl-router**: rustc 报 E0063：forward.rs:195 缺少 local_prefill，chat.rs:523 缺少 cold_prefill_dp_rank 和 cold_reservation，结构体字段变更后未同步更新所有初始化处。
  链接: https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941410815

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941308465) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941675767) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941675768) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941675793) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51737692751/job/159941675864) |


## [Run #51733532931](https://github.com/sgl-project/sglang/actions/runs/51733532931)
- **分支**: `hy4-w6-pr4-dfly`
- **总耗时**: 13.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51733532931

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.2min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487296) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.1min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487343) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才可能含 Traceback/退出码 5 等真实错误，需提供完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487296

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试执行与退出码 5 的 Traceback，需查看完整日志或 selected-test-logs 产物确认 setUpClass 阶段 server 启动失败原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487343

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928070276) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928071372) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487346) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487359) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487373) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51733532931/job/159928487399) |


## [Run #51725179682](https://github.com/sgl-project/sglang/actions/runs/51725179682)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 21.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51725179682

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901778001) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传成功及 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据；需查看被省略的测试执行段日志确认。
  - 失败用例: test_dense_sparse_threshold_graph_replay, npu_threshold_roundtrip_full.py, npu_threshold_roundtrip_full.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901778001

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901411251) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901411321) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901778035) |
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 2.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51725179682/job/159901778184) |


## [Run #51716680217](https://github.com/sgl-project/sglang/actions/runs/51716680217)
- **分支**: `perf/npu-dsv41-deepgemm`
- **总耗时**: 19.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51716680217

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874188962) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874188983) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874188997) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874189020) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874189041) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874189051) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874189060) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159874189072) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159875960276) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159875960291) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159875960331) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159875960389) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159875960401) |














### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159873774012) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159873796941) |
| multimodal-gen-test-4-npu-a3 (0) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159875959892) |
| multimodal-gen-test-4-npu-a3 (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51716680217/job/159875960035) |


## [Run #51715135707](https://github.com/sgl-project/sglang/actions/runs/51715135707)
- **分支**: `jeeja/xpu-pd-incremental-kv-transfer`
- **总耗时**: 10.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51715135707

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159872035498) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159872035548) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159872035555) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159872035576) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159872035590) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159872035596) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159871681725) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51715135707/job/159871694866) |


## [Run #51713639036](https://github.com/sgl-project/sglang/actions/runs/51713639036)
- **分支**: `feat/minimax-m31-mxfp8-npu`
- **总耗时**: 35.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51713639036

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409031) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159865846749) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159865846797) |




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864048380) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864050239) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409056) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409072) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409109) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409122) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409137) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409190) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159864409215) |
| multimodal-gen-test-4-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159865845919) |
| multimodal-gen-test-4-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159865845944) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159865846669) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159865846774) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51713639036/job/159865846866) |


## [Run #51712495873](https://github.com/sgl-project/sglang/actions/runs/51712495873)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 19.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51712495873

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.8min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159859948503) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_decode_resident_admission.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位断言或异常。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159859948503

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159859948603) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159860394269) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159860394285) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159860394294) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159860394304) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159860394326) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712495873/job/159860394350) |


## [Run #51712199744](https://github.com/sgl-project/sglang/actions/runs/51712199744)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 20.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51712199744

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段含真正失败原因（如退出码5/setUpClass server 启动失败），需完整日志确认。
  - 失败用例: 2048-4096, 2049-4096, 4095-4096, 4096-4096, 4097-4096
  链接: https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916779

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860575278) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860575299) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916739) |
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51712199744/job/159860916952) |


## [Run #51709130234](https://github.com/sgl-project/sglang/actions/runs/51709130234)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 19.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51709130234

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852992297) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852992412) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852992425) |




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852540528) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852550324) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852992265) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852992418) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51709130234/job/159852992421) |


## [Run #51699017169](https://github.com/sgl-project/sglang/actions/runs/51699017169)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 16.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51699017169

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.4min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274654) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274690) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274654


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159815843452) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159815853155) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274614) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274672) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274753) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51699017169/job/159816274777) |


## [Run #51692923642](https://github.com/sgl-project/sglang/actions/runs/51692923642)
- **分支**: `dev/dlal/oot-megakernel-lifecycle`
- **总耗时**: 17.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51692923642

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.5min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198257) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_eagle3.py, npu_eagle3.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198257

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159795778751) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159795778838) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198144) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198152) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198252) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198277) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51692923642/job/159796198297) |


## [Run #51328798257](https://github.com/sgl-project/sglang/actions/runs/51328798257)
- **分支**: `rocm-swa-window-free-fence`
- **总耗时**: 17.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51328798257

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.0min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039539303) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志中测试日志 artifact 上传成功、post job cleanup 正常结束，未出现 Traceback/RuntimeError 或退出码 5 的具体报错，失败原因需查看被省略的中间测试阶段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039539303

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039178987) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039184724) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039539264) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039539294) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039539304) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039539305) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51328798257/job/160039539335) |


## [Run #51312266112](https://github.com/sgl-project/sglang/actions/runs/51312266112)
- **分支**: `fix/minimax-m31-quark-attn-tp-kv-replication`
- **总耗时**: 14.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51312266112

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032528445) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032804135) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032804150) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032804152) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032804160) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032804173) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032804194) |

- **extra-a-test-npu**: collect_tests 校验 test_streaming_force_miss.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032528445







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51312266112/job/160032528391) |


---
*Auto-generated by ci_monitor.py*