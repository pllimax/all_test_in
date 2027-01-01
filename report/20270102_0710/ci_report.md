# NPU CI 执行监控（2027-01-01）
**生成时间**: 2027-01-02 07:10
**统计窗口**: 按 run **完成时间**（北京时间 2027-01-01 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 89

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 436 个 | 失败 45 个 | 成功 Job 平均耗时 8.7min
- **Run 执行情况**: 成功 80 个 | 失败 9 个 | 成功 Run 平均耗时 13.5min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.4min | #53004685570 | [job link](https://github.com/sgl-project/sglang/actions/runs/53004685570/job/164120140418) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.7min | #53013786121 | [job link](https://github.com/sgl-project/sglang/actions/runs/53013786121/job/164150508019) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.9min | #53126212751 | [job link](https://github.com/sgl-project/sglang/actions/runs/53126212751/job/164512748800) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.9min | #53003080951 | [job link](https://github.com/sgl-project/sglang/actions/runs/53003080951/job/164114568928) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.6min | #53010285846 | [job link](https://github.com/sgl-project/sglang/actions/runs/53010285846/job/164139064679) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.5min | #53104980909 | [job link](https://github.com/sgl-project/sglang/actions/runs/53104980909/job/164446501660) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.4min | #53111271221 | [job link](https://github.com/sgl-project/sglang/actions/runs/53111271221/job/164466024023) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 18.3min | #53005142006 | [job link](https://github.com/sgl-project/sglang/actions/runs/53005142006/job/164121747105) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.1min | #53154323216 | [job link](https://github.com/sgl-project/sglang/actions/runs/53154323216/job/164600921495) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.1min | #53128154002 | [job link](https://github.com/sgl-project/sglang/actions/runs/53128154002/job/164518812733) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.9min | #53009908830 | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137479624) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.9min | #53002975191 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378525) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.9min | #53002975191 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378597) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.8min | #53002975191 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378580) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | #53002975191 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378656) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.3min | #53008589613 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162380) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.2min | #53008589613 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162337) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.1min | #53008589613 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162273) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.1min | #53008589613 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162320) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | #53008589613 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162323) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 49 | 42 | 5 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340118)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496126)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436432)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775135)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540814) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 50 | 42 | 5 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340098)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496196)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436493)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775155)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540894) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 49 | 41 | 5 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340127)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496129)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436411)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775175)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540820) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 50 | 43 | 4 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496162)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436435)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775127)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540833) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 51 | 44 | 4 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496172)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436424)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775118)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540893) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 51 | 43 | 4 | 0 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496200)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436418)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775222)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540838) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

*本次分析未发现失败用例。*

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #53009908830<br>[#50614 [Fix] bootstrap: Require admin authentication for registration and discovery](https://github.com/sgl-project/sglang/pull/50614) | `codex/bootstrap-admin-auth` | 22.0min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/53009908830) |
| #53103660543<br>[#63733 [Feat] lora: Support triton_v2 and lora_* MoE LoRA on Inkling 2](https://github.com/sgl-project/sglang/pull/63733) | `feat/inkling2-lora-v2` | 18.9min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/53103660543) |
| #53002975191<br>[#61637 [Perf] diffusion/joy-image: Bit-exact joint QKV QK-norm+RoPE CUDA kernel, fused residual norm, and 1-segment BCG](https://github.com/sgl-project/sglang/pull/61637) | `opt-joy-image-bitexact-joint-qkv-resnorm-bcg` | 15.5min | 5 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/53002975191) |
| #53008589613<br>[#63335 [Refactor] [NVIDIA] kernels: Clean up Hopper SM90 CUDA JIT and NVRTC kernels](https://github.com/sgl-project/sglang/pull/63335) | `dark/jit-cleanup-hopper-sm90` | 12.4min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/53008589613) |
| #53092794902<br>[#55917 [Fix] diffusion: Fix FP8 Ulysses exchange entry, step_precision gating, and kernel guardrails](https://github.com/sgl-project/sglang/pull/55917) | `fix/ulysses-fp8-exchange-guardrails` | 11.8min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/53092794902) |
| #53101567232<br>[#56629 [Feat] nex_n3: Add Nex-N3 support](https://github.com/sgl-project/sglang/pull/56629) | `nex-n3-support` | 7.4min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/53101567232) |
| #53090041275<br>[#54647 [Perf] model_loader: Read only the routed experts a particular rank stores](https://github.com/sgl-project/sglang/pull/54647) | `fix/load-only-local-experts` | 7.3min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/53090041275) |
| #53065815161<br>[#52715 [Fix] engine: Let the schedulers release in userspace on Engine.shutdown, and confirm their connection at startup](https://github.com/sgl-project/sglang/pull/52715) | `fix/engine-graceful-scheduler-shutdown` | 7.0min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/53065815161) |
| #53097291873 | `perf/linker-fast-first-layer-and-read-isolation` | 6.5min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/53097291873) |

---


## [Run #53103660543](https://github.com/sgl-project/sglang/actions/runs/53103660543)
- **分支**: `feat/inkling2-lora-v2`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53103660543

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.5min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340098) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.3min | 环境问题 | 测试日志未生成，作业在测试阶段未产出任何日志文件即结束，疑似测试进程异常退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340118) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.2min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340127) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340098

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未正常执行或提前崩溃（可能 setUpClass 阶段 server 启动失败/进程被 SIGKILL），需查看更早的省略日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340118

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未产出日志，作业提前结束，属环境/runner 侧问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340127

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442081388) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442083843) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340120) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340134) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53103660543/job/164442340155) |


## [Run #53101567232](https://github.com/sgl-project/sglang/actions/runs/53101567232)
- **分支**: `nex-n3-support`
- **总耗时**: 7.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53101567232

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.8min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似环境/启动阶段失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496126) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.7min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似 runner/容器环境异常导致用例未执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496129) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.1min | 环境问题 | 作业未产生测试日志，测试阶段疑似未执行或提前失败，无有效错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496162) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.5min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496172) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.6min | 环境问题 | 作业未产生测试日志，测试脚本未实际运行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496196) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.5min | 环境问题 | 作业在测试阶段未产生任何测试日志，/tmp/test-logs/*.log 不存在，疑似测试容器/进程未正常启动即退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496200) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中未见 Traceback 或 RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试未运行或提前退出，属环境/基础设施问题，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496126

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with path /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未真正运行或提前退出，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496129

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志仅显示下载 action、配置环境与清理，未出现测试执行输出；上传 /tmp/test-logs/*.log 时提示无文件，说明测试脚本未生成日志，可能 runner/容器环境异常导致测试未运行，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496162

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中无 Traceback/RuntimeError，仅见 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试阶段未真正运行或提前退出，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496172

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试执行或 Traceback 输出，说明测试阶段未真正运行，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496196

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅有 runner 初始化与清理，未见任何测试执行输出；上传 artifact 时提示 /tmp/test-logs/*.log 未找到，说明测试脚本未运行或提前失败，属环境/基础设施问题，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436496200

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436167969) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53101567232/job/164436167976) |


## [Run #53097291873](https://github.com/sgl-project/sglang/actions/runs/53097291873)
- **分支**: `perf/linker-fast-first-layer-and-read-isolation`
- **总耗时**: 6.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53097291873

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，未产出任何日志文件。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436411) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.0min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 runner/k8s 环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436418) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.7min | 环境问题 | 测试日志未生成，作业在测试阶段前即结束，疑似测试脚本未执行或提前退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436424) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.5min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/容器环境异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436432) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.5min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，未上传任何日志文件。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436435) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段无输出即结束，疑似 NPU 环境或 server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436493) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传，说明测试脚本未正常执行或提前退出（可能 setUpClass 阶段 server 启动失败/进程被杀），需查看被省略的中间日志确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436411

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅有 runner 初始化与清理，无测试输出；上传产物时提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产生日志，作业提前退出，属环境/基础设施问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436418

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理，说明测试未实际运行或容器内脚本异常退出，属环境/执行问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436424

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未产生日志，作业提前结束，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436432

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifacts 上传，且无 Traceback/RuntimeError 等真实错误信息；结合退出码 5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436435

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中未见测试执行输出，仅提示 /tmp/test-logs/*.log 未找到，说明用例未产生日志；结合退出码 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422436493

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422186168) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53097291873/job/164422186211) |


## [Run #53092794902](https://github.com/sgl-project/sglang/actions/runs/53092794902)
- **分支**: `fix/ulysses-fp8-exchange-guardrails`
- **总耗时**: 11.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53092794902

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.8min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536757932) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.7min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536757959) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.9min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536757971) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | 环境问题 | 日志被截断，仅见 artifact 上传与清理，未见真实错误；退出码5提示 unittest errors，疑为 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536758023) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | 环境问题 | 日志被截断，未见真实错误，仅见 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536758024) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536758027) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志或测试日志产物确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536757932

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均正常；中间省略段可能含真实错误（如 setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536757959

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536757971

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError。退出码5表示 unittest 有 errors，常见于 setUpClass 中 sglang server 启动失败（host OOM 或进程被 SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536758023

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，无 Traceback/RuntimeError；失败点应在省略的测试执行段，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536758024

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536758027

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536466459) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53092794902/job/164536466527) |


## [Run #53090041275](https://github.com/sgl-project/sglang/actions/runs/53090041275)
- **分支**: `fix/load-only-local-experts`
- **总耗时**: 7.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53090041275

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.4min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775118) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.7min | 环境问题 | 作业未产生测试日志，测试脚本未实际运行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775127) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775135) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.6min | 环境问题 | 作业未产生测试日志，测试脚本未实际运行或提前退出，导致无日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775155) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775175) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试执行前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775222) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试输出；结合退出码 5，最可能是 setUpClass 阶段 server 启动失败（如 host OOM 或进程被 SIGKILL），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775118

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无 Traceback/RuntimeError，仅见 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试未执行或提前退出，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775127

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，作业提前结束，缺少 Traceback/RuntimeError 等真实错误信息，疑似 runner 或容器环境异常导致测试未正常执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775135

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中仅见 runner 初始化与清理，未出现任何测试执行输出；上传时提示 /tmp/test-logs/*.log 未找到，说明测试阶段未生成日志（可能容器/环境启动失败或脚本提前退出），需查看被省略的中间段确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775155

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即失败；结合退出码5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775175

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试输出或 Traceback，说明测试脚本未实际运行或日志目录未挂载，属环境/runner 问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399775222

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399469561) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53090041275/job/164399499436) |


## [Run #53065815161](https://github.com/sgl-project/sglang/actions/runs/53065815161)
- **分支**: `fix/engine-graceful-scheduler-shutdown`
- **总耗时**: 7.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53065815161

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.8min | 环境问题 | 作业在测试执行前即结束，未生成任何测试日志，疑似 NPU 环境或 runner 侧异常导致用例未运行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540814) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.8min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出且无日志产物上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540820) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.5min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540833) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.4min | 环境问题 | 测试日志未生成，作业在测试执行阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540838) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 3.3min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，无有效日志可上传。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540893) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.3min | 环境问题 | 作业未产生测试日志，测试脚本未正常执行即结束，疑似 runner 环境或容器启动异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540894) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示上传 /tmp/test-logs/*.log 时无文件，说明测试脚本未产出日志；随后直接进入 post job cleanup，未见 Traceback/RuntimeError。结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），判断为 NPU 环境/资源问题，而非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540814

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中未见 Traceback/RuntimeError，仅提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即失败，疑似 setUpClass 阶段 server 启动失败（如 host OOM/SIGKILL）或环境异常，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540820

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中无 Traceback 或测试输出，仅提示 /tmp/test-logs/*.log 未找到，说明测试阶段未运行或提前退出，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540833

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即失败；结合退出码5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540838

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；作业在 k8s 执行阶段结束，缺少 Traceback 等真实错误信息，疑似测试进程未正常启动或提前退出，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540893

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中无 Traceback/RuntimeError，仅见 /tmp/test-logs/*.log 未找到、无 artifact 上传，随后直接进入 post job cleanup，说明测试阶段未真正运行，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399540894

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399271981) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53065815161/job/164399273048) |


## [Run #53009908830](https://github.com/sgl-project/sglang/actions/runs/53009908830)
- **分支**: `codex/bootstrap-admin-auth`
- **总耗时**: 22.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53009908830

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137479624) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志或 selected-test-logs artifact 确认（退出码 5 提示 unittest errors，可能为 setUpClass 阶段 server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137479624

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137068381) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137068419) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137479557) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137479599) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137479653) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137479919) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53009908830/job/164137481198) |


## [Run #53008589613](https://github.com/sgl-project/sglang/actions/runs/53008589613)
- **分支**: `dark/jit-cleanup-hopper-sm90`
- **总耗时**: 12.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53008589613

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见作业收尾与产物上传成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162273) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162320) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162323) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162337) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162356) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.3min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162380) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码 5 相关输出，无法定位具体失败原因，需查看完整日志中测试步骤部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162273

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试失败原因，无法据此判定。
  链接: https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162320

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志（尤其 setUpClass/server 启动报错）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162323

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段含真正失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162337

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段含实际失败原因，需查看完整日志或 artifact 中的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162356

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志才能判断是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164133162380

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164132693600) |
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53008589613/job/164132693637) |


## [Run #53002975191](https://github.com/sgl-project/sglang/actions/runs/53002975191)
- **分支**: `opt-joy-image-bitexact-joint-qkv-resnorm-bcg`
- **总耗时**: 15.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/53002975191

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.9min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378525) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.8min | 其他 | 日志被截断，仅见 artifact 上传与清理阶段，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378580) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378597) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.8min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378643) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378656) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段（含退出码 5 的 setUpClass 报错）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378525

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378580

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378597

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试失败原因，无法据此判定。
  链接: https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378643

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、测试日志 artifact 上传（905 字节）和 post job 清理，均正常；中间省略段可能含真实错误，需查看完整日志或 selected-test-logs artifact 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378656

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164113804924) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164113855477) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/53002975191/job/164114378594) |


---
*Auto-generated by ci_monitor.py*