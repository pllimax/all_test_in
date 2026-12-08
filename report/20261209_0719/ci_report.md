# NPU CI 执行监控（2026-12-08）
**生成时间**: 2026-12-09 07:19
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-08 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 210

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1232 个 | 失败 86 个 | 成功 Job 平均耗时 8.4min
- **Run 执行情况**: 成功 178 个 | 失败 32 个 | 成功 Run 平均耗时 17.3min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.6min | #47960980834 | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758823) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.0min | #48025348390 | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605305) |
| multimodal-gen-test-4-npu-a3 (0) | 30.2min | #48036962891 | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412168809) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 29.5min | #48018560988 | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326150) |
| multimodal-gen-test-4-npu-a3 (0) | 28.9min | #48084985262 | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592065) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 28.6min | #48036962891 | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412170626) |
| multimodal-gen-test-4-npu-a3 (0) | 28.1min | #48010181462 | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298519734) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.8min | #48010181462 | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687796) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.6min | #48030323131 | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215813) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 27.6min | #47836200889 | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993071) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 42.0min | #48002162458 | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302294) |
| multimodal-gen-test-4-npu-a3 (0) | 26.9min | #48005196881 | [job link](https://github.com/sgl-project/sglang/actions/runs/48005196881/job/147543631162) |
| multimodal-gen-test-4-npu-a3 (1) | 22.0min | #48084985262 | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592225) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 13.5min | #48084985262 | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593276) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.5min | #47754942701 | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835928) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.9min | #48036962891 | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169138) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.9min | #47960980834 | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758834) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.1min | #48012613457 | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376327) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.1min | #48010181462 | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520817) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | #47957638702 | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112184023) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 28 | 13 | 9 | 2 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593276)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169138)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605319)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376327)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520817) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 133 | 117 | 5 | 1 | 10 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359468354)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147298069502)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188823028)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091117)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/47927945769/job/147008939658) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 133 | 123 | 1 | 2 | 7 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324300) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 138 | 122 | 3 | 0 | 13 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324226)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704228)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866953) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 138 | 125 | 3 | 0 | 10 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731895)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463858)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844670) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 130 | 116 | 1 | 1 | 12 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326290) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 11 | 8 | 0 | 2 | 1 | - |
| multimodal-gen-test-4-npu-a3 (0) | 11 | 8 | 2 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317162143)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48005196881/job/147543631162) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 11 | 8 | 0 | 2 | 1 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 130 | 122 | 0 | 1 | 7 | - |
| multimodal-gen-test-4-npu-a3 (1) | 11 | 9 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592225) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 11 | 9 | 0 | 1 | 1 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 11 | 8 | 0 | 1 | 2 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_deepseek_v4_flash_w8a8_8p_gpqa.py` | 8 | 0 | 8 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593276)<br>[extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169138)<br>[extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605319) |
| `vision_backend_selection.py` | 13 | 8 | 5 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359468354)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147298069502)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188823028) |
| `test_attend_packed_segments_batched_matches_per_segment_calls` | 3 | 0 | 3 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359468354)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147298069502)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188823028) |
| `minimax_h3_t2va_2npu` | 7 | 5 | 2 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592225)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48005196881/job/147543631162) |
| `test_attend_packed_segments_matches_per_segment_calls` | 2 | 0 | 2 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091117)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47927945769/job/147008939658) |
| `npu_dp_attention.py` | 15 | 14 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866953) |
| `npu_glm5_top64_pruned_bf16_8p_gsm8k.py` | 8 | 7 | 1 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302294) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #48025348390<br>[#53474 [Perf] [NPU] dsv4.1: Fuse clipped INT8 MoE activation on A3- #20](https://github.com/sgl-project/sglang/pull/53474) | `swiglu-zpq` | 312.7min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48025348390) |
| #48018560988<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 305.7min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48018560988) |
| #48036962891<br>[#56311 [CI] [NPU] docker: Bump sgl-kernel NPU tag to 2026.12.0.post3](https://github.com/sgl-project/sglang/pull/56311) | `main` | 182.8min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48036962891) |
| #48002162458<br>[#49547 [Feat] [NPU] DSpark: GLM-5.2 support DSpark compact mode](https://github.com/sgl-project/sglang/pull/49547) | `feat/glm52-dspark-compact-main` | 50.8min | 2 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3, extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48002162458) |
| #47960980834<br>[#52849 [Feat] [NPU] DSpark: Enable DeepSeek V4.1 compact verify on Ascend A3 and A5](https://github.com/sgl-project/sglang/pull/52849) | `dsv41-a5-compact-summit` | 39.3min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47960980834) |
| #48012613457<br>[#49547 [Feat] [NPU] DSpark: GLM-5.2 support DSpark compact mode](https://github.com/sgl-project/sglang/pull/49547) | `feat/glm52-dspark-compact-main` | 39.2min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48012613457) |
| #48010181462<br>[#53221 [Refactor] [Ascend] deepseek-v4: Separate device layout and checkpoint handling from the shared model](https://github.com/sgl-project/sglang/pull/53221) | `dsv41-refactor-1126` | 38.3min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48010181462) |
| #48084985262<br>[#50330 [CI] [NPU] diffusion: Install MindIE-SD and switch the MiniMax-H3 T2VA test to RainFusion](https://github.com/sgl-project/sglang/pull/50330) | `feat/mindiesd-ci-integration` | 38.1min | 2 | multimodal-gen-test-4-npu-a3 (1), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48084985262) |
| #47836200889<br>[#52616 [Perf] [NPU] dcp: packed rank-major KV read, gather prime, and chunked context gathers](https://github.com/sgl-project/sglang/pull/52616) | `npu-dcp-packed-gather-prefetch` | 36.6min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47836200889) |
| #48005196881<br>[#53105 [Feat] [NPU] diffusion: Enable and optimize MiniMax-H3-Image on Ascend A3](https://github.com/sgl-project/sglang/pull/53105) | `npu/minimax-h3-image-adapter` | 35.9min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48005196881) |
| #48040629198<br>[#55774 [Perf] http_server: Cap torch intra-op threads in the tokenizer process](https://github.com/sgl-project/sglang/pull/55774) | `tokenizer-intra-op-threads` | 21.0min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48040629198) |
| #48044203009<br>[#55525 [Fix] multimodal: Preserve image tokens when appending to a session](https://github.com/sgl-project/sglang/pull/55525) | `codex/vlm-session-rootfix-1205` | 20.9min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48044203009) |
| #48020203275<br>[#53138 [Fix] hicache: Move HiCache and linker storage keys with every weight update](https://github.com/sgl-project/sglang/pull/53138) | `fix/storage-keys-follow-weight-updates` | 19.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48020203275) |
| #47927965037<br>[#55725 [Refactor] kimi-k3: Run multi-segment vision SDPA through sdpa_packed_segments](https://github.com/sgl-project/sglang/pull/55725) | `vit-kimi-segment-sdpa` | 17.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47927965037) |
| #48002045383<br>[#54381 [Refactor] dspark: Remove optimizations owned by the NVIDIA megakernel](https://github.com/sgl-project/sglang/pull/54381) | `dsv41-move/dspark-delete-moved` | 16.5min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48002045383) |
| #48021995578<br>[#56245 [Fix] session: Resume a streaming turn from a tracked state under spec decoding](https://github.com/sgl-project/sglang/pull/56245) | `lsyin/streaming-session-spec-state` | 15.7min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48021995578) |
| #47754942701<br>[#47859 [Feat] moe: Add Mooncake Elastic EP scale-up support](https://github.com/sgl-project/sglang/pull/47859) | `elastic-base` | 15.2min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47754942701) |
| #47957638702<br>[#51952 [Perf] scheduler: Send a finished request's final output before its KV release](https://github.com/sgl-project/sglang/pull/51952) | `final-output-first` | 14.0min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47957638702) |
| #48013703981<br>[#55671 [Perf] vision: Batch equal short segments in per-segment SDPA](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 13.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48013703981) |
| #47981094620<br>[#51372 [Deps] Upgrade to torch 2.15 / CUDA 13.4, with every wheel built in CI](https://github.com/sgl-project/sglang/pull/51372) | `em-dreyer/torch215-cu134` | 11.2min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47981094620) |
| #48061659824<br>[#55611 [Perf] multimodal: Send cached CPU features to the scheduler without a per-request copy](https://github.com/sgl-project/sglang/pull/55611) | `mm-cached-feature-shm-reuse` | 11.1min | 3 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48061659824) |
| #48022457146<br>[#54361 [Feat] speculative: Bind the DSpark round to a plugin runtime](https://github.com/sgl-project/sglang/pull/54361) | `dsv41-move/dspark-runtime-binding` | 10.8min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48022457146) |
| #47957035779<br>[#55462 [Perf] DFlash: Capture aux draft-KV append graphs at startup over decode buckets](https://github.com/sgl-project/sglang/pull/55462) | `yuwei/dflash-aux-graph-runner` | 10.8min | 4 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47957035779) |
| #48031896244<br>[#55671 [Perf] vision: Batch equal short segments in per-segment SDPA](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 9.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48031896244) |
| #47980499474<br>[#55671 [Perf] vision: Batch equal short segments in per-segment SDPA](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 9.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47980499474) |
| #48060120687<br>[#55611 [Perf] multimodal: Send cached CPU features to the scheduler without a per-request copy](https://github.com/sgl-project/sglang/pull/55611) | `mm-cached-feature-shm-reuse` | 9.2min | 4 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48060120687) |
| #47923748522<br>[#55936 [Refactor] models: Stop importing model modules from layers, runner, loader, and speculative code](https://github.com/sgl-project/sglang/pull/55936) | `lsyin/backend-pr06` | 7.9min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47923748522) |
| #47927945769<br>[#55725 [Refactor] kimi-k3: Run multi-segment vision SDPA through sdpa_packed_segments](https://github.com/sgl-project/sglang/pull/55725) | `vit-segment-sdpa` | 7.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47927945769) |
| #48009804896<br>[#55888 [Perf] startup: Read the checkpoint into the page cache during startup, read only the MTP draft's shards, and slim the Qwen4 weight load](https://github.com/sgl-project/sglang/pull/55888) | `qfv/fast-startup-main` | 7.5min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48009804896) |
| #47946543838<br>[#51742 [Fix] disaggregation: Refuse a PD peer with another metadata buffer layout](https://github.com/sgl-project/sglang/pull/51742) | `jiajun/pd-aux-layout-check` | 7.1min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47946543838) |
| #48062285167<br>[#56009 [Fix] mem_cache: Bound a decode's window rows by what retirement keeps](https://github.com/sgl-project/sglang/pull/56009) | `cheng/hot-fix/unified-window-lock-admission-price` | 6.9min | 7 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48062285167) |
| #48061369666<br>[#56009 [Fix] mem_cache: Bound a decode's window rows by what retirement keeps](https://github.com/sgl-project/sglang/pull/56009) | `cheng/hot-fix/unified-window-lock-admission-price` | 6.0min | 7 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48061369666) |

---


## [Run #48084985262](https://github.com/sgl-project/sglang/actions/runs/48084985262)
- **分支**: `feat/mindiesd-ci-integration`
- **总耗时**: 38.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48084985262

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188110) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188370) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188410) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188440) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188515) |
| multimodal-gen-test-4-npu-a3 (1) | 22.0min | 环境问题 | 多模态生成测试用例执行失败，退出码5表示unittest存在errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592225) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593008) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 13.5min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593276) |






- **multimodal-gen-test-4-npu-a3 (1)**: 日志中间省略部分应包含真实Traceback。退出码5为unittest errors，最常见原因是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL）。作业已上传diffusion-failures产物，需查看该artifact及省略日志确认具体异常。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592225


- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593276

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147543681664) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147543687181) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188316) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188602) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147544188644) |
| multimodal-gen-test-4-npu-a3 (0) | 28.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592065) |
| multimodal-gen-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592218) |
| multimodal-gen-test-1-npu-a3 (1) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547592304) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 23.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593153) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593359) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48084985262/job/147547593431) |


## [Run #48062285167](https://github.com/sgl-project/sglang/actions/runs/48062285167)
- **分支**: `cheng/hot-fix/unified-window-lock-admission-price`
- **总耗时**: 6.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48062285167

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.5min | 其他 | 作业被取消，非测试失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147463797525) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.8min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240067) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.7min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240075) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.4min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 sglang server 启动失败导致 unittest errors | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240157) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.6min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例未执行 | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240271) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.5min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240379) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.5min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240393) |

- **extra-a-test-npu**: 日志显示所有用例均通过（passed: true），随后出现 'The operation was canceled.'，说明作业被外部取消（如超时或手动取消），并非测试用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147463797525

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 无文件可上传，说明测试脚本未产出日志；结合退出码 5（unittest errors），最可能是 setUpClass 阶段 server 启动失败（如 host OOM 或进程被 SIGKILL），需查看中间省略部分的 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240067

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未见具体 Traceback，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240075

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出；结合退出码 5 与 setUpClass 启动失败常见原因，推测 server 启动阶段异常（如 OOM/SIGKILL），但日志中缺少 Traceback，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240157

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240271

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240379

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 与 setUpClass 启动失败常见原因，推测 server 启动异常（如 OOM/SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147464240393

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48062285167/job/147463813604) |


## [Run #48061659824](https://github.com/sgl-project/sglang/actions/runs/48061659824)
- **分支**: `mm-cached-feature-shm-reuse`
- **总耗时**: 11.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48061659824

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.9min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887812) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.9min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887830) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.9min | 环境问题 | 测试脚本退出码5，unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887985) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，未见Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887812

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887830

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，未见具体 Traceback；但退出码5表明 unittest 有 errors，最常见为 setUpClass 时 sglang server 启动失败（host OOM 或进程被 SIGKILL）。需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887985

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461457311) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461457493) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887883) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887915) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48061659824/job/147461887983) |


## [Run #48061369666](https://github.com/sgl-project/sglang/actions/runs/48061369666)
- **分支**: `cheng/hot-fix/unified-window-lock-admission-price`
- **总耗时**: 6.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48061369666

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 其他 | 作业被取消，日志中所有用例均通过，无失败用例。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460274868) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.9min | 环境问题 | 日志中未见明确错误，但用例退出码5提示setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719805) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719856) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.0min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传后正常清理，失败原因需结合省略部分确认 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719877) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.8min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719885) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.9min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719892) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.6min | 环境问题 | 测试日志文件未生成，测试用例未实际执行或提前失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719960) |

- **extra-a-test-npu**: 日志显示所有 NPU 单元测试 passed=true，随后出现 'The operation was canceled'，属于外部取消（如超时或手动取消），并非用例失败或代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460274868

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719805

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719856

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅显示 checkout、artifact 上传和 post job cleanup 正常完成，无 Traceback/RuntimeError。退出码 5 提示 unittest errors，可能为 setUpClass 中 sglang server 启动失败（如 OOM/SIGKILL），但具体错误在省略的中间日志中，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719877

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719885

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常结束；中间省略部分才可能含真实错误（如 setUpClass 中 server 启动失败、OOM 或 SIGKILL 导致退出码 5），需查看省略段 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719892

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码 5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致用例 error 而非正常执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460719960

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48061369666/job/147460274803) |


## [Run #48060120687](https://github.com/sgl-project/sglang/actions/runs/48060120687)
- **分支**: `mm-cached-feature-shm-reuse`
- **总耗时**: 9.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48060120687

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.0min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传后正常清理，失败原因需查看省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469416) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.0min | 环境问题 | 日志中未见测试执行细节，仅显示 artifact 上传与清理，失败原因被省略部分隐藏，无法定位具体错误 | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469464) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.1min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469518) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.0min | 环境问题 | 测试脚本退出码5，unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469593) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志仅显示 checkout、下载 action、上传 artifact 和 post job cleanup，均正常完成，无 Traceback 或退出码信息。失败点位于被省略的中间测试执行段，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）导致退出码 5。
  链接: https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469416

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中间被省略，可见部分只有 runner 初始化、action 下载、artifact 上传（423字节）和 post job 清理，没有 Traceback 或退出码信息。按背景知识，退出码5通常为 setUpClass 阶段 server 启动失败（如 host OOM/SIGKILL），但本段日志无法证实，需查看省略的测试执行段。
  链接: https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469464

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志止于 artifact 上传成功和 post-job 清理，缺少 unittest 报错、Traceback 或退出码 5 的上下文；需查看被省略的中间段与 selected-test-logs 产物确认是否 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469518

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，未见具体 Traceback；退出码5表示 unittest 有 errors，最常见为 setUpClass 时 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469593

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456019121) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456024556) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469404) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48060120687/job/147456469822) |


## [Run #48044203009](https://github.com/sgl-project/sglang/actions/runs/48044203009)
- **分支**: `codex/vlm-session-rootfix-1205`
- **总耗时**: 20.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48044203009

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.8min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731895) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码5，最可能是 setUpClass 时 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致 unittest 出现 errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731895

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401271550) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401271706) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731790) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731863) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731910) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731918) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48044203009/job/147401731977) |


## [Run #48040629198](https://github.com/sgl-project/sglang/actions/runs/48040629198)
- **分支**: `tokenizer-intra-op-threads`
- **总耗时**: 21.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48040629198

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463858) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463858

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147388969469) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147388969519) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463883) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463891) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463911) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48040629198/job/147389463981) |


## [Run #48036962891](https://github.com/sgl-project/sglang/actions/runs/48036962891)
- **分支**: `main`
- **总耗时**: 182.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48036962891

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.9min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169138) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169138

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 19.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412167022) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 20.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412168515) |
| multimodal-gen-test-4-npu-a3 (0) | 30.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412168809) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169014) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169111) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169112) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169153) |
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169259) |
| multimodal-gen-test-1-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169319) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169465) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412169727) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412170458) |
| multimodal-gen-test-4-npu-a3 (1) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412170558) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 28.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412170626) |
| multimodal-gen-test-1-npu-a3 (1) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412170802) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412170959) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412172872) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48036962891/job/147412173667) |


## [Run #48031896244](https://github.com/sgl-project/sglang/actions/runs/48031896244)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 9.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48031896244

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.9min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传成功与清理过程 | [job link](https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359468354) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志止于 artifact 上传成功和 post job cleanup，未出现 Traceback/RuntimeError 或退出码 5 的报错内容；失败原因需查看被省略的中间测试执行日志（如 setUpClass 中 server 启动失败）。
  - 失败用例: test_attend_packed_segments_batched_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359468354

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359039293) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359039381) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48031896244/job/147359468453) |


## [Run #48030323131](https://github.com/sgl-project/sglang/actions/runs/48030323131)
- **分支**: `main`
- **总耗时**: 57.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48030323131

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 55.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215753) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 50.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357268202) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 50.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357268337) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 50.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357268518) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147353782532) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147353816899) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215690) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215740) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215754) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215813) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215843) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215850) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147354215914) |
| multimodal-gen-test-4-npu-a3 (0) | 26.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357267453) |
| multimodal-gen-test-1-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357267513) |
| multimodal-gen-test-1-npu-a3 (1) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357267517) |
| multimodal-gen-test-4-npu-a3 (1) | 20.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357267613) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357268301) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48030323131/job/147357268339) |


## [Run #48026657999](https://github.com/sgl-project/sglang/actions/runs/48026657999)
- **分支**: `main`
- **总耗时**: 15.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48026657999

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260600) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260608) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260627) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260654) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260656) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260747) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260841) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 14.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147345260926) |
| multimodal-gen-test-4-npu-a3 (0) | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348586952) |
| multimodal-gen-test-1-npu-a3 (1) | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348587014) |
| multimodal-gen-test-4-npu-a3 (1) | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348587035) |
| multimodal-gen-test-1-npu-a3 (0) | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348587113) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348587976) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348588037) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348588047) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348588142) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 8.4min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147348588222) |


















### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147344833585) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48026657999/job/147344833678) |


## [Run #48025348390](https://github.com/sgl-project/sglang/actions/runs/48025348390)
- **分支**: `swiglu-zpq`
- **总耗时**: 312.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48025348390

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 10.4min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605319) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605319

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147336878305) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147336878444) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267808) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267839) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267845) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267852) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267878) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267909) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267942) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147337267954) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605305) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 20.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605477) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605507) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48025348390/job/147339605603) |


## [Run #48022457146](https://github.com/sgl-project/sglang/actions/runs/48022457146)
- **分支**: `dsv41-move/dspark-runtime-binding`
- **总耗时**: 10.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48022457146

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.0min | 环境问题 | 测试日志文件未生成，用例脚本异常退出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324226) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.9min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324300) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码 5 提示 unittest 存在 errors，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324226

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未生成日志，结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致用例未执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324300

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147326918635) |
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147326918671) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324198) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48022457146/job/147327324322) |


## [Run #48021995578](https://github.com/sgl-project/sglang/actions/runs/48021995578)
- **分支**: `lsyin/streaming-session-spec-state`
- **总耗时**: 15.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48021995578

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.7min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704228) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 与 setUpClass 启动失败常见原因，推测 server 启动异常（如 OOM/SIGKILL），但日志中未见明确 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704228

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325345770) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325345797) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704224) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704255) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704342) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704390) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48021995578/job/147325704441) |


## [Run #48020203275](https://github.com/sgl-project/sglang/actions/runs/48020203275)
- **分支**: `fix/storage-keys-follow-weight-updates`
- **总耗时**: 19.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48020203275

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.1min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844670) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致 unittest errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844670

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319390636) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319390733) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844557) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844618) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844715) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844729) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48020203275/job/147319844926) |


## [Run #48018560988](https://github.com/sgl-project/sglang/actions/runs/48018560988)
- **分支**: `UnlimitedOCR`
- **总耗时**: 305.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48018560988

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.9min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326290) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326348) |
| multimodal-gen-test-4-npu-a3 (0) | 4.3min | 环境问题 | 测试脚本未产生 diffusion-failures 目录，疑似用例执行阶段失败导致无产物上传 | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317162143) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317163026) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317163103) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317163119) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317163178) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317163635) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未捕获具体 Traceback，需查看更早的省略部分确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326290


- **multimodal-gen-test-4-npu-a3 (0)**: 日志显示 upload-artifact 未找到 diffusion-failures/ 路径，无产物上传；结合退出码 5 提示 unittest 存在 errors，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），但日志省略了真实 Traceback，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317162143






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147313910067) |
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147313910123) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326126) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 29.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326150) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326230) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326331) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326441) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147314326457) |
| multimodal-gen-test-4-npu-a3 (1) | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317162126) |
| multimodal-gen-test-1-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317162232) |
| multimodal-gen-test-1-npu-a3 (1) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48018560988/job/147317162401) |


## [Run #48013703981](https://github.com/sgl-project/sglang/actions/runs/48013703981)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 13.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48013703981

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.5min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传后正常清理，失败原因需查看省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147298069502) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；关键测试执行段被省略，无法定位真实 Traceback。若退出码为 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），需查看完整日志确认。
  - 失败用例: test_attend_packed_segments_batched_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147298069502

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147297735110) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147297743730) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48013703981/job/147298069510) |


## [Run #48012613457](https://github.com/sgl-project/sglang/actions/runs/48012613457)
- **分支**: `feat/glm52-dspark-compact-main`
- **总耗时**: 39.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48012613457

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.1min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376327) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376327

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295472367) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295486845) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815150) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815182) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815218) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815249) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 26.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815255) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815309) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815353) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147295815376) |
| multimodal-gen-test-4-npu-a3 (0) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298375899) |
| multimodal-gen-test-4-npu-a3 (1) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298375912) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376324) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376362) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376376) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48012613457/job/147298376455) |


## [Run #48010181462](https://github.com/sgl-project/sglang/actions/runs/48010181462)
- **分支**: `dsv41-refactor-1126`
- **总耗时**: 38.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48010181462

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.1min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520817) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520817

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296245913) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296245942) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687555) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687578) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687625) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687636) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687646) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687647) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687786) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147296687796) |
| multimodal-gen-test-4-npu-a3 (0) | 28.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298519734) |
| multimodal-gen-test-4-npu-a3 (1) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298519770) |
| multimodal-gen-test-1-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298519816) |
| multimodal-gen-test-1-npu-a3 (1) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298519842) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520465) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520539) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520549) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48010181462/job/147298520667) |


## [Run #48009804896](https://github.com/sgl-project/sglang/actions/runs/48009804896)
- **分支**: `qfv/fast-startup-main`
- **总耗时**: 7.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48009804896

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268423) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 环境问题 | 自托管 runner 的 k8s 容器执行失败，jobPod 未创建，测试未启动 | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268431) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.5min | 环境问题 | 自托管 runner 的容器实现失败，jobPod 未创建，测试未执行 | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268437) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268454) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 环境问题 | 作业在 checkout 后执行 k8s 索引脚本时异常退出，未进入测试阶段 | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268468) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 环境问题 | 测试日志文件未生成，用例脚本未产出任何日志，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268473) |


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 'Executing the custom container implementation failed' 和 'jobPod must be set - ensure prepareJob completed successfully'，说明 runner 的 k8s 容器准备阶段失败，测试脚本未执行，属基础设施/环境问题，需联系 runner 管理员。
  链接: https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268431

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 'Executing the custom container implementation failed' 和 'jobPod must be set'，说明 k8s 容器启动阶段失败，测试脚本未运行，属 runner/基础设施环境问题，需联系自托管 runner 管理员。
  链接: https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268437


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 checkout 成功后运行 /home/runner/k8s/index.js 即结束并清理孤儿进程，无测试输出与 Traceback，疑似 runner 环境或 k8s 脚本执行异常导致作业中断。
  链接: https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268468

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何 Traceback 或测试输出，说明测试脚本在 setUpClass 启动 sglang server 时即失败（可能 host OOM 或进程被 SIGKILL），退出码 5 对应 unittest errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147285268473

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147284900674) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48009804896/job/147284913496) |


## [Run #48005196881](https://github.com/sgl-project/sglang/actions/runs/48005196881)
- **分支**: `npu/minimax-h3-image-adapter`
- **总耗时**: 35.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48005196881

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 26.9min | 环境问题 | 多模态生成测试作业失败，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48005196881/job/147543631162) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中段被省略，仅见失败产物 diffusion-failures-npu-2-part0-2.zip 上传成功，未见具体 Traceback。按退出码 5 推断为 unittest errors，最常见原因是 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看省略段确认。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/48005196881/job/147543631162

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48005196881/job/147543047292) |
| multimodal-gen-test-4-npu-a3 (1) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48005196881/job/147543631192) |


## [Run #48002162458](https://github.com/sgl-project/sglang/actions/runs/48002162458)
- **分支**: `feat/glm52-dspark-compact-main`
- **总耗时**: 50.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48002162458

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 42.0min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302294) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 10.9min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302301) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 日志中间省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看上传的测试日志确认。
  - 失败用例: npu_glm5_top64_pruned_bf16_8p_gsm8k.py, npu_glm5_top64_pruned_bf16_8p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302294

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302301

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262026113) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262035718) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355202) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355229) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355254) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355303) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355314) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355317) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355331) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147262355364) |
| multimodal-gen-test-4-npu-a3 (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265301686) |
| multimodal-gen-test-4-npu-a3 (0) | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265301726) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302208) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302350) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002162458/job/147265302380) |


## [Run #48002045383](https://github.com/sgl-project/sglang/actions/runs/48002045383)
- **分支**: `dsv41-move/dspark-delete-moved`
- **总耗时**: 16.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48002045383

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866953) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866953

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259487034) |
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259487093) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866732) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866819) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866868) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259866962) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48002045383/job/147259867034) |


## [Run #47981094620](https://github.com/sgl-project/sglang/actions/runs/47981094620)
- **分支**: `em-dreyer/torch215-cu134`
- **总耗时**: 11.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47981094620

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.0min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传后正常清理，失败原因需结合被省略的中间日志确认 | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912785) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 环境问题 | 作业在 checkout 后执行 k8s 启动脚本时异常退出，未进入测试阶段 | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912797) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 环境问题 | 日志在 checkout 后运行 k8s 脚本时中断，未出现测试执行或错误堆栈，疑似 runner/容器环境异常导致作业提前终止。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912823) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.1min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912832) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅显示 checkout、下载 action、上传 selected-test-logs artifact（836 字节）及 post job cleanup，无 Traceback/RuntimeError。artifact 仅 836 字节说明测试日志极少，疑似 setUpClass 阶段 server 启动失败（如 host OOM/SIGKILL）导致退出码 5，但真实错误在被省略的中间日志中，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912785

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 checkout 完成后运行 /home/runner/k8s/index.js 即触发清理 orphan 进程并结束，无测试输出与 Traceback，疑似 runner/容器启动环境异常导致作业提前终止，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912797

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志仅到 Run '/home/runner/k8s/index.js' 及 Node 弃用警告，随后 Cleaning up orphan processes，无 unittest 输出或 Traceback，无法确认用例失败；推测为 runner 环境或 k8s 启动阶段异常退出。
  链接: https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912823

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅显示 runner 启动、下载 action、上传测试日志产物及清理，均正常。失败发生在被省略的中间测试阶段，需查看完整日志中的 Traceback/RuntimeError 才能定位；若退出码为 5，多为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912832

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190526510) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190541993) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912810) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47981094620/job/147190912887) |


## [Run #47980499474](https://github.com/sgl-project/sglang/actions/runs/47980499474)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 9.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47980499474

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.1min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188823028) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5对应unittest errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  - 失败用例: test_attend_packed_segments_batched_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188823028

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188563875) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188564317) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47980499474/job/147188823087) |


## [Run #47960980834](https://github.com/sgl-project/sglang/actions/runs/47960980834)
- **分支**: `dsv41-a5-compact-summit`
- **总耗时**: 39.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47960980834

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 12.9min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758834) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758834

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155286609) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155286703) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 26.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647100) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 26.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647108) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647120) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647137) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647206) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647217) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647218) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147155647274) |
| multimodal-gen-test-1-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758168) |
| multimodal-gen-test-4-npu-a3 (0) | 27.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758176) |
| multimodal-gen-test-1-npu-a3 (1) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758182) |
| multimodal-gen-test-4-npu-a3 (1) | 19.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758261) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758690) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758729) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758823) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 19.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47960980834/job/147157758849) |


## [Run #47957638702](https://github.com/sgl-project/sglang/actions/runs/47957638702)
- **分支**: `final-output-first`
- **总耗时**: 14.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47957638702

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.0min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112183955) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | 环境问题 | 日志中未见测试失败的具体错误信息，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112184023) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志被截断，仅见artifact上传和清理步骤，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112183955

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志首尾显示 runner 正常启动、下载 action、上传测试日志产物并清理，未出现 Traceback/RuntimeError。失败点位于省略的中间段，需查看完整日志或上传的 selected-test-logs 产物确认是否为 setUpClass 阶段 server 启动失败（退出码 5）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112184023

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147111776369) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147111796156) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112183942) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112183950) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112183964) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957638702/job/147112184054) |


## [Run #47957035779](https://github.com/sgl-project/sglang/actions/runs/47957035779)
- **分支**: `yuwei/dflash-aux-graph-runner`
- **总耗时**: 10.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47957035779

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.8min | 环境问题 | 测试脚本退出码5，unittest 出现 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091354) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.8min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091394) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.9min | 环境问题 | 日志中未见明确错误，作业在 artifact 上传后正常清理，失败原因需查看省略的测试执行段 | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091406) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.0min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091437) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，未见具体 Traceback；但退出码5对应 unittest errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看上传的 selected-test-logs 工件确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091354

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看selected-test-logs artifact确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091394

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅显示 checkout、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略部分才含真实失败信息。按背景知识，退出码 5 多为 setUpClass 阶段 sglang server 启动失败（host OOM/进程被 SIGKILL），需查看 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091406

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091437

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147109710146) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147109720466) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091333) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47957035779/job/147110091339) |


## [Run #47946543838](https://github.com/sgl-project/sglang/actions/runs/47946543838)
- **分支**: `jiajun/pd-aux-layout-check`
- **总耗时**: 7.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47946543838

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.4min | 环境问题 | 日志中未见明确错误，但作业失败，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103555) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.4min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103606) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.4min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103622) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.4min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103712) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103713) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103901) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志仅显示 artifact 上传和清理，无 Traceback。按背景知识，退出码 5 多为 setUpClass 时 server 启动失败（如 host OOM、进程被 SIGKILL），需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103555

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志省略了中间关键部分，仅显示artifact上传和清理成功，无Traceback。退出码5通常表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103606

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 提供的日志为作业收尾阶段（artifact 上传、post job cleanup），未见 Traceback/RuntimeError 或退出码 5 的具体错误。需查看中间省略的测试执行段日志以确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103622

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，未见Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103712

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，未见Traceback。退出码5对应unittest errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103713

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略部分才可能含退出码 5 的 unittest errors（如 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147074103901

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147073695363) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47946543838/job/147073695435) |


## [Run #47927965037](https://github.com/sgl-project/sglang/actions/runs/47927965037)
- **分支**: `vit-kimi-segment-sdpa`
- **总耗时**: 17.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47927965037

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.3min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091117) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志被省略，可见部分只有 runner 初始化、下载 action、上传 artifact 和 post job cleanup，均正常。退出码 5 对应的 unittest errors 及 Traceback 在省略段中，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091117

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147008622419) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147008622625) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009090940) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091054) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091092) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091158) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927965037/job/147009091390) |


## [Run #47927945769](https://github.com/sgl-project/sglang/actions/runs/47927945769)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 7.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47927945769

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | 环境问题 | 日志中未见明确错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47927945769/job/147008939658) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志省略了关键错误段，仅见artifact上传与清理。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志中的Traceback确认。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47927945769/job/147008939658

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927945769/job/147008537062) |
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927945769/job/147008537076) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47927945769/job/147008939544) |


## [Run #47923748522](https://github.com/sgl-project/sglang/actions/runs/47923748522)
- **分支**: `lsyin/backend-pr06`
- **总耗时**: 7.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47923748522

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.5min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994535974) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | 环境问题 | 日志被截断，无法看到真实错误，但作业在测试后正常上传了日志工件，失败原因需查看工件中的 Traceback。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536020) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536099) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.5min | 环境问题 | 日志中未见明确错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536137) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.5min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536164) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.5min | 环境问题 | 日志中未见明确错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536333) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，未见Traceback/RuntimeError。退出码5表示unittest有errors，通常为setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL）。需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994535974

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、工件上传和清理，未包含测试执行错误。退出码 5 提示 unittest 存在 errors，常见于 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看 selected-test-logs 工件中的真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536020

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536099

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志省略了关键错误段，仅显示artifact上传和清理成功。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志中的Traceback确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536137

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分显示测试日志已成功上传、作业正常清理，无 Traceback 或退出码信息；失败点位于省略的中间段，无法从现有日志判定具体原因，建议查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536164

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分显示测试日志 artifact 已成功上传、post job cleanup 正常执行，无 Traceback 或退出码信息；失败点位于省略的中间段，需结合完整日志确认（如 setUpClass 中 server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146994536333

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146993799184) |
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47923748522/job/146993799275) |


## [Run #47836200889](https://github.com/sgl-project/sglang/actions/runs/47836200889)
- **分支**: `npu-dcp-packed-gather-prefetch`
- **总耗时**: 36.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47836200889

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 11.7min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290946550) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290946550

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288652648) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288659820) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993013) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993061) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993070) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993071) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993073) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993076) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993107) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147288993149) |
| multimodal-gen-test-4-npu-a3 (0) | 27.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290945227) |
| multimodal-gen-test-4-npu-a3 (1) | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290945628) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290946061) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 22.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290946183) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290946202) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47836200889/job/147290946383) |


## [Run #47808438985](https://github.com/sgl-project/sglang/actions/runs/47808438985)
- **分支**: `npu/v41-cann92-swiglu-quant`
- **总耗时**: 7.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47808438985

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297388932) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297388949) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297389028) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297389030) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297389052) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297389101) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297018994) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47808438985/job/147297019020) |


## [Run #47754942701](https://github.com/sgl-project/sglang/actions/runs/47754942701)
- **分支**: `elastic-base`
- **总耗时**: 15.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47754942701

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.5min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示产物上传成功和清理过程。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835928) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 提供的日志被截断，缺少测试执行阶段的 Traceback/RuntimeError 等真实错误；末尾仅见 artifact 上传成功与 post job cleanup，无法定位退出码 5 的具体原因，需查看中间省略部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835928

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073439632) |
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073439658) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835829) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835836) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835852) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835870) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47754942701/job/147073835880) |


---
*Auto-generated by ci_monitor.py*