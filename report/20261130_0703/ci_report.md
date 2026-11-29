# NPU CI 执行监控（2026-11-29）
**生成时间**: 2026-11-30 07:03
**统计窗口**: 按 run **完成时间**（北京时间 2026-11-29 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 2

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 19 个 | 失败 5 个 | 成功 Job 平均耗时 16.3min
- **Run 执行情况**: 成功 0 个 | 失败 2 个 | 成功 Run 平均耗时 0.0min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / run (0) | 27.5min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968737) |
| extra-b-test-2-npu-a3 / run (1) | 25.0min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968710) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 24.1min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141350515097) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 20.8min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141357032510) |
| extra-b-test-1-npu-a3 / run (0) | 20.6min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968685) |
| multimodal-gen-test-1-npu-a3 (1) | 20.6min | #46201879458 | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337383) |
| extra-b-test-1-npu-a3 / run (1) | 20.2min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968698) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 19.5min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141350515135) |
| extra-b-test-4-npu-a3 / run (0) | 18.6min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968757) |
| multimodal-gen-test-1-npu-a3 (0) | 18.3min | #46201879458 | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337384) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (1) | 33.2min | #46201879458 | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337378) |
| multimodal-gen-test-4-npu-a3 (0) | 28.8min | #46201879458 | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337394) |
| multimodal-gen-test-4-npu-a3 (0) | 24.9min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968654) |
| multimodal-gen-test-4-npu-a3 (1) | 16.4min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968625) |
| multimodal-gen-test-1-npu-a3 (0) | 13.8min | #46261391153 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968652) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| multimodal-gen-test-4-npu-a3 (1) | 2 | 0 | 2 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968625)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337378) |
| multimodal-gen-test-4-npu-a3 (0) | 2 | 0 | 2 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968654)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337394) |
| multimodal-gen-test-1-npu-a3 (0) | 2 | 1 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968652) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `ltx_2_ti2va_2npu` | 2 | 0 | 2 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968625)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337378) |
| `mova_360p_ti2va_2npu` | 2 | 0 | 2 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968654)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337394) |
| `wan2_1_t2v_1.3b_1_npu` | 2 | 1 | 1 | [multimodal-gen-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968652) |
| `wan2_2_t2v_14b_w8a8_2npu` | 2 | 1 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968654) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #46261391153<br>[#53562 [Refactor] diffusion: Keep the validated BCG checkpoints in one table](https://github.com/sgl-project/sglang/pull/53562) | `main` | 79.2min | 3 | multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46261391153) |
| #46201879458<br>[#53723 [Fix] [NPU] diffusion: Refresh Wan GT for BF16 UMT5](https://github.com/sgl-project/sglang/pull/53723) | `wan_ci_fix` | 36.5min | 2 | multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46201879458) |

---


## [Run #46261391153](https://github.com/sgl-project/sglang/actions/runs/46261391153)
- **分支**: `main`
- **总耗时**: 79.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46261391153

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 16.4min | 环境问题 | 多模态测试用例执行失败，退出码5表示unittest存在errors，疑似setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968625) |
| multimodal-gen-test-1-npu-a3 (0) | 13.8min | 环境问题 | multimodal 测试失败，上传了 diffusion-failures 产物，疑似 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968652) |
| multimodal-gen-test-4-npu-a3 (0) | 24.9min | 其他 | 多模态生成测试失败，失败产物已上传，但日志省略部分未显示具体错误 | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968654) |

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中省略了关键错误段，仅见测试失败产物diffusion-failures-npu-2-part1-1.zip上传。退出码5对应unittest errors，最常见为setUpClass时sglang server启动失败（host OOM或进程被SIGKILL），需查看省略的Traceback确认。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968625

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中段被省略，仅见上传 diffusion-failures-npu-1-part0-1.zip 失败产物，未见具体 Traceback。结合退出码 5 与产物命名，推测 setUpClass 阶段 sglang server 启动失败（如 OOM/SIGKILL），需查看省略段真实错误确认。
  - 失败用例: wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968652

- **multimodal-gen-test-4-npu-a3 (0)**: 作业运行约24分钟后上传 diffusion-failures-npu-2-part0-1.zip 失败产物，说明测试用例执行失败；但中间关键错误日志被省略，无法确认是 setUpClass 启动失败还是精度/性能问题，需查看完整日志或失败产物定位。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968654

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141341751323) |
| multimodal-gen-test-1-npu-a3 (1) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968617) |
| extra-b-test-1-npu-a3 / run (0) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968685) |
| extra-b-test-1-npu-a3 / run (1) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968698) |
| extra-b-test-2-npu-a3 / run (1) | 25.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968710) |
| extra-b-test-4-npu-a3 / run (1) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968715) |
| extra-b-test-16-npu-a3 / run (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968724) |
| extra-b-test-2-npu-a3 / run (0) | 27.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968737) |
| extra-b-test-8-npu-a3 / run (0) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968741) |
| extra-b-test-4-npu-a3 / run (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141342968757) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 24.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141350515097) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141350515135) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141350515140) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141350515162) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141357032483) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 20.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46261391153/job/141357032510) |


## [Run #46201879458](https://github.com/sgl-project/sglang/actions/runs/46201879458)
- **分支**: `wan_ci_fix`
- **总耗时**: 36.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46201879458

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 33.2min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 产物，疑似 server 启动失败或运行报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337378) |
| multimodal-gen-test-4-npu-a3 (0) | 28.8min | 环境问题 | 多模态生成测试用例执行失败，退出码5表示unittest存在errors，疑似setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337394) |

- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，未见具体 Traceback；作业退出后上传了 diffusion-failures-npu-2-part1-1.zip 失败产物，说明测试用例执行中出错（可能 setUpClass 阶段 server 启动失败或 OOM/SIGKILL），需查看该产物与中间日志确认根因。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337378

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被省略，未见具体Traceback。作业上传了diffusion-failures-npu-2-part0-1.zip失败产物，退出码5对应unittest errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看上传产物确认。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337394

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141155842847) |
| multimodal-gen-test-1-npu-a3 (1) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337383) |
| multimodal-gen-test-1-npu-a3 (0) | 18.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46201879458/job/141156337384) |


---
*Auto-generated by ci_monitor.py*