# NPU CI 执行监控（2026-12-19）
**生成时间**: 2026-12-20 07:16
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-19 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 162

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1104 个 | 失败 44 个 | 成功 Job 平均耗时 9.8min
- **Run 执行情况**: 成功 149 个 | 失败 13 个 | 成功 Run 平均耗时 15.9min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 44.2min | #50469386293 | [job link](https://github.com/sgl-project/sglang/actions/runs/50469386293/job/155728214425) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.1min | #50461371307 | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040265) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.9min | #50469386293 | [job link](https://github.com/sgl-project/sglang/actions/runs/50469386293/job/155727131953) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.9min | #50402538420 | [job link](https://github.com/sgl-project/sglang/actions/runs/50402538420/job/155509346294) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.5min | #50460824951 | [job link](https://github.com/sgl-project/sglang/actions/runs/50460824951/job/155700182920) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.3min | #50461484443 | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448564) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.1min | #50469516286 | [job link](https://github.com/sgl-project/sglang/actions/runs/50469516286/job/155727526784) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.9min | #50370105565 | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303916) |
| multimodal-gen-test-4-npu-a3 (0) | 30.6min | #50461371307 | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703088921) |
| multimodal-gen-test-4-npu-a3 (0) | 30.3min | #50504638878 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504638878/job/155836363515) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 44.6min | #50461371307 | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089292) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.6min | #50481886623 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107532) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.5min | #50481886623 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107582) |
| multimodal-gen-test-4-npu-a3 (1) | 22.7min | #50481886623 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766881821) |
| multimodal-gen-test-4-npu-a3 (0) | 22.6min | #50481886623 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766881830) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.6min | #50481886623 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766882494) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | #50370105565 | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303909) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.1min | #50398243378 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741560) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.1min | #50398243378 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741697) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.1min | #50398243378 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741700) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 114 | 109 | 3 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448464)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597280010)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303909) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 12 | 8 | 1 | 2 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397845196) |
| Analyze failure report / cross-reference failures with recommendations | 5 | 2 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155420720309)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155421999338)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155416762858) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 114 | 112 | 2 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722580)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040280) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 12 | 9 | 1 | 1 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089292) |
| extra-a-test-npu | 159 | 158 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629459972) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 115 | 113 | 0 | 1 | 1 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 115 | 113 | 0 | 1 | 1 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 110 | 106 | 0 | 1 | 3 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 110 | 107 | 0 | 1 | 2 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 12 | 10 | 0 | 1 | 1 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 12 | 9 | 0 | 1 | 2 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 12 | 10 | 0 | 1 | 1 | - |
| sgl-router-build-aarch64 / Restore sgl-router | 1 | 0 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50400044482/job/155500172571) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_graph_runner.py` | 13 | 12 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629459972) |
| `npu_pd_disaggregation.py` | 10 | 9 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722580) |
| `npu_return_routed_experts.py` | 6 | 5 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303909) |
| `npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py` | 2 | 1 | 1 | [extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397845196) |
| `npu_glm5_top64_pruned_bf16_8p_gsm8k.py` | 3 | 2 | 1 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089292) |
| `test_device_length_graph_loads_inputs_and_slices_output_without_host_update` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629459972) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #50461371307<br>[#55353 [Feat] diffusion: Dynamic cache parameters: add opt-in Adaptive RDT](https://github.com/sgl-project/sglang/pull/55353) | `investigate_cache` | 51.3min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50461371307) |
| #50461484443<br>[#58466 [Perf] diffusion: Add opt-in PyAV video encoding](https://github.com/sgl-project/sglang/pull/58466) | `perf/pyav-video-encoding` | 35.8min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50461484443) |
| #50370105565<br>[#48923 [Feat] [NPU] moe: Support Arch35 W4A4 in native MegaMoE with 1M context](https://github.com/sgl-project/sglang/pull/48923) | `megamoe_a5_support` | 35.8min | 3 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0), Analyze failure report / cross-reference failures with recommendations | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50370105565) |
| #50481886623<br>[#52616 [Perf] [NPU] dcp: packed rank-major KV read, gather prime, and chunked context gathers](https://github.com/sgl-project/sglang/pull/52616) | `npu-dcp-packed-gather-prefetch` | 27.9min | 5 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50481886623) |
| #50496158329 | `mistral5-pr1-serving` | 19.0min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50496158329) |
| #50375048991 | `mistral5-pr1-serving` | 17.8min | 1 | Analyze failure report / cross-reference failures with recommendations | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50375048991) |
| #50398243378<br>[#48923 [Feat] [NPU] moe: Support Arch35 W4A4 in native MegaMoE with 1M context](https://github.com/sgl-project/sglang/pull/48923) | `megamoe_a5_support` | 17.6min | 15 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50398243378) |
| #50427468292<br>[#58559 [Perf] multimodal/cache: Serve resent DeepSeek-V4.1 screenshots from the preprocess cache](https://github.com/sgl-project/sglang/pull/58559) | `mick/mm-preprocess-cache-cua` | 17.0min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50427468292) |
| #50428762449<br>[#57928 [Perf] multimodal: Preprocess Qwen-VL videos on one thread off the event loop](https://github.com/sgl-project/sglang/pull/57928) | `qwen-vl-video-decode-executor` | 16.6min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50428762449) |
| #50375055292 | `mistral5-pr2-kernels` | 15.8min | 1 | Analyze failure report / cross-reference failures with recommendations | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50375055292) |
| #50435200811<br>[#50467 [Perf] disaggregation: Add prefill_start deferred decode allocation policy](https://github.com/sgl-project/sglang/pull/50467) | `disagg-decode-lane-balance` | 12.0min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50435200811) |
| #50400044482<br>[#59495 [Feat] profiler: List per-request extend and prefix lengths in detailed EXTEND step labels](https://github.com/sgl-project/sglang/pull/59495) | `oss-sync-ee3a85de26` | 6.2min | 1 | sgl-router-build-aarch64 / Restore sgl-router | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50400044482) |
| #50438645625<br>[#54680 [Feat] kernel_plugins: K3.1 DCP>1 megakernel DFlash runtime bindings and hooks](https://github.com/sgl-project/sglang/pull/54680) | `kpham/dflash-verify-graph-accept` | 5.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50438645625) |

---


## [Run #50496158329](https://github.com/sgl-project/sglang/actions/runs/50496158329)
- **分支**: `mistral5-pr1-serving`
- **总耗时**: 19.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50496158329

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722580) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；缺少测试执行段与 Traceback，无法定位失败原因，需查看完整日志或 selected-test-logs artifact。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722580

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809447750) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809447787) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722558) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722587) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722591) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722660) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50496158329/job/155809722771) |


## [Run #50481886623](https://github.com/sgl-project/sglang/actions/runs/50481886623)
- **分支**: `npu-dcp-packed-gather-prefetch`
- **总耗时**: 27.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50481886623

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107532) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.5min | 其他 | 日志被截断，未见具体失败错误，仅显示测试日志产物上传成功与清理流程。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107582) |
| multimodal-gen-test-4-npu-a3 (1) | 22.7min | 其他 | 作业日志被截断，未见真实错误，仅显示上传了 diffusion-failures-npu-2 失败产物，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766881821) |
| multimodal-gen-test-4-npu-a3 (0) | 22.6min | 其他 | 作业日志中未见明确失败错误，仅显示产物上传与清理成功，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766881830) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.6min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766882494) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；失败点位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107532

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行段的 Traceback/RuntimeError，无法定位退出码 5 的根因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107582

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中段被省略，可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2.zip）和清理，无 Traceback/RuntimeError/退出码信息，需查看完整日志或失败产物确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766881821

- **multimodal-gen-test-4-npu-a3 (0)**: 日志首尾均为正常流程（下载 action、上传 diffusion-failures-npu-2-part0-2.zip、post cleanup），中间被省略部分才含真实错误；需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 阶段 sglang server 启动失败信息。
  链接: https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766881830

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段缺失 Traceback/RuntimeError 等真实错误，需查看完整日志或 selected-test-logs artifact 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766882494

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155765848897) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155765850004) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107530) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107537) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 21.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107571) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107598) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107663) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766107694) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766882377) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766882396) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766882403) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50481886623/job/155766882424) |


## [Run #50461484443](https://github.com/sgl-project/sglang/actions/runs/50461484443)
- **分支**: `perf/pyav-video-encoding`
- **总耗时**: 35.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50461484443

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.6min | 环境问题 | NPU 设备资源不足，Pod 调度失败，作业未能启动。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448464) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703317255) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703317325) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703317334) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703317397) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703317416) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: Pod 因 huawei.com/ascend-1980 请求 4 卡但可用 0 卡被拒绝（UnexpectedAdmissionError），jobPod 未创建，后续步骤全部失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448464






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702179826) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702198088) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448481) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448498) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448516) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448526) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448564) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448566) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 23.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155702448578) |
| multimodal-gen-test-1-npu-a3 (1) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703316906) |
| multimodal-gen-test-4-npu-a3 (0) | 28.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703316909) |
| multimodal-gen-test-4-npu-a3 (1) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703316920) |
| multimodal-gen-test-1-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461484443/job/155703316956) |


## [Run #50461371307](https://github.com/sgl-project/sglang/actions/runs/50461371307)
- **分支**: `investigate_cache`
- **总耗时**: 51.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50461371307

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.5min | 环境问题 | NPU 资源不足导致作业 Pod 被拒绝调度，测试未启动 | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040280) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 44.6min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089292) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089345) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: Pod 状态 Failed(UnexpectedAdmissionError)：请求 4 张 huawei.com/ascend-1980 设备但可用为 0，作业容器未能上线，后续步骤因 jobPod 未就绪而失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040280

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实错误（如 setUpClass 启动失败），需查看完整日志或 artifact 才能判定。
  - 失败用例: npu_glm5_top64_pruned_bf16_8p_gsm8k.py, npu_glm5_top64_pruned_bf16_8p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089292


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155701811444) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155701811464) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040261) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040265) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040273) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040275) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040283) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040286) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155702040319) |
| multimodal-gen-test-4-npu-a3 (0) | 30.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703088921) |
| multimodal-gen-test-1-npu-a3 (0) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703088937) |
| multimodal-gen-test-1-npu-a3 (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703088968) |
| multimodal-gen-test-4-npu-a3 (1) | 27.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089001) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089289) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 23.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089317) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50461371307/job/155703089320) |


## [Run #50438645625](https://github.com/sgl-project/sglang/actions/runs/50438645625)
- **分支**: `kpham/dflash-verify-graph-accept`
- **总耗时**: 5.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50438645625

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | NPU graph_runner 单元测试 test_npu_graph_runner.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629459972) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629715842) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629715851) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629715879) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629715920) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/graph_runner/test_npu_graph_runner.py passed=false（耗时4s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: test_device_length_graph_loads_inputs_and_slices_output_without_host_update, npu_graph_runner.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629459972





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50438645625/job/155629463972) |


## [Run #50435200811](https://github.com/sgl-project/sglang/actions/runs/50435200811)
- **分支**: `disagg-decode-lane-balance`
- **总耗时**: 12.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50435200811

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.8min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618535054) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志（如退出码 5 对应的 unittest errors / setUpClass 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618535054

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618211340) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618212591) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618534972) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618534999) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618535008) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618535018) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50435200811/job/155618535056) |


## [Run #50428762449](https://github.com/sgl-project/sglang/actions/runs/50428762449)
- **分支**: `qwen-vl-video-decode-executor`
- **总耗时**: 16.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50428762449

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.1min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597280010) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，说明测试用例未运行或未生成日志，属环境/执行异常，非用例收集问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597280010

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155596944351) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155596962981) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597279936) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597279967) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597279972) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597280026) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50428762449/job/155597280095) |


## [Run #50427468292](https://github.com/sgl-project/sglang/actions/runs/50427468292)
- **分支**: `mick/mm-preprocess-cache-cua`
- **总耗时**: 17.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50427468292

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155593007851) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；缺少实际测试失败段落，无法定位原因，需查看完整日志中退出码 5 前的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155593007851

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155592646906) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155592670582) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155593007860) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155593007864) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155593007893) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155593007910) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50427468292/job/155593007926) |


## [Run #50400044482](https://github.com/sgl-project/sglang/actions/runs/50400044482)
- **分支**: `oss-sync-ee3a85de26`
- **总耗时**: 6.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50400044482

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| sgl-router-build-aarch64 / Restore sgl-router | 5.0min | 环境问题 | git checkout 时访问 GitHub 超时，导致仓库拉取失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/50400044482/job/155500172571) |

- **sgl-router-build-aarch64 / Restore sgl-router**: checkout 阶段 git 访问 https://github.com/sgl-project/sglang/ 连接超时（300025ms），无法从 promisor remote 获取对象，git 退出码 128。属网络/环境问题，非代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/50400044482/job/155500172571

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50400044482/job/155500172270) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50400044482/job/155500189332) |


## [Run #50398243378](https://github.com/sgl-project/sglang/actions/runs/50398243378)
- **分支**: `megamoe_a5_support`
- **总耗时**: 17.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50398243378

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741560) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 15.0min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741573) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741697) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741700) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.1min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741711) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.1min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741715) |
| multimodal-gen-test-1-npu-a3 (0) | 11.1min | 其他 | 作业失败但日志中未见具体错误，仅上传了 diffusion-failures 产物，疑似测试用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866536) |
| multimodal-gen-test-4-npu-a3 (0) | 11.1min | 其他 | 多模态生成测试失败，上传了 diffusion-failures-npu-2-part0-1.zip 失败产物，日志中段被省略，未见具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866542) |
| multimodal-gen-test-1-npu-a3 (1) | 11.1min | 其他 | 多模态生成测试失败，失败用例产物已上传，但日志省略了具体错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866550) |
| multimodal-gen-test-4-npu-a3 (1) | 11.0min | 其他 | 多模态生成测试失败，上传了 diffusion-failures-npu-2-part1-1.zip 失败产物，但日志省略了具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866620) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 11.3min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868312) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 11.2min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868515) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 11.2min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868578) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 10.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868638) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 11.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868910) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741560

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741573

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅为 runner 初始化、artifact 上传和 post job 清理，均成功；缺少测试执行段与 Traceback/退出码，无法定位失败原因，需查看完整日志或 selected-test-logs 产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741697

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试失败原因，无法据此判定。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741700

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；缺少测试执行段与退出码 5 的 Traceback，无法定位具体失败原因，需查看完整日志或测试日志 artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741711

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 可见部分均为 runner 初始化、artifact 上传和 post-job 清理，无 Traceback/RuntimeError；退出码 5 的 unittest errors 具体原因需查看被省略的测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741715

- **multimodal-gen-test-1-npu-a3 (0)**: 日志被截断，仅见 artifact 上传与清理，无 Traceback/RuntimeError；退出码 5 提示 unittest errors，可能 setUpClass 阶段 server 启动失败，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866536

- **multimodal-gen-test-4-npu-a3 (0)**: 作业运行约10分钟后上传失败产物并结束，日志省略了关键错误段，无法确认是 server 启动失败还是用例断言失败，需查看完整日志或失败产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866542

- **multimodal-gen-test-1-npu-a3 (1)**: 作业上传了 diffusion-failures-npu-1-part1-1.zip（5240字节），说明测试用例失败；但日志中间被省略，未见 Traceback/RuntimeError，无法确认是 server 启动失败还是用例断言失败，需查看该 artifact 或完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866550

- **multimodal-gen-test-4-npu-a3 (1)**: 作业运行约10分钟后失败，上传了2个失败产物文件（diffusion-failures-npu-2-part1-1.zip），但中间日志被省略，未见 Traceback/RuntimeError 等真实错误，无法确定根因，需查看完整日志或失败产物。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496866620

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段未包含 Traceback/RuntimeError 等真实错误，需查看完整日志或上传的 selected-test-logs artifact 才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868312

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与清理阶段，中间测试执行部分被省略，未见 Traceback/RuntimeError 或退出码 5 的具体报错，需查看完整日志或上传的 selected-test-logs 压缩包确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868515

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与清理，中间测试执行段被省略，无 Traceback/RuntimeError 或退出码信息，需查看完整日志或上传的 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868578

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才是测试执行与报错所在，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868638

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需查看完整日志或 selected-test-logs artifact 确认退出码 5 对应的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155496868910

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494242226) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494254740) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741552) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50398243378/job/155494741692) |


## [Run #50375055292](https://github.com/sgl-project/sglang/actions/runs/50375055292)
- **分支**: `mistral5-pr2-kernels`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50375055292

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| Analyze failure report / cross-reference failures with recommendations | 0.7min | 环境问题 | git fetch 拉取 PR 合并提交时 HTTP/2 流被取消，重试三次均失败，导致后续分析报告未生成。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155420720309) |

- **Analyze failure report / cross-reference failures with recommendations**: actions/checkout 执行 git fetch 时反复报 RPC failed; curl 92 HTTP/2 stream 3 CANCEL 与 bad pack header，退出码 128，重试 3 次仍失败；随后 upload-artifact 因 ./test-logs/failure_report.md 不存在而报错。属网络/基础设施问题，非代码或测试用例问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155420720309

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412118823) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412128151) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412706140) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412706280) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412706317) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412706343) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412706513) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375055292/job/155412713604) |


## [Run #50375048991](https://github.com/sgl-project/sglang/actions/runs/50375048991)
- **分支**: `mistral5-pr1-serving`
- **总耗时**: 17.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50375048991

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| Analyze failure report / cross-reference failures with recommendations | 0.6min | 环境问题 | Runner 无法连接 github.com:443，git fetch 失败导致 checkout 未完成 | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155421999338) |

- **Analyze failure report / cross-reference failures with recommendations**: git fetch 报 Failed to connect to github.com port 443（45ms 内失败），重试后出现 curl 92 HTTP/2 CANCEL / bad pack header，退出码 128；随后 failure_report.md 未生成，artifact 上传报 No files were found。属网络/环境问题，非用例本身错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155421999338

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412019610) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412019698) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412585844) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412585856) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412585882) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412585914) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412585938) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50375048991/job/155412586186) |


## [Run #50370105565](https://github.com/sgl-project/sglang/actions/runs/50370105565)
- **分支**: `megamoe_a5_support`
- **总耗时**: 35.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50370105565

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303909) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 12.4min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397845196) |
| Analyze failure report / cross-reference failures with recommendations | 0.9min | 环境问题 | git fetch 时 TLS 连接异常中断，导致代码拉取失败、后续报告文件未生成。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155416762858) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_return_routed_experts.py, npu_return_routed_experts.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303909

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py, npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397845196

- **Analyze failure report / cross-reference failures with recommendations**: checkout 阶段 git fetch 三次报 curl 56 GnuTLS recv error(-110) 与 bad pack header，退出码128，仓库未拉取成功，故 failure_report.md 不存在，artifact 上传报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155416762858

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155395757084) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155395771586) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303916) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303965) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303980) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303981) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396303994) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396304067) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155396304092) |
| multimodal-gen-test-1-npu-a3 (1) | 18.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397843569) |
| multimodal-gen-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397843599) |
| multimodal-gen-test-4-npu-a3 (0) | 27.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397843736) |
| multimodal-gen-test-4-npu-a3 (1) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397843781) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 24.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397844880) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397844907) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 18.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397844989) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50370105565/job/155397845072) |


---
*Auto-generated by ci_monitor.py*