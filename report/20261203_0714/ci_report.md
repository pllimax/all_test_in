# NPU CI 执行监控（2026-12-02）
**生成时间**: 2026-12-03 07:08
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-02 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 13

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 141 个 | 失败 17 个 | 成功 Job 平均耗时 13.4min
- **Run 执行情况**: 成功 9 个 | 失败 4 个 | 成功 Run 平均耗时 45.2min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / run (1) | 44.1min | #46880727052 | [job link](https://github.com/sgl-project/sglang/actions/runs/46880727052/job/143461927343) |
| multimodal-gen-test-4-npu-a3 (1) | 38.8min | #46880727052 | [job link](https://github.com/sgl-project/sglang/actions/runs/46880727052/job/143461927366) |
| multimodal-gen-test-4-npu-a3 (0) | 37.4min | #46868738095 | [job link](https://github.com/sgl-project/sglang/actions/runs/46868738095/job/143420951832) |
| extra-b-test-1-npu-a3 / run (0) | 34.2min | #46880727052 | [job link](https://github.com/sgl-project/sglang/actions/runs/46880727052/job/143461927524) |
| extra-b-test-1-npu-a3 / run (1) | 33.3min | #46880727052 | [job link](https://github.com/sgl-project/sglang/actions/runs/46880727052/job/143461927570) |
| multimodal-gen-test-1-npu-a3 (0) | 32.5min | #46880727052 | [job link](https://github.com/sgl-project/sglang/actions/runs/46880727052/job/143461927177) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 31.3min | #46339588037 | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801380057) |
| multimodal-gen-test-4-npu-a3 (0) | 28.4min | #46880727052 | [job link](https://github.com/sgl-project/sglang/actions/runs/46880727052/job/143461927462) |
| extra-b-test-4-npu-a3 / run (1) | 28.2min | #46880727052 | [job link](https://github.com/sgl-project/sglang/actions/runs/46880727052/job/143461927698) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 27.8min | #46830702321 | [job link](https://github.com/sgl-project/sglang/actions/runs/46830702321/job/143322457311) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.5min | #46630582285 | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837252) |
| multimodal-gen-test-4-npu-a3 (0) | 31.8min | #46339588037 | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371716) |
| multimodal-gen-test-4-npu-a3 (1) | 23.1min | #46339588037 | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371515) |
| multimodal-gen-test-1-npu-a3 (0) | 19.6min | #46339588037 | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801372443) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 7.9min | #46887358592 | [job link](https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143548182308) |
| multimodal-gen-test-1-npu-a3 (0) | 4.3min | #46865807882 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552450) |
| multimodal-gen-test-1-npu-a3 (1) | 4.3min | #46865807882 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552515) |
| multimodal-gen-test-4-npu-a3 (0) | 4.2min | #46865807882 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552484) |
| multimodal-gen-test-4-npu-a3 (1) | 4.2min | #46865807882 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552642) |
| extra-b-test-1-npu-a3 / run (1) | 1.5min | #46865807882 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411599106) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-2-npu-a3 / run (1) | 13 | 12 | 0 | 1 | 0 | - |
| extra-b-test-2-npu-a3 / run (0) | 13 | 12 | 0 | 1 | 0 | - |
| extra-b-test-8-npu-a3 / run (0) | 7 | 6 | 0 | 1 | 0 | - |
| extra-b-test-4-npu-a3 / run (1) | 9 | 8 | 0 | 1 | 0 | - |
| extra-b-test-1-npu-a3 / run (1) | 9 | 8 | 0 | 1 | 0 | - |
| extra-b-test-1-npu-a3 / run (0) | 9 | 8 | 0 | 1 | 0 | - |
| extra-b-test-4-npu-a3 / run (0) | 9 | 8 | 0 | 1 | 0 | - |
| multimodal-gen-test-1-npu-a3 (0) | 4 | 2 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801372443) |
| multimodal-gen-test-4-npu-a3 (1) | 6 | 4 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371515) |
| extra-b-test-16-npu-a3 / run (0) | 6 | 5 | 0 | 1 | 0 | - |
| multimodal-gen-test-4-npu-a3 (0) | 6 | 4 | 1 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371716) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 9 | 8 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837252) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_moonlight_16b_a3b_bf16_1p_gsm8k.py` | 2 | 1 | 1 | [extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837252) |
| `ltx_2_ti2va_2npu` | 1 | 0 | 1 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371515) |
| `wan2_2_t2v_14b_w8a8_2npu` | 1 | 0 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371716) |
| `mova_360p_ti2va_2npu` | 1 | 0 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371716) |
| `wan2_1_t2v_1.3b_1_npu` | 1 | 0 | 1 | [multimodal-gen-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801372443) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #46630582285<br>[#53084 [Fix] [Ascend] hicache: Prewarm DeepSeek-V4 AiCPU kernels before Mooncake L3 setup](https://github.com/sgl-project/sglang/pull/53084) | `mooncake1125` | 78.0min | 1 | extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46630582285) |
| #46339588037<br>[#32602 [Feat] [NPU] quantization: :sparkles: Support online W4A4 MoE](https://github.com/sgl-project/sglang/pull/32602) | `junlin_qwen3.5_moe_w4a4` | 33.0min | 3 | multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46339588037) |
| #46887358592<br>[#44321 [Perf] [NPU] dsa: Token shard composes with the DCP KV gather](https://github.com/sgl-project/sglang/pull/44321) | `npu-dcp-token-shard-kv-gather` | 26.8min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46887358592) |
| #46865807882<br>[#54667 [CI] [NPU] test: Split NPU PR tests into key-path and extra blocks](https://github.com/sgl-project/sglang/pull/54667) | `npu/pr-key-path-extra-block` | 11.6min | 4 | multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/46865807882) |

---


## [Run #46887358592](https://github.com/sgl-project/sglang/actions/runs/46887358592)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 26.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46887358592

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 7.9min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143548182308) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 日志中段被省略，未见具体Traceback；退出码5表明unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看省略部分确认真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143548182308

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143535659305) |
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143535659473) |
| extra-b-test-2-npu-a3 / run (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143539213219) |
| extra-b-test-2-npu-a3 / run (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143539213645) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46887358592/job/143548182356) |


## [Run #46865807882](https://github.com/sgl-project/sglang/actions/runs/46865807882)
- **分支**: `npu/pr-key-path-extra-block`
- **总耗时**: 11.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46865807882

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / run (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411598831) |
| extra-b-test-16-npu-a3 / run (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411598835) |
| extra-b-test-4-npu-a3 / run (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411598884) |
| extra-b-test-2-npu-a3 / run (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411598929) |
| extra-b-test-2-npu-a3 / run (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411598938) |
| extra-b-test-8-npu-a3 / run (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411599038) |
| extra-b-test-1-npu-a3 / run (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411599042) |
| extra-b-test-1-npu-a3 / run (1) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411599106) |
| multimodal-gen-test-1-npu-a3 (0) | 4.3min | 环境问题 | 日志中未见实际测试错误，仅显示未找到 diffusion-failures 目录，作业失败原因被省略部分隐藏。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552450) |
| multimodal-gen-test-4-npu-a3 (0) | 4.2min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 产物，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552484) |
| multimodal-gen-test-1-npu-a3 (1) | 4.3min | 环境问题 | 日志中未见明确错误，但用例退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552515) |
| multimodal-gen-test-4-npu-a3 (1) | 4.2min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 产物，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552642) |









- **multimodal-gen-test-1-npu-a3 (0)**: 可见日志仅有 Node 弃用警告和 'No files were found with the provided path: diffusion-failures/'，无 Traceback 或 RuntimeError。中间省略段可能含真实错误，需查看完整日志确认是否为 server 启动失败或 OOM。
  链接: https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552450

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被省略，仅见上传 diffusion-failures-npu-2-part0-3.zip（678字节）及退出码5，符合 unittest errors，常见于 setUpClass 时 server 启动失败（host OOM/进程被 SIGKILL），需查看省略段 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552484

- **multimodal-gen-test-1-npu-a3 (1)**: 日志仅显示Node弃用警告和diffusion-failures目录无文件可上传，未捕获真实Traceback；结合退出码5，推断为server启动阶段异常（OOM/SIGKILL）导致setUpClass报错，属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552515

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中段被省略，仅见上传 diffusion-failures-npu-2-part1-3.zip（623字节）及退出码5，符合 unittest errors，通常为 setUpClass 时 sglang server 启动失败（如 host OOM/进程被 SIGKILL）。需查看省略段 Traceback 确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143414552642

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411149457) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46865807882/job/143411173107) |


## [Run #46630582285](https://github.com/sgl-project/sglang/actions/runs/46630582285)
- **分支**: `mooncake1125`
- **总耗时**: 78.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46630582285

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.5min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837252) |

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志中段被省略，未见具体Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看上传的测试日志artifact确认真实错误。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837252

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143149564061) |
| Recommend tests from coverage | 1.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143149564184) |
| multimodal-gen-test-4-npu-a3 (0) | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662529) |
| multimodal-gen-test-4-npu-a3 (1) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662603) |
| extra-b-test-4-npu-a3 / run (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662699) |
| extra-b-test-4-npu-a3 / run (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662703) |
| extra-b-test-1-npu-a3 / run (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662745) |
| extra-b-test-2-npu-a3 / run (0) | 21.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662786) |
| extra-b-test-1-npu-a3 / run (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662808) |
| extra-b-test-2-npu-a3 / run (1) | 22.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662811) |
| extra-b-test-8-npu-a3 / run (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662842) |
| extra-b-test-16-npu-a3 / run (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143151662886) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837232) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837306) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46630582285/job/143161837342) |


## [Run #46339588037](https://github.com/sgl-project/sglang/actions/runs/46339588037)
- **分支**: `junlin_qwen3.5_moe_w4a4`
- **总耗时**: 33.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46339588037

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 23.1min | 其他 | 日志被截断，未见真实错误，仅显示上传了 diffusion-failures 工件，无法确定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371515) |
| multimodal-gen-test-4-npu-a3 (0) | 31.8min | 环境问题 | 多模态生成测试用例执行失败，上传了 diffusion-failures 产物，疑似 server 启动失败导致 unittest errors | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371716) |
| multimodal-gen-test-1-npu-a3 (0) | 19.6min | 环境问题 | multimodal 测试用例执行失败，退出码5表示 unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801372443) |

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中间省略，可见部分只有 runner 初始化、artifact 上传和清理，没有 Traceback/RuntimeError。工件名 diffusion-failures-npu-2-part1-3 暗示 diffusion 用例失败，但具体错误需查看完整日志或该工件。
  - 失败用例: ltx_2_ti2va_2npu, ltx_2_ti2va_2npu, ltx_2_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371515

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中上传了 diffusion-failures-npu-2-part0-3.zip 失败产物，说明测试用例运行出错；结合退出码 5 表示 unittest 存在 errors，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看产物中的 Traceback 确认。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu, wan2_2_t2v_14b_w8a8_2npu, mova_360p_ti2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801371716

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中上传了 diffusion-failures-npu-1-part0-3.zip 失败产物，说明测试用例报错。退出码5对应 unittest errors，最常见为 setUpClass 时 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看上传的失败产物确认具体 Traceback。
  - 失败用例: wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu, wan2_1_t2v_1.3b_1_npu
  链接: https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801372443

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801373664) |
| Recommend tests from coverage | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801374306) |
| extra-b-test-8-npu-a3 / run (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801374793) |
| extra-b-test-16-npu-a3 / run (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801375785) |
| extra-b-test-1-npu-a3 / run (1) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801375878) |
| multimodal-gen-test-1-npu-a3 (1) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801376149) |
| extra-b-test-2-npu-a3 / run (1) | 25.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801376374) |
| extra-b-test-2-npu-a3 / run (0) | 22.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801376582) |
| extra-b-test-4-npu-a3 / run (0) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801377261) |
| extra-b-test-4-npu-a3 / run (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801378814) |
| extra-b-test-1-npu-a3 / run (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801379062) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801379856) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 31.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801380057) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801381200) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801381449) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 22.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801384560) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142801385333) |
| Analyze failure report / cross-reference failures with recommendations | 0.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46339588037/job/142824795862) |


---
*Auto-generated by ci_monitor.py*