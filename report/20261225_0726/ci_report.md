# NPU CI 执行监控（2026-12-24）
**生成时间**: 2026-12-25 07:26
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-24 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 227

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1529 个 | 失败 104 个 | 成功 Job 平均耗时 8.7min
- **Run 执行情况**: 成功 190 个 | 失败 37 个 | 成功 Run 平均耗时 17.1min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 42.5min | #51489160112 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263766657) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.0min | #51368714275 | [job link](https://github.com/sgl-project/sglang/actions/runs/51368714275/job/158714111786) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.4min | #51550507868 | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324500147) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.3min | #51368714275 | [job link](https://github.com/sgl-project/sglang/actions/runs/51368714275/job/158717220214) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.5min | #51233767765 | [job link](https://github.com/sgl-project/sglang/actions/runs/51233767765/job/159097181570) |
| multimodal-gen-test-4-npu-a3 (0) | 30.4min | #51368714275 | [job link](https://github.com/sgl-project/sglang/actions/runs/51368714275/job/158717218258) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 30.1min | #51527060486 | [job link](https://github.com/sgl-project/sglang/actions/runs/51527060486/job/159252490935) |
| multimodal-gen-test-4-npu-a3 (0) | 28.9min | #51233767765 | [job link](https://github.com/sgl-project/sglang/actions/runs/51233767765/job/159097180332) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 27.9min | #51533946302 | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635769) |
| multimodal-gen-test-4-npu-a3 (0) | 26.2min | #51558847448 | [job link](https://github.com/sgl-project/sglang/actions/runs/51558847448/job/159349696696) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 61.0min | #51565369041 | [job link](https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159372084108) |
| multimodal-gen-test-4-npu-a3 (0) | 41.5min | #51533946302 | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004231) |
| multimodal-gen-test-4-npu-a3 (0) | 38.8min | #51543867693 | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337818362) |
| multimodal-gen-test-4-npu-a3 (0) | 38.8min | #51538048123 | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283406289) |
| multimodal-gen-test-4-npu-a3 (0) | 38.1min | #51490473491 | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272706483) |
| multimodal-gen-test-4-npu-a3 (0) | 37.7min | #51550507868 | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499246) |
| multimodal-gen-test-4-npu-a3 (0) | 36.1min | #51556784538 | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648239) |
| multimodal-gen-test-4-npu-a3 (0) | 28.5min | #51397569427 | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812879622) |
| multimodal-gen-test-4-npu-a3 (0) | 25.2min | #51489160112 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263763031) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.1min | #51223974540 | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641705) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| multimodal-gen-test-4-npu-a3 (0) | 19 | 11 | 7 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499246)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337818362)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283406289)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004231)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272706483) |
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 5 | 0 | 4 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159480001054)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415983671)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410484050)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159372084108) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 173 | 157 | 3 | 1 | 12 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344331981)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297610)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494341) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 159 | 151 | 1 | 3 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402828) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 159 | 141 | 3 | 1 | 14 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344332042)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191476)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159324941) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 173 | 162 | 1 | 2 | 8 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402908) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 166 | 153 | 2 | 1 | 10 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51545530345/job/159305840749)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117) |
| extra-a-test-npu | 223 | 219 | 2 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159525708811)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195103097) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16 | 14 | 0 | 2 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 16 | 14 | 0 | 2 | 0 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 166 | 154 | 0 | 1 | 11 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 20 | 19 | 0 | 1 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15 | 14 | 0 | 1 | 0 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 15 | 14 | 0 | 1 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 20 | 19 | 0 | 1 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 16 | 15 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `mova_360p_ti2va_2npu` | 8 | 0 | 8 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648239)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499246)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337818362) |
| `npu_host_pool_mf_nightly.py` | 4 | 0 | 4 | [extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0)](https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159480001054)<br>[extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0)](https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415983671)<br>[extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0)](https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410484050) |
| `npu_update_weights_from_tensor.py` | 18 | 16 | 2 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297610)<br>[extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494341) |
| `wan2_2_t2v_14b_w8a8_2npu` | 8 | 6 | 2 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263763031)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812879622) |
| `npu_swa_prefix_tails.py` | 35 | 34 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159525708811) |
| `npu_glm53_flash_layer_split.py` | 36 | 35 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195103097) |
| `npu_dp_attention.py` | 15 | 14 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159324941) |
| `npu_fused_manager_device.py` | 6 | 5 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117) |
| `False-1-8192` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117) |
| `False-4-8192` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117) |
| `True-1-8192` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117) |
| `True-4-8192` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #51565369041<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 64.0min | 1 | extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51565369041) |
| #51533946302<br>[#36072 [Refactor] [NPU] stream: centralize stream management](https://github.com/sgl-project/sglang/pull/36072) | `feature/issue-1104-stream-refactor` | 46.8min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51533946302) |
| #51538048123<br>[#60468 [Perf] [NPU] attention: Simplify MiniMax sparse prefill and fuse draft KV prefix writes](https://github.com/sgl-project/sglang/pull/60468) | `feat/ascend-minimax-remove-prefill-fia` | 45.6min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51538048123) |
| #51550507868<br>[#58466 [Perf] diffusion: Add opt-in PyAV video encoding](https://github.com/sgl-project/sglang/pull/58466) | `perf/pyav-video-encoding` | 44.8min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51550507868) |
| #51556784538<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 42.9min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51556784538) |
| #51543867693<br>[#60692 [Feat] [NPU] deepseek-v4: Support BF16 rollouts on Ascend 950](https://github.com/sgl-project/sglang/pull/60692) | `pr/ascend950-dsv4-flash-bf16` | 40.0min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51543867693) |
| #51490473491<br>[#46208 [Feat] [NPU] multimodal: support mm_feature_transport=npu_ipc](https://github.com/sgl-project/sglang/pull/46208) | `feat/mm-feature-transport-npu-ipc` | 39.2min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51490473491) |
| #51397569427<br>[#58466 [Perf] diffusion: Add opt-in PyAV video encoding](https://github.com/sgl-project/sglang/pull/58466) | `perf/pyav-video-encoding` | 36.3min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51397569427) |
| #51611678141<br>[#61166 [Feat] [NPU] dsv41: Support independent INT8 KV and index caches on Ascend A3](https://github.com/sgl-project/sglang/pull/61166) | `dsv41-a3-csa608-int8` | 28.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51611678141) |
| #51489160112<br>[#60468 [Perf] [NPU] attention: Simplify MiniMax sparse prefill and fuse draft KV prefix writes](https://github.com/sgl-project/sglang/pull/60468) | `feat/ascend-minimax-remove-prefill-fia` | 26.5min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51489160112) |
| #51547602297<br>[#35304 [Feat] [XPU] encoder: Support NomicBERT embeddings and InternVL3_5](https://github.com/sgl-project/sglang/pull/35304) | `model-serve/encoder-internvl-xpu` | 20.9min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51547602297) |
| #51557279634 | `mistral5-pr3-model` | 20.3min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51557279634) |
| #51509959636<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 20.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51509959636) |
| #51223974540<br>[#58953 [Perf] [AMD] inkling2: Balance long-KV verify attention on gfx950](https://github.com/sgl-project/sglang/pull/58953) | `inkling2-rocm-verify-attn-t2` | 20.2min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51223974540) |
| #51581663985<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 20.0min | 1 | extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51581663985) |
| #51545530345<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 19.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51545530345) |
| #51578443392<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 18.1min | 1 | extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51578443392) |
| #51552148685<br>[#61214 [Feat] quantization: Add compressed-tensors W4A8 FP8 and mixed-precision MoE schemes](https://github.com/sgl-project/sglang/pull/61214) | `hy4-w6-pr1-quant` | 18.0min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51552148685) |
| #51510537246<br>[#58016 [Fix] spec: Centralize platform checks for built-in speculative algorithms](https://github.com/sgl-project/sglang/pull/58016) | `dev/dlal/oot-small-dspark` | 16.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51510537246) |
| #51557283543 | `mistral5-pr4-cudagraph` | 15.5min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51557283543) |
| #51462162287<br>[#54825 [Refactor] schedule_batch: Take the execution device from the caller](https://github.com/sgl-project/sglang/pull/54825) | `refactor/batch-execution-device` | 14.7min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51462162287) |
| #51500789645<br>[#58831 [Feat] decision: Support PPLX-Decider v1.2 and v1.3 checkpoints](https://github.com/sgl-project/sglang/pull/58831) | `feat/pplx-decider-v12-v13` | 14.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51500789645) |
| #51534129066<br>[#60764 [Perf] [AMD] moe: Gluon FP8 MoE kernel for gpt-oss on gfx1250](https://github.com/sgl-project/sglang/pull/60764) | `opt/gptoss_dynamic_fp8_moe_kernel` | 14.2min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51534129066) |
| #51471989661<br>[#54403 [Fix] srt: Honor FlashInfer availability across backends](https://github.com/sgl-project/sglang/pull/54403) | `dev/dlal/flashinfer-availability-guards` | 14.1min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51471989661) |
| #51466070028<br>[#58016 [Fix] spec: Centralize platform checks for built-in speculative algorithms](https://github.com/sgl-project/sglang/pull/58016) | `dev/dlal/oot-small-dspark` | 11.6min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51466070028) |
| #51556470046<br>[#61220 [Fix] ci: Cap HiCache host memory reserve at 25% of RAM and fix input-blocker stub](https://github.com/sgl-project/sglang/pull/61220) | `lsyin/hicache-reserve-cap` | 11.0min | 3 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51556470046) |
| #51576990835<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 10.6min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51576990835) |
| #51529775974<br>[#61175 [Test] [NPU] sparse-kv: Add device-level tests for fused sparse KV offload](https://github.com/sgl-project/sglang/pull/61175) | `npu-fused-sparse-kv-device-tests` | 9.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51529775974) |
| #51521104650<br>[#60550 [Feat] [MLU] attention: Add int8 kv cache support](https://github.com/sgl-project/sglang/pull/60550) | `feat/mlu-int8-kv-main` | 9.2min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51521104650) |
| #51474150084<br>[#54403 [Fix] srt: Honor FlashInfer availability across backends](https://github.com/sgl-project/sglang/pull/54403) | `dev/dlal/flashinfer-availability-guards` | 9.2min | 5 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51474150084) |
| #51480637658<br>[#58055 [Perf] model-loader: Add CooperativeLoad for fast, zero-dependency streaming weight loading](https://github.com/sgl-project/sglang/pull/58055) | `qfv/shared-read-weight-loader` | 8.7min | 5 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51480637658) |
| #51481894263<br>[#58055 [Perf] model-loader: Add CooperativeLoad for fast, zero-dependency streaming weight loading](https://github.com/sgl-project/sglang/pull/58055) | `qfv/shared-read-weight-loader` | 8.5min | 5 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51481894263) |
| #51521004999<br>[#58831 [Feat] decision: Support PPLX-Decider v1.2 and v1.3 checkpoints](https://github.com/sgl-project/sglang/pull/58831) | `feat/pplx-decider-v12-v13` | 8.3min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51521004999) |
| #51489629701<br>[#60913 [Perf] diffusion/minimax-h3: Batch Ulysses QK-Norm+RoPE scatter and enable 3D zero-copy attend_into](https://github.com/sgl-project/sglang/pull/60913) | `opt/b300-h3-ulysses-2wave-scatter` | 8.2min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51489629701) |
| #51486703791<br>[#51068 [Perf] hicache: split HiCache Mamba state loads over a CTA quota](https://github.com/sgl-project/sglang/pull/51068) | `split50156/hicache-mamba-load-block-quota` | 7.9min | 5 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51486703791) |
| #51471067424<br>[#54403 [Fix] srt: Honor FlashInfer availability across backends](https://github.com/sgl-project/sglang/pull/54403) | `dev/dlal/flashinfer-availability-guards` | 6.4min | 7 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51471067424) |
| #51611467594<br>[#60796 [Refactor] [NPU] deepseek-v4.1: Share bounded replay window allocation and sizing](https://github.com/sgl-project/sglang/pull/60796) | `dsv41_npu_replay_cleanup` | 5.7min | 4 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51611467594) |

---


## [Run #51611678141](https://github.com/sgl-project/sglang/actions/runs/51611678141)
- **分支**: `dsv41-a3-csa608-int8`
- **总耗时**: 28.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51611678141

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.3min | 代码错误 | NPU 用例 test_npu_swa_prefix_tails.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159525708811) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318268) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318328) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/npu/basic_function/memory_and_scheduling/test_npu_swa_prefix_tails.py passed=false（耗时5s），其余用例均通过，进程以 exit code 255 结束。日志未给出具体 Traceback，需查看该用例详细输出以定位是断言失败还是 server 启动异常。
  - 失败用例: npu_swa_prefix_tails.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159525708811



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159525723816) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318213) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318215) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 21.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318297) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318325) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318351) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 25.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611678141/job/159526318352) |


## [Run #51611467594](https://github.com/sgl-project/sglang/actions/runs/51611467594)
- **分支**: `dsv41_npu_replay_cleanup`
- **总耗时**: 5.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51611467594

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 其他 | 作业在第78/89个测试启动时被外部取消，非测试失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159524940506) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422267) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 环境问题 | 作业未产生测试日志，测试阶段未实际执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422304) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422307) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422317) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 环境问题 | 作业未产生测试日志，测试阶段未实际执行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422334) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 环境问题 | 日志在 checkout 后即结束，未进入测试阶段，疑似 runner 环境/进程清理异常导致作业中断 | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422337) |

- **extra-a-test-npu**: 前77个用例均通过，第78个 test_npu_linear_method_npu.py 刚开始执行即出现 'The operation was canceled'，随后清理并终止 python3 进程，属作业被取消/中断，非代码或精度问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159524940506


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，作业在准备阶段后直接进入清理，疑似 runner/容器环境异常导致测试未运行。
  链接: https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422304



- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 action 下载与 post cleanup，提示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未运行或容器启动失败，属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422334

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志仅到 git checkout 与清理 orphan 进程，无任何测试执行或 Traceback 输出，未见退出码 5 相关错误，判断为 runner 环境或作业调度异常，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159525422337

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51611467594/job/159524940214) |


## [Run #51581663985](https://github.com/sgl-project/sglang/actions/runs/51581663985)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 20.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51581663985

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 4.7min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159480001054) |

- **extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志（尤其 setUpClass/server 启动报错）才能判断。
  - 失败用例: npu_host_pool_mf_nightly.py, npu_host_pool_mf_nightly.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159480001054

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159479542632) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159479553780) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159480000715) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51581663985/job/159480000772) |


## [Run #51578443392](https://github.com/sgl-project/sglang/actions/runs/51578443392)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51578443392

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 3.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见实际测试失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415983671) |

- **extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  - 失败用例: npu_host_pool_mf_nightly.py, npu_host_pool_mf_nightly.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415983671

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415539111) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415553279) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415983102) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51578443392/job/159415983264) |


## [Run #51576990835](https://github.com/sgl-project/sglang/actions/runs/51576990835)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 10.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51576990835

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410483729) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | 其他 | 日志被截断，未见具体错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410483816) |
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 3.4min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410484050) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试结果，无法确认退出码 5 的具体 Traceback，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410483729

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，均成功；中间省略段可能含真实错误（如退出码5的 unittest errors），需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410483816

- **extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常结束；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志（尤其 setUpClass/server 启动报错）才能判断。
  - 失败用例: npu_host_pool_mf_nightly.py, npu_host_pool_mf_nightly.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410484050

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410025601) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51576990835/job/159410025681) |


## [Run #51565369041](https://github.com/sgl-project/sglang/actions/runs/51565369041)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 64.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51565369041

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 61.0min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159372084108) |

- **extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与清理，无 Traceback/RuntimeError；需查看省略段或 selected-test-logs 中的真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159372084108

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159371611880) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159371628006) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159372083961) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51565369041/job/159372083996) |


## [Run #51557283543](https://github.com/sgl-project/sglang/actions/runs/51557283543)
- **分支**: `mistral5-pr4-cudagraph`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51557283543

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.5min | 环境问题 | NPU 设备资源不足，Pod 调度失败导致作业无法启动 | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344331981) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.5min | 环境问题 | Pod 因 NPU 设备不足被拒绝调度，作业未能启动 | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344332042) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: Pod 因 UnexpectedAdmissionError 被拒绝：请求 2 个 huawei.com/ascend-1980 设备但可用为 0，job pod 未就绪，后续步骤报 jobPod must be set。
  链接: https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344331981

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: Pod 状态 Failed(UnexpectedAdmissionError)：请求 4 个 huawei.com/ascend-1980 设备但可用为 0，导致 jobPod 未就绪，后续步骤全部失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344332042

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159343809181) |
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159343809199) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344331873) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344331973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344332011) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557283543/job/159344332129) |


## [Run #51557279634](https://github.com/sgl-project/sglang/actions/runs/51557279634)
- **分支**: `mistral5-pr3-model`
- **总耗时**: 20.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51557279634

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.5min | 环境问题 | NPU 资源不足导致作业 Pod 被拒绝调度，作业未能启动。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402828) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.5min | 环境问题 | NPU 设备资源不足，Pod 调度失败导致作业无法启动 | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402908) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: Pod 状态 Failed(UnexpectedAdmissionError)：请求 4 个 huawei.com/ascend-1980 设备，但可用为 0，调度失败；后续 jobPod 未设置，脚本步骤报错退出。
  链接: https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402828

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: Pod 被拒绝：请求 2 个 huawei.com/ascend-1980 设备但可用为 0，状态 Failed(UnexpectedAdmissionError)，后续步骤因 jobPod 未就绪而失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402908

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159343808200) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159343808391) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402646) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402723) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344402807) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51557279634/job/159344403015) |


## [Run #51556784538](https://github.com/sgl-project/sglang/actions/runs/51556784538)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 42.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51556784538

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191358) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.5min | 环境问题 | NPU 资源不足，Pod 调度失败，作业未能启动。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191476) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191487) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191513) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191525) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191581) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191597) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191675) |
| extra-b-test-4-npu-a5 / extra-b-test-4-npu-a5 (0) | 3.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191699) |
| multimodal-gen-test-4-npu-a3 (0) | 36.1min | 性能回归 | MOVADecodingStage 阶段耗时 1013ms 超出 939ms 上限，性能断言失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648239) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648868) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648930) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648955) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648984) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350649285) |


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: Pod 被拒绝：请求 4 张 huawei.com/ascend-1980 设备，但可用为 0（UnexpectedAdmissionError），导致 jobPod 未就绪、后续步骤全部失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159348191476








- **multimodal-gen-test-4-npu-a3 (0)**: 测试断言 Stage 'MOVADecodingStage' 实际 1013.47ms 超过限制 939.21ms（期望 489.21ms，rel_tol 90%），导致进程退出码 1；后续 execCpToPod 复制校验失败为连带环境报错。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648239






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159347734658) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159347734704) |
| multimodal-gen-test-1-npu-a3 (1) | 20.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648292) |
| multimodal-gen-test-4-npu-a3 (1) | 23.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648294) |
| multimodal-gen-test-1-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556784538/job/159350648313) |


## [Run #51556470046](https://github.com/sgl-project/sglang/actions/runs/51556470046)
- **分支**: `lsyin/hicache-reserve-cap`
- **总耗时**: 11.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51556470046

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.1min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764061) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.1min | 其他 | 日志被截断，未见实际测试失败的错误信息，仅显示产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764068) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.5min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764431) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；失败原因位于省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764061

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段可能含真实错误（如退出码5对应的 setUpClass 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764068

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；缺少实际测试失败段落，无法定位原因，需查看完整日志中退出码 5 前的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764431

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341228169) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341228347) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764022) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764066) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51556470046/job/159341764128) |


## [Run #51553092714](https://github.com/sgl-project/sglang/actions/runs/51553092714)
- **分支**: `l1up/egm-store`
- **总耗时**: 5.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51553092714

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| pr-gate / pr-gate | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/51553092714/job/159336305368) |



## [Run #51552148685](https://github.com/sgl-project/sglang/actions/runs/51552148685)
- **分支**: `hy4-w6-pr1-quant`
- **总耗时**: 18.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51552148685

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297610) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_update_weights_from_tensor.py, npu_update_weights_from_tensor.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297610

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159326878079) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159326878146) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297574) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297601) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297711) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297714) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51552148685/job/159327297870) |


## [Run #51550507868](https://github.com/sgl-project/sglang/actions/runs/51550507868)
- **分支**: `perf/pyav-video-encoding`
- **总耗时**: 44.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51550507868

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 37.7min | 性能回归 | MOVADecodingStage 性能校验超限，实际耗时 1011ms 超过上限 939ms。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499246) |

- **multimodal-gen-test-4-npu-a3 (0)**: PerformanceValidationError：MOVADecodingStage 实际 1011.45ms，期望 489.21ms，上限 939.21ms，断言失败退出码 1；后续 execCpToPod 报错为连带环境问题。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499246

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159321638960) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159321639078) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322087931) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322087990) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322087996) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322088012) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322088016) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322088058) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322088060) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159322088090) |
| multimodal-gen-test-4-npu-a3 (1) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499175) |
| multimodal-gen-test-1-npu-a3 (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499194) |
| multimodal-gen-test-1-npu-a3 (1) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324499264) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324500095) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324500099) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324500147) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324500151) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51550507868/job/159324500204) |


## [Run #51547602297](https://github.com/sgl-project/sglang/actions/runs/51547602297)
- **分支**: `model-serve/encoder-internvl-xpu`
- **总耗时**: 20.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51547602297

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.0min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494341) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_update_weights_from_tensor.py, npu_update_weights_from_tensor.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494341

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159325991384) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159325994240) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494288) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494314) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494354) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494504) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51547602297/job/159326494551) |


## [Run #51545530345](https://github.com/sgl-project/sglang/actions/runs/51545530345)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 19.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51545530345

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.0min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/51545530345/job/159305840749) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略部分含实际测试输出，需查看完整日志中的 Traceback/RuntimeError 才能判断（退出码5多为 setUpClass 阶段 server 启动失败）。
  - 失败用例: npu_host_pool_mf_nightly.py, npu_host_pool_mf_nightly.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51545530345/job/159305840749

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51545530345/job/159305347217) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51545530345/job/159305347221) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51545530345/job/159305840725) |


## [Run #51543867693](https://github.com/sgl-project/sglang/actions/runs/51543867693)
- **分支**: `pr/ascend950-dsv4-flash-bf16`
- **总耗时**: 40.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51543867693

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 38.8min | 性能回归 | MOVADecodingStage 性能校验失败，实际耗时 992.66ms 超过上限 939.21ms。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337818362) |

- **multimodal-gen-test-4-npu-a3 (0)**: test_server_common 抛出 PerformanceValidationError：Stage 'MOVADecodingStage' 实际 992.66ms，期望 489.21ms，容差上限 939.21ms，断言失败退出码 1；后续 execCpToPod 报错为连带环境问题。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337818362

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337819514) |
| multimodal-gen-test-1-npu-a3 (1) | 19.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337820171) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337820455) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337820467) |
| multimodal-gen-test-4-npu-a3 (1) | 21.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337820551) |
| multimodal-gen-test-1-npu-a3 (0) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337820666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337820888) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337821260) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337821526) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337821589) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337821806) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337821822) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337821870) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337821873) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337822236) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337822460) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337823757) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51543867693/job/159337903784) |


## [Run #51538048123](https://github.com/sgl-project/sglang/actions/runs/51538048123)
- **分支**: `feat/ascend-minimax-remove-prefill-fia`
- **总耗时**: 45.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51538048123

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 38.8min | 性能回归 | MOVADecodingStage 性能校验超限，实际耗时 1019ms 超过上限 939ms。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283406289) |

- **multimodal-gen-test-4-npu-a3 (0)**: test_server_common 抛出 PerformanceValidationError：Stage 'MOVADecodingStage' 实际 1019.34ms，期望 489.21ms，上限 939.21ms（rel_tol 90%），断言失败退出码 1；后续 execCpToPod 报错为连带环境问题。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283406289

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159280843406) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159280843496) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311111) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311113) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311183) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311234) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311242) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311307) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311326) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159281311357) |
| multimodal-gen-test-4-npu-a3 (1) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283406235) |
| multimodal-gen-test-1-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283406337) |
| multimodal-gen-test-1-npu-a3 (1) | 24.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283406483) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 25.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283407109) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283407279) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283407327) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 23.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283407330) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51538048123/job/159283407339) |


## [Run #51534129066](https://github.com/sgl-project/sglang/actions/runs/51534129066)
- **分支**: `opt/gptoss_dynamic_fp8_moe_kernel`
- **总耗时**: 14.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51534129066

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.1min | 其他 | 日志被截断，未见具体错误，仅见测试日志产物上传成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268582799) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段应含真实 Traceback/退出码 5 信息，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268582799

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268124923) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268129277) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268582735) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268582771) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268582791) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268582885) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51534129066/job/159268582905) |


## [Run #51533946302](https://github.com/sgl-project/sglang/actions/runs/51533946302)
- **分支**: `feature/issue-1104-stream-refactor`
- **总耗时**: 46.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51533946302

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 5.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635747) |
| multimodal-gen-test-4-npu-a3 (0) | 41.5min | 性能回归 | MOVADecodingStage 性能校验失败，实际耗时 994.8ms 超过上限 939.2ms。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004231) |


- **multimodal-gen-test-4-npu-a3 (0)**: test_server_common 抛出 PerformanceValidationError：Stage 'MOVADecodingStage' 实际 994.84ms，期望 489.21ms，限制 939.21ms（rel_tol 90%），断言失败退出码 1；后续 execCpToPod 报错为连带环境问题。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004231

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267238875) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267250007) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635729) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635740) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635767) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 27.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635769) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635784) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635786) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159267635834) |
| multimodal-gen-test-4-npu-a3 (1) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004255) |
| multimodal-gen-test-1-npu-a3 (0) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004287) |
| multimodal-gen-test-1-npu-a3 (1) | 24.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004333) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004821) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004887) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004955) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269004985) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 20.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51533946302/job/159269005048) |


## [Run #51529775974](https://github.com/sgl-project/sglang/actions/runs/51529775974)
- **分支**: `npu-fused-sparse-kv-device-tests`
- **总耗时**: 9.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51529775974

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.1min | 其他 | 日志被截断，未见具体错误信息，仅显示测试日志产物上传成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传及 post job 清理，中间省略部分未包含 Traceback/RuntimeError 等真实错误，无法判断失败根因，需查看完整日志或退出码 5 对应的 unittest errors 详情。
  - 失败用例: False-1-8192, False-4-8192, True-1-8192, True-4-8192, npu_fused_manager_device.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141117

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159278690791) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159278704310) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51529775974/job/159279141111) |


## [Run #51521104650](https://github.com/sgl-project/sglang/actions/runs/51521104650)
- **分支**: `feat/mlu-int8-kv-main`
- **总耗时**: 9.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51521104650

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580868) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.1min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580928) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.1min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 sglang server 启动失败（setUpClass 阶段）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580953) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | 其他 | 日志被截断，未见失败错误信息，仅显示测试日志产物上传成功与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580965) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580985) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.7min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225581049) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；缺少测试执行与退出码 5 的 Traceback，无法定位具体失败原因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580868

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；缺少实际测试执行与报错段落，无法定位失败原因，需查看完整日志（尤其退出码 5 对应的 Traceback）。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580928

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中未见 Traceback，但 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即退出；结合退出码 5（unittest errors），最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580953

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580965

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；中间省略段可能含真实错误，需查看完整日志（如退出码 5 对应的 Traceback）才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225580985

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225581049

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225145374) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51521104650/job/159225169715) |


## [Run #51521004999](https://github.com/sgl-project/sglang/actions/runs/51521004999)
- **分支**: `feat/pplx-decider-v12-v13`
- **总耗时**: 8.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51521004999

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236240) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅显示 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236275) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236294) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.7min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236396) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.7min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似测试进程异常退出或未产生日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236463) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.1min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236571) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236240

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才可能含 Traceback/退出码 5，需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236275

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236294

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；中间省略部分未出现 Traceback，但作业提前结束，符合 setUpClass 阶段 server 启动失败（如 host OOM/进程被 SIGKILL）导致退出码 5 的特征，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236396

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何 Traceback 或测试输出，作业直接进入清理阶段；结合退出码 5，可能是 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）导致测试未运行。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236463

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；失败点位于省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159225236571

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159224834734) |
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51521004999/job/159224834810) |


## [Run #51510537246](https://github.com/sgl-project/sglang/actions/runs/51510537246)
- **分支**: `dev/dlal/oot-small-dspark`
- **总耗时**: 16.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51510537246

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.2min | 其他 | 日志被截断，未见具体失败错误，仅显示测试日志已上传并正常清理。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159191287256) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、artifact 上传和 post job 清理，均成功；中间省略段应含真实失败原因（如退出码5/setUpClass server 启动失败），需查看完整日志或上传的 selected-test-logs 压缩包确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159191287256

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159190876396) |
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159190876455) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159191287160) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159191287214) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159191287333) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159191287358) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51510537246/job/159191287360) |


## [Run #51509959636](https://github.com/sgl-project/sglang/actions/runs/51509959636)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 20.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51509959636

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_npu_glm53_flash_layer_split.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195103097) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/mem_cache/test_npu_glm53_flash_layer_split.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_glm53_flash_layer_split.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195103097

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195103190) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195496245) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195496246) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195496252) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195496269) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195496271) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51509959636/job/159195496318) |


## [Run #51500789645](https://github.com/sgl-project/sglang/actions/runs/51500789645)
- **分支**: `feat/pplx-decider-v12-v13`
- **总耗时**: 14.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51500789645

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.8min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159324941) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159324941

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159158905223) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159158905904) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159324968) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159325017) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159325040) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159325072) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51500789645/job/159159325110) |


## [Run #51490473491](https://github.com/sgl-project/sglang/actions/runs/51490473491)
- **分支**: `feat/mm-feature-transport-npu-ipc`
- **总耗时**: 39.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51490473491

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 38.1min | 性能回归 | MOVADecodingStage 阶段耗时 996ms 超出性能阈值 939ms，性能校验失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272706483) |

- **multimodal-gen-test-4-npu-a3 (0)**: test_server_common 性能校验报错：Stage 'MOVADecodingStage' 实际 996.31ms，超过上限 939.21ms（相对容差 90%），断言失败退出码 1；后续 execCpToPod 复制校验失败为连带环境报错。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272706483

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272707949) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272708326) |
| multimodal-gen-test-1-npu-a3 (1) | 23.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272708361) |
| multimodal-gen-test-1-npu-a3 (0) | 22.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272708479) |
| multimodal-gen-test-4-npu-a3 (1) | 24.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272708491) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272708567) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272708588) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272709073) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272709154) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 20.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272709244) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272709270) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272709324) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272709641) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272709752) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272710039) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272710079) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272710772) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51490473491/job/159272711548) |


## [Run #51489629701](https://github.com/sgl-project/sglang/actions/runs/51489629701)
- **分支**: `opt/b300-h3-ulysses-2wave-scatter`
- **总耗时**: 8.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51489629701

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.5min | 环境问题 | 日志被截断，未见具体错误，仅见测试日志产物仅178字节，疑似用例未实际执行或 setUpClass 阶段 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747715) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747716) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.5min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747726) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.5min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.9min | 其他 | 日志被截断，缺少实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747780) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.8min | 环境问题 | 日志被截断，未见具体错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747792) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传（178字节）和清理，无 Traceback/RuntimeError。退出码5通常对应 unittest errors，多为 setUpClass 中 sglang server 启动失败（如 host OOM/SIGKILL），需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747715

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的真实错误（如 setUpClass 阶段 server 启动失败），需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747716

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段可能含 Traceback/RuntimeError，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（退出码 5）。
  链接: https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747726

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行与 Traceback/退出码 5 相关日志，无法定位失败原因，需查看完整日志中 setUpClass/server 启动部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747762

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略部分才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747780

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段应含实际失败信息（如退出码5/setUpClass server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122747792

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122297703) |
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489629701/job/159122297798) |


## [Run #51489160112](https://github.com/sgl-project/sglang/actions/runs/51489160112)
- **分支**: `feat/ascend-minimax-remove-prefill-fia`
- **总耗时**: 26.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51489160112

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 25.2min | 其他 | 作业失败但日志中未见明确错误，仅显示上传了 diffusion-failures 产物，疑似多模态生成用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263763031) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被截断，可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part0-4）和清理步骤，无 Traceback/RuntimeError。需查看被省略的测试执行段确认退出码 5 对应的 setUpClass 或 server 启动错误。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263763031

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263764253) |
| multimodal-gen-test-4-npu-a3 (1) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263764588) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263764913) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765093) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765124) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765808) |
| multimodal-gen-test-1-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765871) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765877) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765905) |
| multimodal-gen-test-1-npu-a3 (1) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765955) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263765969) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263766015) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 24.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263766154) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263766247) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 42.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263766657) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263766936) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263767237) |
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51489160112/job/159263843171) |


## [Run #51486703791](https://github.com/sgl-project/sglang/actions/runs/51486703791)
- **分支**: `split50156/hicache-mamba-load-block-quota`
- **总耗时**: 7.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51486703791

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.6min | 环境问题 | 日志被截断，仅见 artifact 上传与清理，未见真实错误；退出码5提示 unittest errors，疑为 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937597) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937673) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937695) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.6min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937740) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937747) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅为 runner 初始化、artifact 上传和 post-job 清理，无 Traceback/RuntimeError。退出码5表示 unittest 存在 errors，常见于 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937597

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传（743字节）及 post job cleanup，均正常；中间省略段可能含真实错误，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937673

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post job 清理，均正常；失败原因位于省略的中间段，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937695

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段才可能含 Traceback/退出码 5 等真实错误，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937740

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段可能含真实失败原因（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937747

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112498494) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112512526) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486703791/job/159112937707) |


## [Run #51481894263](https://github.com/sgl-project/sglang/actions/runs/51481894263)
- **分支**: `qfv/shared-read-weight-loader`
- **总耗时**: 8.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51481894263

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.8min | 环境问题 | 日志被截断，未见真实错误，仅见 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228314) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228391) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.4min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228429) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.5min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228442) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228478) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段应含实际失败信息（如 setUpClass 启动 server 失败或退出码 5），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228314

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228391

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；失败原因位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228429

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段才可能含 Traceback/退出码 5 的用例失败信息，无法据此判定具体原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228442

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行结果，缺少 Traceback/RuntimeError 等真实错误，无法判断是环境、代码还是性能问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228478

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159096766497) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159096775062) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51481894263/job/159097228526) |


## [Run #51480637658](https://github.com/sgl-project/sglang/actions/runs/51480637658)
- **分支**: `qfv/shared-read-weight-loader`
- **总耗时**: 8.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51480637658

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.2min | 环境问题 | 日志被截断，未见真实报错，仅见 artifact 上传与清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904291) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.4min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904346) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.2min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904352) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.4min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904357) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904363) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError；中间省略段可能含退出码 5 的 setUpClass 启动失败，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904291

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段可能含 Traceback/RuntimeError，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904346

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志才能判断是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904352

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需查看完整日志或 selected-test-logs artifact 才能定位 setUpClass 阶段 server 启动失败的具体原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904357

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904363

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092388445) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092388615) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51480637658/job/159092904333) |


## [Run #51474150084](https://github.com/sgl-project/sglang/actions/runs/51474150084)
- **分支**: `dev/dlal/flashinfer-availability-guards`
- **总耗时**: 9.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51474150084

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754719) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.1min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理等正常收尾步骤。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754731) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.2min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754754) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.2min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754758) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.0min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754911) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均正常；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754719

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，缺少 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754731

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行段与 Traceback/退出码信息，无法判断是 server 启动失败还是其他原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754754

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段可能含 Traceback/退出码 5，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754758

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略部分未包含 Traceback/RuntimeError/退出码等关键错误，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754911

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071057015) |
| Recommend tests from coverage | 1.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071074178) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51474150084/job/159071754976) |


## [Run #51471989661](https://github.com/sgl-project/sglang/actions/runs/51471989661)
- **分支**: `dev/dlal/flashinfer-availability-guards`
- **总耗时**: 14.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51471989661

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505138) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505223) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505138

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505223

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159063772983) |
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159063773166) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505104) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505111) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505133) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51471989661/job/159064505178) |


## [Run #51471067424](https://github.com/sgl-project/sglang/actions/runs/51471067424)
- **分支**: `dev/dlal/flashinfer-availability-guards`
- **总耗时**: 6.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51471067424

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.3min | 其他 | 全部101个测试用例均通过后，作业被外部取消（The operation was canceled），非测试失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159060410526) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.0min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016075) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.9min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016159) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.8min | 其他 | 日志被截断，未见真实错误信息，仅显示测试日志产物上传成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016177) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.0min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016196) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.8min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016228) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.0min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016601) |

- **extra-a-test-npu**: 日志显示101/101用例全部OK，随后出现##[error]The operation was canceled，属于作业被取消（可能超时或手动/并发取消），并非代码或环境错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159060410526

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；中间省略部分未见 Traceback，推测 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）导致退出码 5，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016075

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，最可能是 setUpClass 阶段 server 启动失败（如 host OOM 或进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016159

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传（178字节）和清理，缺少 Traceback/RuntimeError 等关键错误；需查看被省略的中间日志或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016177

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016196

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段未包含 Traceback/RuntimeError 等真实错误，无法判断退出码 5 的具体来源。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016228

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，说明测试脚本未产出日志即失败，疑似 setUpClass 阶段 server 启动失败（如 host OOM/SIGKILL），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159061016601

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51471067424/job/159060410575) |


## [Run #51466070028](https://github.com/sgl-project/sglang/actions/runs/51466070028)
- **分支**: `dev/dlal/oot-small-dspark`
- **总耗时**: 11.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51466070028

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.3min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51466070028/job/159043963639) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；缺少实际测试执行与退出码 5 的 Traceback，无法定位具体失败原因，需查看完整日志中 setUpClass/server 启动部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/51466070028/job/159043963639

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51466070028/job/159043518911) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51466070028/job/159043550134) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51466070028/job/159043963657) |


## [Run #51462162287](https://github.com/sgl-project/sglang/actions/runs/51462162287)
- **分支**: `refactor/batch-execution-device`
- **总耗时**: 14.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51462162287

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159032300689) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为正常步骤（下载 action、上传 selected-test-logs、post cleanup），无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159032300689

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159031815404) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159031815535) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159032300507) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159032300567) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159032300577) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159032300642) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51462162287/job/159032300656) |


## [Run #51397569427](https://github.com/sgl-project/sglang/actions/runs/51397569427)
- **分支**: `perf/pyav-video-encoding`
- **总耗时**: 36.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51397569427

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 28.5min | 其他 | 作业日志被截断，未见真实错误，仅显示上传了 diffusion-failures 产物，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812879622) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中段被省略，可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part0-2）和清理步骤，无 Traceback/RuntimeError/退出码信息，需查看完整日志确认。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812879622

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158808762867) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158808762868) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388509) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388559) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388572) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388597) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388687) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388694) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388773) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158809388826) |
| multimodal-gen-test-1-npu-a3 (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812879517) |
| multimodal-gen-test-1-npu-a3 (1) | 24.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812879686) |
| multimodal-gen-test-4-npu-a3 (1) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812879749) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812880299) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 25.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812880354) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812880388) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812880446) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51397569427/job/158812880472) |


## [Run #51223974540](https://github.com/sgl-project/sglang/actions/runs/51223974540)
- **分支**: `inkling2-rocm-verify-attn-t2`
- **总耗时**: 20.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51223974540

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.1min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641705) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段可能含 Traceback/退出码 5，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641705

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372171954) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372172145) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641587) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641599) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641692) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641702) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51223974540/job/159372641724) |


---
*Auto-generated by ci_monitor.py*