# NPU CI 执行监控（2026-12-14）
**生成时间**: 2026-12-15 07:15
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-14 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 161

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 829 个 | 失败 29 个 | 成功 Job 平均耗时 7.7min
- **Run 执行情况**: 成功 144 个 | 失败 17 个 | 成功 Run 平均耗时 13.0min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 42.3min | #49270413149 | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702836112) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 37.0min | #49243542976 | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499987989) |
| multimodal-gen-test-4-npu-a3 (0) | 36.1min | #49257995569 | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581164622) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.0min | #49252595751 | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715277) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.9min | #49285497261 | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242364) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.5min | #49198828181 | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287284) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.9min | #49257995569 | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256326) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.6min | #49285497261 | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662587035) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 29.8min | #49252595751 | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715396) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 28.3min | #49252595751 | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715083) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 64.3min | #49285497261 | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586134) |
| multimodal-gen-test-4-npu-a3 (0) | 64.2min | #49243542976 | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228890) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.7min | #49198828181 | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965089) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.4min | #49257995569 | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165733) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.3min | #49285497261 | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586991) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 15.1min | #49252595751 | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326198) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.7min | #49270413149 | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702835631) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.7min | #49204474785 | [job link](https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369939439) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | #49204529787 | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072447) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.5min | #49204529787 | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072467) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 7 | 1 | 5 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586991)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702835631)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165733)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326198)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965089) |
| extra-a-test-npu | 161 | 157 | 4 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536341013)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151361983692)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337336201)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 102 | 96 | 3 | 1 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151608107200)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151528244510)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507899434) |
| multimodal-gen-test-4-npu-a3 (0) | 7 | 5 | 2 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586134)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228890) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 109 | 106 | 0 | 1 | 2 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 109 | 102 | 0 | 1 | 6 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 102 | 99 | 0 | 1 | 2 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 9 | 8 | 0 | 1 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 7 | 6 | 0 | 1 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 8 | 7 | 0 | 1 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 9 | 8 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py` | 5 | 0 | 5 | [extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586991)<br>[extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702835631)<br>[extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165733) |
| `npu_cudagraph_backend_capture.py` | 12 | 9 | 3 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151608107200)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151528244510)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507899434) |
| `minimax_h3_t2va_2npu` | 8 | 5 | 3 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586134)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581164622)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228890) |
| `dspark_npu_compact.py` | 18 | 16 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536341013)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337336201) |
| `dspark_npu_worker_lifecycle.py` | 19 | 18 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |
| `npugraph_ex_backend.py` | 17 | 16 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151361983692) |
| `static-True-False-False-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |
| `compact-False-False-False-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |
| `compact-True-False-False-1` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |
| `compact-True-False-True-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |
| `compact-True-True-True-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #49285497261<br>[#46208 [Feat] [NPU] multimodal: support mm_feature_transport=npu_ipc](https://github.com/sgl-project/sglang/pull/46208) | `feat/mm-feature-transport-npu-ipc` | 89.2min | 2 | multimodal-gen-test-4-npu-a3 (0), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49285497261) |
| #49243542976<br>[#57982 [CI] [NPU] kernel: Update sgl-kernel-npu tag to 2026.test1 and remove legacy references](https://github.com/sgl-project/sglang/pull/57982) | `chore/remove-npu-attentions-whl` | 71.5min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49243542976) |
| #49270413149<br>[#56222 [Perf] [NPU] moe/glm5: Fuse clamped SwiGLU with npu_clipped_swiglu in MoE and fix NPU ViT compile crash](https://github.com/sgl-project/sglang/pull/56222) | `npu/fuse-clipped-swiglu` | 48.0min | 1 | extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49270413149) |
| #49257995569<br>[#57982 [CI] [NPU] kernel: Update sgl-kernel-npu tag to 2026.test1 and remove legacy references](https://github.com/sgl-project/sglang/pull/57982) | `chore/remove-npu-attentions-whl` | 48.0min | 1 | extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49257995569) |
| #49198828181<br>[#55892 [Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | `feat/arch35-packed-c8-sparse-kv` | 39.4min | 1 | extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49198828181) |
| #49252595751<br>[#55892 [Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | `feat/arch35-packed-c8-sparse-kv` | 38.2min | 1 | extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49252595751) |
| #49252964404<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 16.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49252964404) |
| #49255529096<br>[#56519 [Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | `perf/dspark-host-cpu-and-bubbles` | 16.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49255529096) |
| #49194510067<br>[#56519 [Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | `perf/dspark-host-cpu-and-bubbles` | 14.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49194510067) |
| #49202102889<br>[#57834 [Feat] scheduler: Add a running-request cap adjustable at runtime](https://github.com/sgl-project/sglang/pull/57834) | `lsyin/runtime-running-cap` | 13.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49202102889) |
| #49246959573<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 12.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49246959573) |
| #49276326431<br>[#58024 [Refactor] profiling: Route graph capture through platform profiling](https://github.com/sgl-project/sglang/pull/58024) | `dev/dlal/platform-profiler` | 12.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/49276326431) |
| #49204474785<br>[#53138 [Fix] hicache: Move HiCache and linker storage keys with every weight update](https://github.com/sgl-project/sglang/pull/53138) | `fix/storage-keys-follow-weight-updates` | 12.1min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49204474785) |
| #49204529787<br>[#55543 [Feat] hicache: Store hybrid SWA models under unified L3 keys on Mooncake](https://github.com/sgl-project/sglang/pull/55543) | `feat/unified-l3-keys-hybrid-swa` | 11.0min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49204529787) |
| #49229376000<br>[#57371 [Perf] vision: Pick the fastest attention kernel per shape by timing it](https://github.com/sgl-project/sglang/pull/57371) | `mick/vit-attention-auto` | 10.0min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49229376000) |
| #49234712343<br>[#57918 [Fix] lora: Fail runtime adapter loads and unloads cleanly instead of crashing the scheduler](https://github.com/sgl-project/sglang/pull/57918) | `lsyin/runtime-switch-lora` | 9.4min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/49234712343) |
| #48747398849<br>[#50829 [Feat] [Intel] disaggregation: Support PD incremental KV transfer on XPU](https://github.com/sgl-project/sglang/pull/50829) | `jeeja/xpu-pd-incremental-kv-transfer` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48747398849) |

---


## [Run #49285497261](https://github.com/sgl-project/sglang/actions/runs/49285497261)
- **分支**: `feat/mm-feature-transport-npu-ipc`
- **总耗时**: 89.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49285497261

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 64.3min | 其他 | 作业日志被截断，未见真实错误，仅显示上传了 diffusion-failures 产物，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586134) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.3min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586991) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中段被省略，可见部分只有 runner 启动、artifact 上传（diffusion-failures-npu-2-part0-2.zip）和清理步骤，没有 Traceback/RuntimeError 或退出码信息，需查看完整日志确认失败点。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586134

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 日志仅显示 runner 初始化、action 下载、artifact 上传和 post job 清理，中间测试执行部分被省略，未出现 Traceback/RuntimeError/退出码等失败证据，需查看完整日志或 selected-test-logs artifact 才能判断。
  - 失败用例: npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py, npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586991

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151659702048) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151659736011) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242189) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 24.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242221) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242235) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242274) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242318) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242364) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242366) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151660242421) |
| multimodal-gen-test-1-npu-a3 (1) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586046) |
| multimodal-gen-test-1-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586204) |
| multimodal-gen-test-4-npu-a3 (1) | 21.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662586215) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662587024) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662587035) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662587078) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49285497261/job/151662587163) |


## [Run #49276326431](https://github.com/sgl-project/sglang/actions/runs/49276326431)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 12.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49276326431

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | 其他 | 日志片段未包含失败错误信息，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151608107200) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略部分才含测试执行与退出码 5 的真实错误，需查看完整日志中的 Traceback/RuntimeError。
  - 失败用例: npu_cudagraph_backend_capture.py, npu_cudagraph_backend_capture.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151608107200

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151607578759) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151607578820) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151608107058) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151608107128) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49276326431/job/151608107135) |


## [Run #49270413149](https://github.com/sgl-project/sglang/actions/runs/49270413149)
- **分支**: `npu/fuse-clipped-swiglu`
- **总耗时**: 48.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49270413149

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702835631) |

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均正常；中间省略段可能含真实错误（如退出码 5 对应的 setUpClass 启动失败），需查看完整日志确认。
  - 失败用例: npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py, npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702835631

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151700471410) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151700479846) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 26.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068195) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068239) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068270) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068298) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068356) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068363) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068381) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151701068559) |
| multimodal-gen-test-4-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702833786) |
| multimodal-gen-test-4-npu-a3 (0) | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702833880) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702835695) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702835744) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 42.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702836112) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49270413149/job/151702836187) |


## [Run #49257995569](https://github.com/sgl-project/sglang/actions/runs/49257995569)
- **分支**: `chore/remove-npu-attentions-whl`
- **总耗时**: 48.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49257995569

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.4min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165733) |

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；中间省略段含真实失败原因，需查看完整日志或 selected-test-logs 产物确认（退出码5多为 setUpClass 阶段 server 启动失败）。
  - 失败用例: npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py, npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165733

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151578802663) |
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151578802819) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256189) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256281) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256318) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256326) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256339) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256507) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256511) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151579256514) |
| multimodal-gen-test-4-npu-a3 (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581164455) |
| multimodal-gen-test-1-npu-a3 (1) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581164472) |
| multimodal-gen-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581164578) |
| multimodal-gen-test-4-npu-a3 (0) | 36.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581164622) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165157) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165258) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165415) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49257995569/job/151581165546) |


## [Run #49256507996](https://github.com/sgl-project/sglang/actions/runs/49256507996)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 12.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49256507996

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49256507996/job/151540395763) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49256507996/job/151540395773) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49256507996/job/151540395813) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49256507996/job/151540396218) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49256507996/job/151539689254) |
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49256507996/job/151539705076) |


## [Run #49255529096](https://github.com/sgl-project/sglang/actions/runs/49255529096)
- **分支**: `perf/dspark-host-cpu-and-bubbles`
- **总耗时**: 16.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49255529096

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.8min | 代码错误 | NPU 单元测试 test_dspark_npu_compact.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536341013) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536806050) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536806076) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536806106) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536806200) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 6s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536341013





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49255529096/job/151536341064) |


## [Run #49252964404](https://github.com/sgl-project/sglang/actions/runs/49252964404)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 16.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49252964404

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.1min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151528244510) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: npu_cudagraph_backend_capture.py, npu_cudagraph_backend_capture.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151528244510

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151527707285) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151527707472) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151528244482) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151528244507) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252964404/job/151528244521) |


## [Run #49252595751](https://github.com/sgl-project/sglang/actions/runs/49252595751)
- **分支**: `feat/arch35-packed-c8-sparse-kv`
- **总耗时**: 38.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49252595751

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 15.1min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326198) |

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试执行与报错，需提供完整日志（尤其 Traceback/RuntimeError 及退出码 5 的上下文）才能判断。
  - 失败用例: npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py, npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326198

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529176930) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529181541) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 28.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715083) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715241) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715252) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715277) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715318) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715356) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 29.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715396) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151529715703) |
| multimodal-gen-test-4-npu-a3 (0) | 28.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531325559) |
| multimodal-gen-test-1-npu-a3 (1) | 19.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531325589) |
| multimodal-gen-test-4-npu-a3 (1) | 22.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531325658) |
| multimodal-gen-test-1-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531325693) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326177) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326221) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326315) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49252595751/job/151531326318) |


## [Run #49246959573](https://github.com/sgl-project/sglang/actions/runs/49246959573)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 12.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49246959573

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507899434) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传测试日志 artifact 和 post job 清理，均成功；中间省略段才含真正失败点，无法据此判定原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的上下文。
  - 失败用例: npu_cudagraph_backend_capture.py, npu_cudagraph_backend_capture.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507899434

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507431357) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507431485) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507899294) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507899340) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49246959573/job/151507899348) |


## [Run #49243542976](https://github.com/sgl-project/sglang/actions/runs/49243542976)
- **分支**: `chore/remove-npu-attentions-whl`
- **总耗时**: 71.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49243542976

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 64.2min | 其他 | 日志被截断，未见具体错误，仅见产物上传与清理，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228890) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502229391) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502229415) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502229431) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502229451) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502229508) |

- **multimodal-gen-test-4-npu-a3 (0)**: 可见日志只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part0-2.zip）和 post job 清理，中间省略部分才含真实报错；需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 失败信息。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228890






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499532544) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499532604) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499987938) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499987943) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499987961) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 37.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499987989) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499987995) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499988025) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499988056) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151499988106) |
| multimodal-gen-test-1-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228892) |
| multimodal-gen-test-4-npu-a3 (1) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228903) |
| multimodal-gen-test-1-npu-a3 (1) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49243542976/job/151502228967) |


## [Run #49236007405](https://github.com/sgl-project/sglang/actions/runs/49236007405)
- **分支**: `lsyin/runtime-switch-lora`
- **总耗时**: 16.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49236007405

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49236007405/job/151471620039) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 14.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/49236007405/job/151471620131) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49236007405/job/151471252284) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49236007405/job/151471252350) |


## [Run #49234712343](https://github.com/sgl-project/sglang/actions/runs/49234712343)
- **分支**: `lsyin/runtime-switch-lora`
- **总耗时**: 9.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49234712343

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.1min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49234712343/job/151467245797) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段才含实际测试输出，无法定位退出码 5 的 Traceback，需查看完整日志中 setUpClass/server 启动错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/49234712343/job/151467245797

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49234712343/job/151466899178) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49234712343/job/151466899200) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49234712343/job/151467245764) |


## [Run #49229376000](https://github.com/sgl-project/sglang/actions/runs/49229376000)
- **分支**: `mick/vit-attention-auto`
- **总耗时**: 10.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49229376000

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.0min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49229376000/job/151450035763) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志均为 runner 初始化、action 下载、artifact 上传和 post job 清理，均成功；缺少测试执行阶段的 Traceback/RuntimeError 或退出码 5 相关输出，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/49229376000/job/151450035763

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49229376000/job/151449625093) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49229376000/job/151449625103) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49229376000/job/151450035780) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49229376000/job/151450035825) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49229376000/job/151450035890) |


## [Run #49204529787](https://github.com/sgl-project/sglang/actions/runs/49204529787)
- **分支**: `feat/unified-l3-keys-hybrid-swa`
- **总耗时**: 11.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49204529787

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.1min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072433) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072447) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.5min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072467) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略部分才含测试执行与退出码 5 的 Traceback，需提供完整日志才能判断是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072433

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅包含 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略部分可能含失败 Traceback，需提供完整日志（尤其退出码 5 前的错误段）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072447

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；失败原因位于省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072467

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151369757908) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151369757985) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204529787/job/151370072475) |


## [Run #49204474785](https://github.com/sgl-project/sglang/actions/runs/49204474785)
- **分支**: `fix/storage-keys-follow-weight-updates`
- **总耗时**: 12.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49204474785

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.7min | 其他 | 日志片段仅包含 runner 初始化与 artifact 上传，未见测试失败的真实错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369939439) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为环境准备、artifact 上传和清理，无 Traceback/RuntimeError；失败原因需查看被省略的测试执行段（如退出码 5 对应的 setUpClass 报错）。
  链接: https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369939439

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369585566) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369586824) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369939443) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369939455) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49204474785/job/151369939511) |


## [Run #49202102889](https://github.com/sgl-project/sglang/actions/runs/49202102889)
- **分支**: `lsyin/runtime-running-cap`
- **总耗时**: 13.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49202102889

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | NPU 图后端测试 test_npugraph_ex_backend.py 失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151361983692) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/hardware_backend/npu/test_npugraph_ex_backend.py passed=false（elapsed 1s），其余 NPU 用例均通过，随后进程以 exit code 255 结束；日志未给出该用例的具体 Traceback，需查看其详细输出定位。
  - 失败用例: npugraph_ex_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151361983692

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151361995630) |
| sgl-router-build-aarch64 / Build sgl-router | 3.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151362042618) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151362293456) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151362293502) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151362293504) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49202102889/job/151362293524) |


## [Run #49198828181](https://github.com/sgl-project/sglang/actions/runs/49198828181)
- **分支**: `feat/arch35-packed-c8-sparse-kv`
- **总耗时**: 39.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49198828181

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965089) |

- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志或退出码 5 对应的 Traceback。
  - 失败用例: npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py, npu_qwen3_5_397b_w4a8_8p_in3k5_out1k5_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965089

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354017766) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354017819) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287284) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287294) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287328) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287331) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287364) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287384) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 21.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287394) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151354287400) |
| multimodal-gen-test-4-npu-a3 (0) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355964527) |
| multimodal-gen-test-4-npu-a3 (1) | 22.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355964563) |
| multimodal-gen-test-1-npu-a3 (1) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355964642) |
| multimodal-gen-test-1-npu-a3 (0) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355964652) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 20.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965074) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 19.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965160) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965214) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49198828181/job/151355965456) |


## [Run #49194510067](https://github.com/sgl-project/sglang/actions/runs/49194510067)
- **分支**: `perf/dspark-host-cpu-and-bubbles`
- **总耗时**: 14.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/49194510067

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.0min | 代码错误 | NPU 单元测试 test_dspark_npu_compact.py 失败，导致作业以退出码 255 结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337336201) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该用例输出定位失败原因。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337336201

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337336209) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337633374) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337633422) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337633435) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/49194510067/job/151337633470) |


## [Run #48747398849](https://github.com/sgl-project/sglang/actions/runs/48747398849)
- **分支**: `jeeja/xpu-pd-incremental-kv-transfer`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48747398849

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | NPU 单测 test_dspark_npu_worker_lifecycle.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688) |

- **extra-a-test-npu**: TIMINGS 汇总显示仅 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 为 passed:false（耗时5s），其余 NPU 用例均通过；随后进程以 exit code 255 结束。日志省略部分未给出具体 Traceback，需查看该用例的详细报错（可能为 worker 生命周期/setUpClass 阶段异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454540688

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48747398849/job/151454554968) |


---
*Auto-generated by ci_monitor.py*