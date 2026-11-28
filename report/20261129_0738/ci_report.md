# NPU CI 执行监控（2026-11-28）
**生成时间**: 2026-11-29 07:13
**统计窗口**: 按 run **完成时间**（北京时间 2026-11-28 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 21

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 194 个 | 失败 51 个 | 成功 Job 平均耗时 13.3min
- **Run 执行情况**: 成功 4 个 | 失败 17 个 | 成功 Run 平均耗时 19.0min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / run (0) | 67.8min | #46071138398 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140750036825) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 51.1min | #46098371400 | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920679186) |
| extra-b-test-2-npu-a3 / run (0) | 41.5min | #46071138398 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284369) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 40.1min | #46098371400 | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677568) |
| extra-b-test-1-npu-a3 / run (1) | 39.1min | #46071138398 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284275) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 39.1min | #45979471374 | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140915374935) |
| extra-b-test-1-npu-a3 / run (0) | 38.2min | #46071138398 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284208) |
| extra-b-test-2-npu-a3 / run (1) | 38.1min | #46071138398 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284193) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 31.5min | #46121771509 | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140914369066) |
| multimodal-gen-test-4-npu-a3 (0) | 29.2min | #46071138398 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284114) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (1) | 40.5min | #46143784032 | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660739) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 37.1min | #45979471374 | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140915374885) |
| multimodal-gen-test-4-npu-a3 (0) | 36.5min | #46143784032 | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660637) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.5min | #45967418334 | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711190) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.2min | #46118284526 | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689279) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 33.7min | #45851761026 | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102963) |
| multimodal-gen-test-4-npu-a3 (0) | 26.8min | #46097855035 | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945419) |
| multimodal-gen-test-4-npu-a3 (0) | 26.7min | #46104450034 | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969942) |
| multimodal-gen-test-1-npu-a3 (0) | 24.9min | #46143784032 | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660603) |
| extra-b-test-16-npu-a3 / run (0) | 24.0min | #46071138398 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284303) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 20 | 11 | 6 | 3 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140914369018)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689279)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140915374885)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711165)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711190) |
| extra-b-test-16-npu-a3 / run (0) | 16 | 10 | 4 | 2 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214348)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649202)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393318)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284303) |
| multimodal-gen-test-1-npu-a3 (0) | 5 | 1 | 4 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660603)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724975)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969959)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945574) |
| multimodal-gen-test-4-npu-a3 (0) | 10 | 6 | 4 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660637)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724970)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969942)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945419) |
| extra-b-test-8-npu-a3 / run (0) | 15 | 11 | 2 | 2 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649178)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393311) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 14 | 10 | 2 | 2 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140830258644)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102909) |
| extra-b-test-4-npu-a3 / run (1) | 17 | 13 | 2 | 1 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975659)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649189) |
| multimodal-gen-test-4-npu-a3 (1) | 10 | 8 | 2 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660739)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724996) |
| extra-b-test-2-npu-a3 / run (0) | 18 | 15 | 2 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975745)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970122) |
| extra-b-test-4-npu-a3 / run (0) | 17 | 14 | 1 | 1 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393288) |
| multimodal-gen-test-1-npu-a3 (1) | 5 | 4 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923725040) |
| extra-b-test-2-npu-a3 / run (1) | 18 | 16 | 0 | 1 | 1 | - |
| extra-b-test-1-npu-a3 / run (0) | 17 | 15 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975818) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `wan2_1_t2v_1.3b_1_npu` | 4 | 1 | 3 | [multimodal-gen-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660603)<br>[multimodal-gen-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969959)<br>[multimodal-gen-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945574) |
| `wan2_2_t2v_14b_w8a8_2npu` | 4 | 1 | 3 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660637)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969942)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945419) |
| `npu_moonlight_16b_a3b_bf16_1p_gsm8k.py` | 5 | 2 | 3 | [extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689279)<br>[extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711190)<br>[extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102963) |
| `ltx_2_ti2va_2npu` | 5 | 3 | 2 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660739)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724996) |
| `mova_360p_ti2va_2npu` | 4 | 3 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660637) |
| `npu_speculative_moe_a2a_backend.py` | 10 | 9 | 1 | [extra-b-test-16-npu-a3 / run (0)](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284303) |
| `npu_dp_attention.py` | 14 | 13 | 1 | [extra-b-test-4-npu-a3 / run (0)](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393288) |
| `npu_deepseek_v4_flash_w8a8_8p_gpqa.py` | 5 | 4 | 1 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140830258644) |
| `npu_glm5_top64_pruned_bf16_8p_gsm8k.py` | 7 | 6 | 1 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102909) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #46143784032<br>[#51146 [Perf] [NVIDIA] allreduce: Stop auto-enabling FlashInfer AllReduce Fusion on SM90](https://github.com/sgl-project/sglang/pull/51146) | `main` | 75.1min | 3 | multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46143784032) |
| #46071138398<br>[#53650 [DONT MERGE] Test branch for release v1.0](https://github.com/sgl-project/sglang/pull/53650) | `release/v1.0.0` | 74.2min | 1 | extra-b-test-16-npu-a3 / run (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46071138398) |
| #46128596400<br>[#52774 [Feat] [NPU] dsa: Support RoPE0 C8 KV cache for GLM-5.3 Flash](https://github.com/sgl-project/sglang/pull/52774) | `codex/npu-fp8-main-kv` | 72.8min | 3 | extra-b-test-4-npu-a3 / run (1), extra-b-test-2-npu-a3 / run (0), extra-b-test-1-npu-a3 / run (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46128596400) |
| #45979471374<br>[#52774 [Feat] [NPU] dsa: Support RoPE0 C8 KV cache for GLM-5.3 Flash](https://github.com/sgl-project/sglang/pull/52774) | `codex/npu-fp8-main-kv` | 68.9min | 1 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/45979471374) |
| #46118284526<br>[#53084 [Fix] [Ascend] hicache: Prewarm DeepSeek-V4 AiCPU kernels before Mooncake L3 setup](https://github.com/sgl-project/sglang/pull/53084) | `mooncake1125` | 62.4min | 1 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46118284526) |
| #45967418334<br>[#53530 [Perf] [NPU] mem-cache: Use AscendC scatter for MLA cache writes](https://github.com/sgl-project/sglang/pull/53530) | `feat/npu-scatter-ascendc` | 61.9min | 2 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3, extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/45967418334) |
| #46121771509<br>[#49341 [Feat] NPU: support shared-expert fusion across MoE A2A backends](https://github.com/sgl-project/sglang/pull/49341) | `feat/npu-none-shared-experts-fusion` | 60.6min | 1 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46121771509) |
| #46104450034 | `sgl-kernel-npu-refactor` | 59.7min | 3 | multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / run (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46104450034) |
| #45851761026<br>[#53399 [Fix] [NPU] mtp: Fix MTP decode crash for GLM5.2](https://github.com/sgl-project/sglang/pull/53399) | `decode_graph_mtp_pr2` | 57.3min | 2 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3, extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/45851761026) |
| #46098371400<br>[#50975 [Feat] [NPU] moe: Support lplb on npu](https://github.com/sgl-project/sglang/pull/50975) | `lplb` | 56.2min | 2 | extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3, extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46098371400) |
| #46094562312<br>[#50975 [Feat] [NPU] moe: Support lplb on npu](https://github.com/sgl-project/sglang/pull/50975) | `lplb` | 51.1min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46094562312) |
| #46126779952<br>[#53723 [Fix] [NPU] diffusion: Refresh Wan GT for BF16 UMT5](https://github.com/sgl-project/sglang/pull/53723) | `wan_ci_fix` | 43.5min | 4 | multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46126779952) |
| #46128327355<br>[#53530 [Perf] [NPU] mem-cache: Use AscendC scatter for MLA cache writes](https://github.com/sgl-project/sglang/pull/53530) | `feat/npu-scatter-ascendc` | 41.9min | 1 | extra-b-test-16-npu-a3 / run (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46128327355) |
| #46127706768 | `dsv4_perf_fix` | 29.8min | 3 | extra-b-test-8-npu-a3 / run (0), extra-b-test-4-npu-a3 / run (1), extra-b-test-16-npu-a3 / run (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46127706768) |
| #46120726117 | `dsv4_perf_fix` | 28.7min | 3 | extra-b-test-4-npu-a3 / run (0), extra-b-test-8-npu-a3 / run (0), extra-b-test-16-npu-a3 / run (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46120726117) |
| #46097855035<br>[#53668 [CI] [NPU] docker: Bump sgl-kernel NPU tag to 2026.11.0.post17](https://github.com/sgl-project/sglang/pull/53668) | `main` | 27.8min | 2 | multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46097855035) |
| #46115828652<br>[#53323 [Feat] [NPU] kimi-k3.1: Support DSA cache layer splitting and prefetch](https://github.com/sgl-project/sglang/pull/53323) | `feat/kimi-k31-ascend-dsa-cache-layer-split` | 9.7min | 6 | extra-b-test-1-npu-a3 / run (0), extra-b-test-2-npu-a3 / run (1), extra-b-test-2-npu-a3 / run (0), extra-b-test-1-npu-a3 / run (1), extra-b-test-4-npu-a3 / run (1), extra-b-test-4-npu-a3 / run (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46115828652) |

---


## [Run #46143784032](https://github.com/sgl-project/sglang/actions/runs/46143784032)
- **分支**: `main`
- **总耗时**: 75.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46143784032

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-1-npu-a3 (0) | 24.9min | 环境问题 | 多模态生成测试用例执行失败，上传了 diffusion-failures 产物，疑似 server 启动失败导致 unittest errors | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660603) |
| multimodal-gen-test-4-npu-a3 (0) | 36.5min | 其他 | 多模态生成测试失败，失败产物已上传，但日志省略了具体错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660637) |
| multimodal-gen-test-4-npu-a3 (1) | 40.5min | 其他 | 多模态生成测试失败，失败产物已上传，但日志省略部分未显示具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660739) |

- **multimodal-gen-test-1-npu-a3 (0)**: 日志显示作业运行约24分钟后上传 diffusion-failures-npu-1-part0-1.zip 失败产物，说明测试用例失败。结合退出码5语义，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），需查看产物中的 Traceback 确认。
  - 失败用例: wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660603

- **multimodal-gen-test-4-npu-a3 (0)**: 作业退出码5表示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM、进程被SIGKILL）。日志中间部分被省略，未显示真实Traceback，需查看上传的diffusion-failures-npu-2-part0-1.zip产物确认具体错误。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660637

- **multimodal-gen-test-4-npu-a3 (1)**: 作业退出码5表示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM、进程被SIGKILL）。日志中间省略，未见Traceback，需查看上传的diffusion-failures产物确认具体异常。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660739

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140975362621) |
| multimodal-gen-test-1-npu-a3 (1) | 27.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660601) |
| extra-b-test-8-npu-a3 / run (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660749) |
| extra-b-test-2-npu-a3 / run (1) | 26.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660753) |
| extra-b-test-16-npu-a3 / run (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660781) |
| extra-b-test-2-npu-a3 / run (0) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660800) |
| extra-b-test-4-npu-a3 / run (1) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660803) |
| extra-b-test-1-npu-a3 / run (0) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660818) |
| extra-b-test-1-npu-a3 / run (1) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660827) |
| extra-b-test-4-npu-a3 / run (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140976660841) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140983470540) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140983470560) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140983470590) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140983470616) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 20.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140988684585) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 20.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46143784032/job/140988684598) |


## [Run #46128596400](https://github.com/sgl-project/sglang/actions/runs/46128596400)
- **分支**: `codex/npu-fp8-main-kv`
- **总耗时**: 72.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46128596400

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / run (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975567) |
| extra-b-test-4-npu-a3 / run (1) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975659) |
| extra-b-test-2-npu-a3 / run (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975745) |
| extra-b-test-8-npu-a3 / run (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975780) |
| extra-b-test-1-npu-a3 / run (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975818) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140930815864) |
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140930815915) |
| multimodal-gen-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975481) |
| multimodal-gen-test-4-npu-a3 (0) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975484) |
| extra-b-test-4-npu-a3 / run (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975697) |
| extra-b-test-2-npu-a3 / run (1) | 26.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975707) |
| extra-b-test-1-npu-a3 / run (1) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128596400/job/140931975787) |


## [Run #46128327355](https://github.com/sgl-project/sglang/actions/runs/46128327355)
- **分支**: `feat/npu-scatter-ascendc`
- **总耗时**: 41.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46128327355

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / run (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214348) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140928252440) |
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140928252469) |
| multimodal-gen-test-4-npu-a3 (0) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214298) |
| multimodal-gen-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214311) |
| extra-b-test-2-npu-a3 / run (1) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214390) |
| extra-b-test-1-npu-a3 / run (0) | 20.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214429) |
| extra-b-test-4-npu-a3 / run (1) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214434) |
| extra-b-test-4-npu-a3 / run (0) | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214463) |
| extra-b-test-8-npu-a3 / run (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214469) |
| extra-b-test-2-npu-a3 / run (0) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214496) |
| extra-b-test-1-npu-a3 / run (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46128327355/job/140929214507) |


## [Run #46127706768](https://github.com/sgl-project/sglang/actions/runs/46127706768)
- **分支**: `dsv4_perf_fix`
- **总耗时**: 29.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46127706768

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-8-npu-a3 / run (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649178) |
| extra-b-test-4-npu-a3 / run (1) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649189) |
| extra-b-test-16-npu-a3 / run (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649202) |




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140926545609) |
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140926545625) |
| extra-b-test-2-npu-a3 / run (1) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649144) |
| extra-b-test-2-npu-a3 / run (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649165) |
| extra-b-test-4-npu-a3 / run (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649167) |
| extra-b-test-1-npu-a3 / run (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649201) |
| extra-b-test-1-npu-a3 / run (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46127706768/job/140927649325) |


## [Run #46126779952](https://github.com/sgl-project/sglang/actions/runs/46126779952)
- **分支**: `wan_ci_fix`
- **总耗时**: 43.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46126779952

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724970) |
| multimodal-gen-test-1-npu-a3 (0) | 10.2min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724975) |
| multimodal-gen-test-4-npu-a3 (1) | 17.4min | 环境问题 | 日志中未见明确错误，但上传了 diffusion-failures 工件，推测测试用例失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724996) |
| multimodal-gen-test-1-npu-a3 (1) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923725040) |



- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，仅见工件上传成功及 Node.js 弃用警告，无 Traceback。结合工件名 diffusion-failures-npu-2-part1-2 判断为多模态生成测试失败，退出码 5 提示 unittest errors，可能为 setUpClass 阶段 server 启动失败，需查看完整日志确认。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923724996


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46126779952/job/140923431879) |


## [Run #46121771509](https://github.com/sgl-project/sglang/actions/runs/46121771509)
- **分支**: `feat/npu-none-shared-experts-fusion`
- **总耗时**: 60.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46121771509

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 5.9min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140914369018) |

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志显示测试执行后无/tmp/test-logs/*.log产物，退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看真实Traceback确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140914369018

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908068406) |
| extra-a-test-npu | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908068430) |
| extra-b-test-2-npu-a3 / run (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908528993) |
| extra-b-test-4-npu-a3 / run (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908528997) |
| extra-b-test-1-npu-a3 / run (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908529014) |
| extra-b-test-2-npu-a3 / run (1) | 25.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908529015) |
| extra-b-test-8-npu-a3 / run (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908529035) |
| extra-b-test-1-npu-a3 / run (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908529037) |
| extra-b-test-4-npu-a3 / run (1) | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908529074) |
| extra-b-test-16-npu-a3 / run (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140908529088) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140914369029) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140914369043) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 31.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46121771509/job/140914369066) |


## [Run #46120726117](https://github.com/sgl-project/sglang/actions/runs/46120726117)
- **分支**: `dsv4_perf_fix`
- **总耗时**: 28.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46120726117

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / run (0) | 10.5min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393288) |
| extra-b-test-8-npu-a3 / run (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393311) |
| extra-b-test-16-npu-a3 / run (0) | 16.9min | 环境问题 | 下载 GitHub Action 归档超时，导致作业在准备阶段失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393318) |

- **extra-b-test-4-npu-a3 / run (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393288


- **extra-b-test-16-npu-a3 / run (0)**: Runner 通过代理下载 actions/download-artifact 时多次超时（HttpClient 100秒超时），重试3次仍失败，报错 download has timed out，作业未进入测试执行阶段。
  链接: https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393318

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140919767719) |
| extra-a-test-npu | 2.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140919767741) |
| extra-b-test-2-npu-a3 / run (1) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393300) |
| extra-b-test-2-npu-a3 / run (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393301) |
| extra-b-test-4-npu-a3 / run (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393305) |
| extra-b-test-1-npu-a3 / run (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393324) |
| extra-b-test-1-npu-a3 / run (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46120726117/job/140920393325) |


## [Run #46118284526](https://github.com/sgl-project/sglang/actions/runs/46118284526)
- **分支**: `mooncake1125`
- **总耗时**: 62.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46118284526

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.2min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689279) |

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志被截断，未见具体Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL）。需查看上传的测试日志artifact确认真实错误。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689279

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140898302563) |
| extra-a-test-npu | 3.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140898302569) |
| multimodal-gen-test-4-npu-a3 (1) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006294) |
| multimodal-gen-test-4-npu-a3 (0) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006307) |
| extra-b-test-2-npu-a3 / run (1) | 23.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006339) |
| extra-b-test-1-npu-a3 / run (1) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006352) |
| extra-b-test-4-npu-a3 / run (1) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006363) |
| extra-b-test-4-npu-a3 / run (0) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006366) |
| extra-b-test-2-npu-a3 / run (0) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006370) |
| extra-b-test-8-npu-a3 / run (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006376) |
| extra-b-test-16-npu-a3 / run (0) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006377) |
| extra-b-test-1-npu-a3 / run (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140899006379) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 19.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689213) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689242) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46118284526/job/140904689404) |


## [Run #46115828652](https://github.com/sgl-project/sglang/actions/runs/46115828652)
- **分支**: `feat/kimi-k31-ascend-dsa-cache-layer-split`
- **总耗时**: 9.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46115828652

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / run (0) | 6.4min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375730) |
| extra-b-test-2-npu-a3 / run (1) | 6.3min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375732) |
| extra-b-test-2-npu-a3 / run (0) | 6.3min | 环境问题 | 日志中未见明确错误，作业在清理阶段结束，疑似测试脚本退出码5导致失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375746) |
| extra-b-test-1-npu-a3 / run (1) | 6.3min | 环境问题 | 日志被截断，无法看到真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375752) |
| extra-b-test-4-npu-a3 / run (1) | 6.3min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375764) |
| extra-b-test-4-npu-a3 / run (0) | 6.3min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375769) |

- **extra-b-test-1-npu-a3 / run (0)**: 作业日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375730

- **extra-b-test-2-npu-a3 / run (1)**: 可见部分显示测试日志已成功上传、post job cleanup 正常执行，无 Traceback 或退出码信息。失败点位于省略的中间段，需结合完整日志确认是否为 server 启动失败（退出码5）或 OOM。
  链接: https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375732

- **extra-b-test-2-npu-a3 / run (0)**: 日志被截断，仅见 artifact 上传与 post job cleanup，无 Traceback。按背景知识，退出码5多为 setUpClass 阶段 sglang server 启动失败（host OOM 或进程被 SIGKILL），需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375746

- **extra-b-test-1-npu-a3 / run (1)**: 日志仅显示artifact上传和清理阶段，缺少测试执行与Traceback部分。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375752

- **extra-b-test-4-npu-a3 / run (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375764

- **extra-b-test-4-npu-a3 / run (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140891375769

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140890814478) |
| extra-a-test-npu | 2.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46115828652/job/140890814510) |


## [Run #46104450034](https://github.com/sgl-project/sglang/actions/runs/46104450034)
- **分支**: `sgl-kernel-npu-refactor`
- **总耗时**: 59.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46104450034

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 26.7min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 工件，但日志省略了具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969942) |
| multimodal-gen-test-1-npu-a3 (0) | 15.2min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 产物，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969959) |
| extra-b-test-16-npu-a3 / run (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970031) |
| extra-b-test-4-npu-a3 / run (0) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970078) |
| extra-b-test-2-npu-a3 / run (0) | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970122) |
| extra-b-test-4-npu-a3 / run (1) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970157) |
| extra-b-test-2-npu-a3 / run (1) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970184) |
| extra-b-test-8-npu-a3 / run (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970223) |

- **multimodal-gen-test-4-npu-a3 (0)**: 作业退出码非0，上传了 diffusion-failures-npu-2-part0-2.zip 失败工件，说明测试用例执行失败；但中间日志被省略，未见 Traceback/RuntimeError，无法确认是 server 启动失败还是精度/性能问题，需查看完整日志与工件。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969942

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中段被省略，仅见上传 diffusion-failures-npu-1-part0-2.zip 失败产物，作业以非零退出码结束。结合退出码 5 约定，最可能是 setUpClass 时 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看省略段 Traceback 确认。
  - 失败用例: wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969959







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 2.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935306031) |
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935306035) |
| multimodal-gen-test-4-npu-a3 (1) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969957) |
| multimodal-gen-test-1-npu-a3 (1) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935969958) |
| extra-b-test-1-npu-a3 / run (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970024) |
| extra-b-test-1-npu-a3 / run (1) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46104450034/job/140935970085) |


## [Run #46098371400](https://github.com/sgl-project/sglang/actions/runs/46098371400)
- **分支**: `lplb`
- **总耗时**: 56.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46098371400

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.4min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，作业失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140933199988) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.2min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，作业失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140933200013) |

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明 perf 测试脚本未正常执行或提前退出，未产生日志；结合退出码 5 提示 unittest errors，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140933199988

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明 perf 测试脚本未正常执行或提前退出，未生成日志；结合退出码 5 常见于 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看被省略的中间日志确认真实 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140933200013

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-b-test-2-npu-a3 / run (1) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677367) |
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677372) |
| extra-a-test-npu | 3.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677386) |
| extra-b-test-8-npu-a3 / run (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677444) |
| extra-b-test-16-npu-a3 / run (0) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677474) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 40.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677568) |
| extra-b-test-1-npu-a3 / run (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677599) |
| extra-b-test-1-npu-a3 / run (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677685) |
| extra-b-test-4-npu-a3 / run (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677745) |
| extra-b-test-4-npu-a3 / run (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677867) |
| extra-b-test-2-npu-a3 / run (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920677930) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920678987) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 51.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46098371400/job/140920679186) |


## [Run #46097855035](https://github.com/sgl-project/sglang/actions/runs/46097855035)
- **分支**: `main`
- **总耗时**: 27.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46097855035

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 26.8min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 产物，疑似 server 启动失败导致用例 error | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945419) |
| multimodal-gen-test-1-npu-a3 (0) | 13.6min | 环境问题 | 多模态生成测试失败，上传了 diffusion-failures 工件，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945574) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946166) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946181) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946189) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被截断，未见具体 Traceback；作业退出前上传了 diffusion-failures-npu-2-part0-3.zip 失败产物，结合退出码 5 推断为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题，需查看产物中真实错误确认。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945419

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中间省略部分应含真实错误；作业退出码 5 表示 unittest 存在 errors，最常见为 setUpClass 阶段 sglang server 启动失败（host OOM 或进程被 SIGKILL）。日志末尾仅显示上传 diffusion-failures-npu-1-part0-3.zip 工件，说明测试用例执行出错，需查看该工件及省略段 Traceback 确认。
  - 失败用例: wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845945574




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-b-test-2-npu-a3 / run (1) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946292) |
| multimodal-gen-test-4-npu-a3 (1) | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946406) |
| multimodal-gen-test-1-npu-a3 (1) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946427) |
| extra-a-test-npu | 2.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946441) |
| extra-b-test-8-npu-a3 / run (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946474) |
| extra-b-test-16-npu-a3 / run (0) | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946477) |
| extra-b-test-2-npu-a3 / run (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946571) |
| extra-b-test-1-npu-a3 / run (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946702) |
| extra-b-test-1-npu-a3 / run (1) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946803) |
| extra-b-test-4-npu-a3 / run (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845946864) |
| extra-b-test-4-npu-a3 / run (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845947020) |
| Recommend tests from coverage | 2.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46097855035/job/140845968788) |


## [Run #46094562312](https://github.com/sgl-project/sglang/actions/runs/46094562312)
- **分支**: `lplb`
- **总耗时**: 51.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46094562312

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.5min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140830258644) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140830258648) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140830258644


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 2.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823125570) |
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823125603) |
| extra-b-test-16-npu-a3 / run (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823791898) |
| extra-b-test-1-npu-a3 / run (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823791950) |
| extra-b-test-2-npu-a3 / run (1) | 24.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823791960) |
| extra-b-test-8-npu-a3 / run (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823791967) |
| extra-b-test-2-npu-a3 / run (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823791979) |
| extra-b-test-1-npu-a3 / run (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823791983) |
| extra-b-test-4-npu-a3 / run (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823792070) |
| extra-b-test-4-npu-a3 / run (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140823792090) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46094562312/job/140830258681) |


## [Run #46071138398](https://github.com/sgl-project/sglang/actions/runs/46071138398)
- **分支**: `release/v1.0.0`
- **总耗时**: 74.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46071138398

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / run (0) | 24.0min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284303) |

- **extra-b-test-16-npu-a3 / run (0)**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_speculative_moe_a2a_backend.py, npu_speculative_moe_a2a_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284303

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 2.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140748318691) |
| sgl-router-build-aarch64 / Build sgl-router | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140748384593) |
| multimodal-gen-test-1-npu-a3 (1) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284067) |
| multimodal-gen-test-1-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284078) |
| multimodal-gen-test-4-npu-a3 (0) | 29.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284114) |
| multimodal-gen-test-4-npu-a3 (1) | 25.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284124) |
| extra-b-test-8-npu-a3 / run (0) | 20.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284134) |
| extra-b-test-2-npu-a3 / run (1) | 38.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284193) |
| extra-b-test-1-npu-a3 / run (0) | 38.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284208) |
| extra-b-test-1-npu-a3 / run (1) | 39.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284275) |
| extra-b-test-2-npu-a3 / run (0) | 41.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140749284369) |
| extra-b-test-4-npu-a3 / run (0) | 67.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140750036825) |
| extra-b-test-4-npu-a3 / run (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46071138398/job/140750036837) |


## [Run #45979471374](https://github.com/sgl-project/sglang/actions/runs/45979471374)
- **分支**: `codex/npu-fp8-main-kv`
- **总耗时**: 68.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/45979471374

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 37.1min | 环境问题 | Git 拉取代码时 CDN 服务返回 HTTP 500，重试三次均失败，导致 checkout 步骤失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140915374885) |

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: git fetch 通过内部 git-cdn-service 拉取 PR 合并提交时持续返回 HTTP 500（error reading section header 'shallow-info'），重试 3 次仍失败，退出码 128，作业在 checkout 阶段即中止，未进入测试执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140915374885

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140908767772) |
| Recommend tests from coverage | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140908767773) |
| multimodal-gen-test-4-npu-a3 (1) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502031) |
| multimodal-gen-test-4-npu-a3 (0) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502046) |
| extra-b-test-8-npu-a3 / run (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502129) |
| extra-b-test-1-npu-a3 / run (1) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502138) |
| extra-b-test-16-npu-a3 / run (0) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502153) |
| extra-b-test-4-npu-a3 / run (1) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502156) |
| extra-b-test-1-npu-a3 / run (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502167) |
| extra-b-test-2-npu-a3 / run (0) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502178) |
| extra-b-test-4-npu-a3 / run (0) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502183) |
| extra-b-test-2-npu-a3 / run (1) | 23.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140909502203) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 39.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140915374935) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45979471374/job/140915374998) |


## [Run #45967418334](https://github.com/sgl-project/sglang/actions/runs/45967418334)
- **分支**: `feat/npu-scatter-ascendc`
- **总耗时**: 61.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/45967418334

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 10.0min | 日志下载失败 | 日志下载 HTTP 404 | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711165) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 16.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711189) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.5min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711190) |



- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志中段省略，仅见artifact上传成功与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看被省略的测试日志确认。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140915711190

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 2.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140909865012) |
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140909865024) |
| multimodal-gen-test-4-npu-a3 (1) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537229) |
| multimodal-gen-test-4-npu-a3 (0) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537251) |
| extra-b-test-4-npu-a3 / run (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537315) |
| extra-b-test-4-npu-a3 / run (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537318) |
| extra-b-test-1-npu-a3 / run (1) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537330) |
| extra-b-test-2-npu-a3 / run (0) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537341) |
| extra-b-test-16-npu-a3 / run (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537348) |
| extra-b-test-8-npu-a3 / run (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537356) |
| extra-b-test-1-npu-a3 / run (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537381) |
| extra-b-test-2-npu-a3 / run (1) | 22.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45967418334/job/140910537427) |


## [Run #45851761026](https://github.com/sgl-project/sglang/actions/runs/45851761026)
- **分支**: `decode_graph_mtp_pr2`
- **总耗时**: 57.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/45851761026

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 8.9min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102909) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 33.7min | 环境问题 | 精度测试用例执行失败，退出码5表示unittest存在errors，疑为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102963) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_glm5_top64_pruned_bf16_8p_gsm8k.py, npu_glm5_top64_pruned_bf16_8p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102909

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志中段被省略，仅见artifact上传成功与清理，未见具体Traceback。退出码5对应unittest errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看省略段日志确认真实异常。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102963

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 2.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140738731577) |
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140738731644) |
| extra-b-test-2-npu-a3 / run (1) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140739690848) |
| extra-b-test-4-npu-a3 / run (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140739690865) |
| extra-b-test-16-npu-a3 / run (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140739690868) |
| extra-b-test-4-npu-a3 / run (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140739690883) |
| extra-b-test-2-npu-a3 / run (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140739690919) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/45851761026/job/140746102940) |


---
*Auto-generated by ci_monitor.py*