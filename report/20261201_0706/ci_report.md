# NPU CI 执行监控（2026-11-30）
**生成时间**: 2026-12-01 07:06
**统计窗口**: 按 run **完成时间**（北京时间 2026-11-30 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 15

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 106 个 | 失败 25 个 | 成功 Job 平均耗时 12.7min
- **Run 执行情况**: 成功 6 个 | 失败 9 个 | 成功 Run 平均耗时 47.7min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.9min | #46346826615 | [job link](https://github.com/sgl-project/sglang/actions/runs/46346826615/job/141622048056) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 34.2min | #46336882077 | [job link](https://github.com/sgl-project/sglang/actions/runs/46336882077/job/141588699010) |
| multimodal-gen-test-1-npu-a3 (1) | 30.2min | #46332840281 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389525) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 30.1min | #46336859582 | [job link](https://github.com/sgl-project/sglang/actions/runs/46336859582/job/141584676138) |
| multimodal-gen-test-4-npu-a3 (0) | 29.2min | #46395149027 | [job link](https://github.com/sgl-project/sglang/actions/runs/46395149027/job/141768501429) |
| extra-b-test-2-npu-a3 / run (1) | 28.5min | #46349334297 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442105) |
| extra-b-test-2-npu-a3 / run (0) | 25.5min | #46332840281 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618388717) |
| extra-b-test-2-npu-a3 / run (1) | 25.5min | #46332840281 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389251) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 25.5min | #46332840281 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618390551) |
| multimodal-gen-test-1-npu-a3 (1) | 24.9min | #46285614318 | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093641) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 36.8min | #46332840281 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387822) |
| multimodal-gen-test-4-npu-a3 (0) | 35.0min | #46349334297 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441960) |
| multimodal-gen-test-4-npu-a3 (0) | 34.5min | #46285614318 | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093588) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.2min | #46349334297 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279270) |
| multimodal-gen-test-4-npu-a3 (1) | 27.4min | #46332840281 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387861) |
| multimodal-gen-test-4-npu-a3 (1) | 25.2min | #46285614318 | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093637) |
| multimodal-gen-test-4-npu-a3 (1) | 23.8min | #46389572292 | [job link](https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315811) |
| multimodal-gen-test-4-npu-a3 (0) | 23.7min | #46389572292 | [job link](https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315999) |
| multimodal-gen-test-4-npu-a3 (1) | 17.3min | #46349334297 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441936) |
| multimodal-gen-test-1-npu-a3 (0) | 13.8min | #46332840281 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387482) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| multimodal-gen-test-4-npu-a3 (0) | 7 | 1 | 3 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441960)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387822)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093588) |
| multimodal-gen-test-4-npu-a3 (1) | 7 | 1 | 3 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441936)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387861)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093637) |
| multimodal-gen-test-1-npu-a3 (0) | 7 | 3 | 2 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441922)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387482) |
| extra-b-test-1-npu-a3 / run (1) | 8 | 5 | 2 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141581298834)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141572229121) |
| extra-b-test-2-npu-a3 / run (0) | 7 | 5 | 0 | 1 | 1 | - |
| extra-b-test-2-npu-a3 / run (1) | 6 | 5 | 0 | 1 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 8 | 7 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279270) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `ltx_2_ti2va_2npu` | 4 | 1 | 3 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441936)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387861)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093637) |
| `mova_360p_ti2va_2npu` | 3 | 0 | 3 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441960)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387822)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093588) |
| `wan2_1_t2v_1.3b_1_npu` | 4 | 2 | 2 | [multimodal-gen-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441922)<br>[multimodal-gen-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387482) |
| `wan2_2_t2v_14b_w8a8_2npu` | 3 | 1 | 2 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441960)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387822) |
| `npu_dsv4_hicache_l2_pool.py` | 4 | 2 | 2 | [extra-b-test-1-npu-a3 / run (1)](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141581298834)<br>[extra-b-test-1-npu-a3 / run (1)](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141572229121) |
| `npu_moonlight_16b_a3b_bf16_1p_gsm8k.py` | 2 | 1 | 1 | [extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279270) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #46349334297<br>[#53527 [Refactor] [NPU] operators: Route 33 TorchNPU operators through sgl-kernel-npu](https://github.com/sgl-project/sglang/pull/53527) | `sgl-kernel-npu-refactor` | 68.9min | 4 | multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46349334297) |
| #46332840281<br>[#53960 [CI] docker: Bump NPU kernel and memfabric versions](https://github.com/sgl-project/sglang/pull/53960) | `main` | 45.3min | 3 | multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46332840281) |
| #46285614318<br>[#53723 [Fix] [NPU] diffusion: Refresh Wan GT for BF16 UMT5](https://github.com/sgl-project/sglang/pull/53723) | `wan_ci_fix` | 37.7min | 2 | multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46285614318) |
| #46389572292<br>[#53723 [Fix] [NPU] diffusion: Refresh Wan GT for BF16 UMT5](https://github.com/sgl-project/sglang/pull/53723) | `wan_ci_fix` | 27.4min | 2 | multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46389572292) |
| #46344213426 | `fix/npu-prefill-graph-b060` | 20.2min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46344213426) |
| #46334188025 | `dsv41-a5-hicache-l2` | 13.4min | 1 | extra-b-test-1-npu-a3 / run (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46334188025) |
| #46336949976 | `dsv41-a5-hicache-l2` | 12.7min | 1 | extra-b-test-1-npu-a3 / run (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46336949976) |
| #46348031880 | `sgl-kernel-npu-refactor` | 9.2min | 6 | extra-b-test-16-npu-a3 / run (0), extra-b-test-1-npu-a3 / run (0), extra-b-test-1-npu-a3 / run (1), extra-b-test-4-npu-a3 / run (1), extra-b-test-4-npu-a3 / run (0), extra-b-test-2-npu-a3 / run (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46348031880) |
| #46393846813<br>[#53723 [Fix] [NPU] diffusion: Refresh Wan GT for BF16 UMT5](https://github.com/sgl-project/sglang/pull/53723) | `wan_ci_fix` | 8.8min | 4 | multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46393846813) |

---


## [Run #46393846813](https://github.com/sgl-project/sglang/actions/runs/46393846813)
- **分支**: `wan_ci_fix`
- **总耗时**: 8.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46393846813

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 5.7min | 环境问题 | multimodal 测试失败，上传了 diffusion-failures 工件，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936430) |
| multimodal-gen-test-4-npu-a3 (1) | 5.7min | 环境问题 | 多模态生成测试中 sglang server 启动失败，导致 unittest 出现 errors（退出码 5） | [job link](https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936468) |
| multimodal-gen-test-1-npu-a3 (0) | 5.4min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 工件，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936569) |
| multimodal-gen-test-1-npu-a3 (1) | 5.6min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 产物，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936609) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中段被省略，仅见退出后上传 diffusion-failures-npu-2-part0-1.zip（1277字节），说明用例执行失败并收集了失败产物；结合退出码 5 与背景知识，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM/进程被 SIGKILL），需查看省略段 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936430

- **multimodal-gen-test-4-npu-a3 (1)**: 日志显示作业上传了 diffusion-failures-npu-2-part1 失败产物，说明测试用例执行失败；结合退出码 5 与背景知识，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），而非用例未收集。
  链接: https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936468

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中段被省略，未见具体 Traceback；作业退出码 5 对应 unittest errors，常见于 setUpClass 时 server 启动失败（如 host OOM、进程被 SIGKILL）。已上传 diffusion-failures-npu-1-part0-1.zip（1209 字节），需查看该工件确认真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936569

- **multimodal-gen-test-1-npu-a3 (1)**: 日志中省略部分应含真实 Traceback；作业退出码 5 表示 unittest 存在 errors，最常见为 setUpClass 时 sglang server 启动失败（host OOM 或进程被 SIGKILL）。产物名 diffusion-failures-npu-1-part1-1 也印证用例执行阶段出错，非用例未收集。
  链接: https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763936609

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46393846813/job/141763124932) |


## [Run #46389572292](https://github.com/sgl-project/sglang/actions/runs/46389572292)
- **分支**: `wan_ci_fix`
- **总耗时**: 27.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46389572292

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 23.8min | 环境问题 | multimodal 测试用例执行失败，退出码 5 表示 unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315811) |
| multimodal-gen-test-4-npu-a3 (0) | 23.7min | 环境问题 | 多模态测试用例执行失败，上传了 diffusion-failures 产物，疑似 server 启动失败导致 unittest errors | [job link](https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315999) |

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中上传了 diffusion-failures-npu-2-part1-1.zip 失败产物，说明测试用例运行出错。退出码 5 对应 unittest errors，最常见为 setUpClass 时 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看上传的失败产物确认具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315811

- **multimodal-gen-test-4-npu-a3 (0)**: 日志显示作业上传了 diffusion-failures-npu-2-part0-1.zip 失败产物，说明测试用例运行出错；结合退出码 5 的约定，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看产物中的 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315999

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141748591345) |
| multimodal-gen-test-1-npu-a3 (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315655) |
| multimodal-gen-test-1-npu-a3 (1) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46389572292/job/141749315794) |


## [Run #46349334297](https://github.com/sgl-project/sglang/actions/runs/46349334297)
- **分支**: `sgl-kernel-npu-refactor`
- **总耗时**: 68.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46349334297

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-1-npu-a3 (0) | 12.9min | 环境问题 | multimodal 测试失败，上传了 diffusion-failures 产物，疑似 server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441922) |
| multimodal-gen-test-4-npu-a3 (1) | 17.3min | 环境问题 | 多模态生成测试作业失败，上传了 diffusion-failures 工件，疑似 NPU 上 server 启动或运行异常 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441936) |
| multimodal-gen-test-4-npu-a3 (0) | 35.0min | 环境问题 | 多模态生成测试作业失败，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441960) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.2min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279270) |

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中上传了 diffusion-failures-npu-1-part0-2.zip 失败产物，说明测试用例执行出错；结合退出码 5 与 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL）的常见原因，判断为环境问题而非用例收集问题。
  - 失败用例: wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441922

- **multimodal-gen-test-4-npu-a3 (1)**: 日志被省略，仅见上传 diffusion-failures-npu-2-part1-2.zip 工件，说明测试用例产生失败记录；结合退出码 5 常见于 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看省略段 Traceback 确认具体错误。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441936

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被省略，仅见失败产物 diffusion-failures-npu-2-part0-2.zip 上传成功，未见具体 Traceback。按退出码 5 推断为 unittest errors，最常见是 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看省略段真实错误确认。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441960

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 可见日志仅含 runner 初始化、action 下载、artifact 上传和清理，中间省略部分才是测试执行与报错所在。退出码 5 提示 unittest 有 errors（可能 setUpClass 中 server 启动失败），但无 Traceback 可证，需查看完整日志或上传的测试日志 artifact。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279270

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141620372990) |
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141620373023) |
| multimodal-gen-test-1-npu-a3 (1) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441953) |
| extra-b-test-4-npu-a3 / run (1) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621441992) |
| extra-b-test-16-npu-a3 / run (0) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442007) |
| extra-b-test-8-npu-a3 / run (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442019) |
| extra-b-test-2-npu-a3 / run (0) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442056) |
| extra-b-test-1-npu-a3 / run (0) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442082) |
| extra-b-test-2-npu-a3 / run (1) | 28.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442105) |
| extra-b-test-1-npu-a3 / run (1) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442122) |
| extra-b-test-4-npu-a3 / run (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141621442132) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279309) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279328) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46349334297/job/141631279332) |


## [Run #46348031880](https://github.com/sgl-project/sglang/actions/runs/46348031880)
- **分支**: `sgl-kernel-npu-refactor`
- **总耗时**: 9.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46348031880

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 4.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707045) |
| multimodal-gen-test-1-npu-a3 (0) | 4.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707053) |
| multimodal-gen-test-1-npu-a3 (1) | 4.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707079) |
| multimodal-gen-test-4-npu-a3 (1) | 4.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707098) |
| extra-b-test-16-npu-a3 / run (0) | 1.2min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707150) |
| extra-b-test-1-npu-a3 / run (0) | 4.3min | 环境问题 | 日志中未见明确错误，但用例退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707213) |
| extra-b-test-1-npu-a3 / run (1) | 2.1min | 环境问题 | 测试日志文件缺失，未生成 /tmp/test-logs/*.log，疑似测试脚本未正常执行或提前退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707229) |
| extra-b-test-4-npu-a3 / run (1) | 4.4min | 环境问题 | 测试脚本退出码5，unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707231) |
| extra-b-test-8-npu-a3 / run (0) | 4.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707249) |
| extra-b-test-4-npu-a3 / run (0) | 1.6min | 环境问题 | 测试日志未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707255) |
| extra-b-test-2-npu-a3 / run (0) | 1.2min | 环境问题 | 测试日志文件未生成，用例脚本未产出任何日志，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707478) |





- **extra-b-test-16-npu-a3 / run (0)**: 日志显示 /tmp/test-logs/*.log 无文件可上传，说明测试脚本未产出日志；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 OOM 或进程被 SIGKILL），但日志中未捕获具体 Traceback，需查看更早的省略部分确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707150

- **extra-b-test-1-npu-a3 / run (0)**: 日志省略了关键错误段，仅见artifact上传与清理。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM/SIGKILL），需查看被省略的Traceback确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707213

- **extra-b-test-1-npu-a3 / run (1)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试用例未产出日志，可能 server 启动失败或脚本异常退出，需查看中间省略部分确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707229

- **extra-b-test-4-npu-a3 / run (1)**: 日志中段被省略，未见具体 Traceback；退出码5表示 unittest 有 errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL）。需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707231


- **extra-b-test-4-npu-a3 / run (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707255

- **extra-b-test-2-npu-a3 / run (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传，说明测试脚本未正常执行或提前退出；结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未捕获到具体 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141618707478

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141617531508) |
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46348031880/job/141617531510) |


## [Run #46344213426](https://github.com/sgl-project/sglang/actions/runs/46344213426)
- **分支**: `fix/npu-prefill-graph-b060`
- **总耗时**: 20.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46344213426

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / run (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46344213426/job/141604296131) |
| extra-b-test-2-npu-a3 / run (0) | 4.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46344213426/job/141604296155) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46344213426/job/141602887543) |
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46344213426/job/141602887549) |


## [Run #46336949976](https://github.com/sgl-project/sglang/actions/runs/46336949976)
- **分支**: `dsv41-a5-hicache-l2`
- **总耗时**: 12.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46336949976

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / run (1) | 7.0min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141581298834) |

- **extra-b-test-1-npu-a3 / run (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  - 失败用例: npu_dsv4_hicache_l2_pool.py, npu_dsv4_hicache_l2_pool.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141581298834

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141580267642) |
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141580267685) |
| extra-b-test-4-npu-a3 / run (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141581298792) |
| extra-b-test-4-npu-a3 / run (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141581298840) |
| extra-b-test-1-npu-a3 / run (0) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46336949976/job/141581298859) |


## [Run #46334188025](https://github.com/sgl-project/sglang/actions/runs/46334188025)
- **分支**: `dsv41-a5-hicache-l2`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46334188025

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / run (1) | 5.9min | 环境问题 | 测试脚本退出码5，unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141572229121) |

- **extra-b-test-1-npu-a3 / run (1)**: 日志中段被省略，未见具体 Traceback；但退出码5对应 unittest errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL）。建议查看上传的 selected-test-logs 工件确认真实异常。
  - 失败用例: npu_dsv4_hicache_l2_pool.py, npu_dsv4_hicache_l2_pool.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141572229121

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141570782444) |
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141570782445) |
| extra-b-test-1-npu-a3 / run (0) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141572229098) |
| extra-b-test-4-npu-a3 / run (0) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141572229130) |
| extra-b-test-4-npu-a3 / run (1) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46334188025/job/141572229269) |


## [Run #46332840281](https://github.com/sgl-project/sglang/actions/runs/46332840281)
- **分支**: `main`
- **总耗时**: 45.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46332840281

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-1-npu-a3 (0) | 13.8min | 环境问题 | 多模态生成测试用例执行失败，退出码5表示unittest存在errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387482) |
| multimodal-gen-test-4-npu-a3 (0) | 36.8min | 环境问题 | 多模态生成测试用例执行失败，上传了 diffusion-failures 产物，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387822) |
| multimodal-gen-test-4-npu-a3 (1) | 27.4min | 其他 | 日志被截断，缺少实际测试错误信息，无法确定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387861) |

- **multimodal-gen-test-1-npu-a3 (0)**: 日志被省略，仅见失败产物diffusion-failures-npu-1-part0-4.zip上传。退出码5表明unittest有errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看省略部分Traceback确认。
  - 失败用例: wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387482

- **multimodal-gen-test-4-npu-a3 (0)**: 日志末尾显示上传 diffusion-failures-npu-2-part0-4.zip 失败产物，说明测试用例运行出错（退出码 5 对应 unittest errors），常见于 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL）。日志省略了中间 Traceback，需查看上传的失败产物确认具体异常。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387822

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志仅包含 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-4.zip）和清理步骤，中间省略部分未显示 Traceback/RuntimeError。退出码 5 提示 unittest 存在 errors，可能为 setUpClass 中 server 启动失败，但需查看完整日志确认。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618387861

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618388477) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618388664) |
| extra-b-test-2-npu-a3 / run (0) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618388717) |
| extra-b-test-1-npu-a3 / run (0) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389062) |
| extra-b-test-2-npu-a3 / run (1) | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389251) |
| multimodal-gen-test-1-npu-a3 (1) | 30.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389525) |
| extra-b-test-8-npu-a3 / run (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389697) |
| extra-b-test-1-npu-a3 / run (1) | 22.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389700) |
| extra-b-test-16-npu-a3 / run (0) | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618389834) |
| extra-b-test-4-npu-a3 / run (1) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618390019) |
| extra-b-test-4-npu-a3 / run (0) | 20.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618390194) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 25.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618390551) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618390639) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618391071) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 24.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618391085) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618391264) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 22.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46332840281/job/141618391699) |


## [Run #46285614318](https://github.com/sgl-project/sglang/actions/runs/46285614318)
- **分支**: `wan_ci_fix`
- **总耗时**: 37.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46285614318

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 34.5min | 环境问题 | 多模态生成测试失败，上传了 diffusion-failures 产物，疑似 server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093588) |
| multimodal-gen-test-4-npu-a3 (1) | 25.2min | 其他 | 日志被截断，缺少真实错误信息，无法确定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093637) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志显示作业上传了 diffusion-failures-npu-2-part0-1.zip 失败产物，说明测试用例执行出错；结合退出码 5 的约定，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看产物中的 Traceback 确认具体错误。
  - 失败用例: mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093588

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志仅为 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-1.zip）和清理阶段，中间省略部分未包含 Traceback/RuntimeError 等错误，退出码 5 的具体原因无法从现有日志判断，需查看完整日志中 setUpClass 阶段 server 启动相关报错。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093637

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141417553993) |
| multimodal-gen-test-1-npu-a3 (1) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093641) |
| multimodal-gen-test-1-npu-a3 (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46285614318/job/141418093658) |


---
*Auto-generated by ci_monitor.py*