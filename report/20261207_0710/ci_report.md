# NPU CI 执行监控（2026-12-06）
**生成时间**: 2026-12-07 07:09
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-06 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 85

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 510 个 | 失败 22 个 | 成功 Job 平均耗时 8.7min
- **Run 执行情况**: 成功 76 个 | 失败 9 个 | 成功 Run 平均耗时 14.1min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 37.6min | #47295293417 | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802610856) |
| multimodal-gen-test-4-npu-a3 (1) | 33.7min | #47480250486 | [job link](https://github.com/sgl-project/sglang/actions/runs/47480250486/job/145802243176) |
| multimodal-gen-test-4-npu-a3 (1) | 32.7min | #47295293417 | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802610765) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.6min | #47509064444 | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881910) |
| multimodal-gen-test-1-npu-a3 (1) | 27.3min | #47295293417 | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802610803) |
| multimodal-gen-test-4-npu-a3 (0) | 26.1min | #47509064444 | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932960724) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.8min | #47480250486 | [job link](https://github.com/sgl-project/sglang/actions/runs/47480250486/job/145801210535) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.8min | #47244802124 | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336370) |
| multimodal-gen-test-4-npu-a3 (0) | 25.6min | #47480250486 | [job link](https://github.com/sgl-project/sglang/actions/runs/47480250486/job/145802243145) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.3min | #47295293417 | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547174) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.8min | #47658389347 | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398475) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | #47658389347 | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398507) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.1min | #47658389347 | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398410) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | #47295293417 | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547284) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | #47623573714 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357313) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.9min | #47623573714 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357328) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.9min | #47623573714 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357358) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | #47623573714 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357285) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.8min | #47623573714 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357317) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.8min | #47623573714 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357335) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 48 | 42 | 4 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398410)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018702475)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947547267)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547284) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 5 | 3 | 1 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932961075) |
| extra-a-test-npu | 85 | 84 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146135950107) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 48 | 45 | 1 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398507) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 63 | 60 | 1 | 0 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398475) |
| multimodal-gen-test-4-npu-a3 (1) | 4 | 3 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599428) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `test_attend_packed_segments_matches_per_segment_calls` | 2 | 0 | 2 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018702475)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947547267) |
| `vision_backend_selection.py` | 3 | 1 | 2 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018702475)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947547267) |
| `npu_dsv41_low_ratio_backend.py` | 9 | 8 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146135950107) |
| `npu_gptq_moe.py` | 5 | 4 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398507) |
| `npu_pd_disaggregation.py` | 5 | 4 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398475) |
| `npu_tp1_bf16.py` | 5 | 4 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398410) |
| `dspark_npu_dispatch.py` | 2 | 1 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547284) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #47295293417<br>[#55174 [Feat] [NPU] startup: Make sgl-kernel-npu optional](https://github.com/sgl-project/sglang/pull/55174) | `npu/optional-sgl-kernel-npu-imports` | 46.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47295293417) |
| #47509064444<br>[#36072 [Refactor] [NPU] stream: centralize stream management](https://github.com/sgl-project/sglang/pull/36072) | `feature/issue-1104-stream-refactor` | 32.7min | 1 | extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47509064444) |
| #47244802124<br>[#49271 [Feat] [NPU] dcp: Switch MLA and DSA to token sharding](https://github.com/sgl-project/sglang/pull/49271) | `exp/npu-dsa-token-dcp-pd` | 29.6min | 1 | multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47244802124) |
| #47666363192<br>[#50811 [Feat] hisparse: Add the shared HiCache backend](https://github.com/sgl-project/sglang/pull/50811) | `lgd/pr/hisparse-hicache-3/n` | 17.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47666363192) |
| #47658389347<br>[#50111 [Feat] HiCache: Support page_unified for DeepSeek V4/V4.1 and DSA pools](https://github.com/sgl-project/sglang/pull/50111) | `codex/page-unified-dsv4-dsa` | 17.4min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47658389347) |
| #47623573714<br>[#51364 [Feat] nemotron-decision: Add Nemotron Decision 8B support](https://github.com/sgl-project/sglang/pull/51364) | `feat/nemotron-decision-current` | 7.8min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47623573714) |
| #47630811030<br>[#53975 [Feat] mooncake: Lend unused engine HBM to the Mooncake pool](https://github.com/sgl-project/sglang/pull/53975) | `feat/mooncake-hbm-lending` | 6.5min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47630811030) |
| #47629462194<br>[#55725 [Refactor] kimi-k3: Run multi-segment vision SDPA through sdpa_packed_segments](https://github.com/sgl-project/sglang/pull/55725) | `vit-kimi-segment-sdpa` | 6.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47629462194) |
| #47606827139<br>[#55671 [Perf] vision: Share one per-segment SDPA loop, batching equal short segments](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 6.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47606827139) |

---


## [Run #47666363192](https://github.com/sgl-project/sglang/actions/runs/47666363192)
- **分支**: `lgd/pr/hisparse-hicache-3/n`
- **总耗时**: 17.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47666363192

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_npu_dsv41_low_ratio_backend.py 用例执行失败（exit code 1） | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146135950107) |

- **extra-a-test-npu**: 该 NPU attention 单测文件运行失败，其余同目录用例均通过，说明是该用例自身逻辑或环境依赖问题，需查看其 Traceback 定位具体异常。
  - 失败用例: npu_dsv41_low_ratio_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146135950107

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146135956237) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146136217026) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146136217028) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146136217035) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146136217039) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146136217057) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47666363192/job/146136217064) |


## [Run #47658389347](https://github.com/sgl-project/sglang/actions/runs/47658389347)
- **分支**: `codex/page-unified-dsv4-dsa`
- **总耗时**: 17.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47658389347

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398410) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.8min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398475) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398507) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_tp1_bf16.py, npu_tp1_bf16.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398410

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398475

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_gptq_moe.py, npu_gptq_moe.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398507

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110163601) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110169405) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398495) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398547) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47658389347/job/146110398619) |


## [Run #47630811030](https://github.com/sgl-project/sglang/actions/runs/47630811030)
- **分支**: `feat/mooncake-hbm-lending`
- **总耗时**: 6.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47630811030

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.2min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042922) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042931) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.3min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042954) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.3min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042968) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.3min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042999) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.5min | 环境问题 | 测试日志未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023043006) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未捕获具体 Traceback，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042922

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中间省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时server启动失败（如host OOM或SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042931

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，未见Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042954

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志被省略，未见具体Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042968

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023042999

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码 5 提示 unittest errors，最可能是 setUpClass 阶段 server 启动失败（如 OOM 或进程被 SIGKILL），需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146023043006

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146022828606) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47630811030/job/146022828612) |


## [Run #47629462194](https://github.com/sgl-project/sglang/actions/runs/47629462194)
- **分支**: `vit-kimi-segment-sdpa`
- **总耗时**: 6.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47629462194

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.1min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018702475) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018702475

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018509703) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018509744) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47629462194/job/146018702486) |


## [Run #47623573714](https://github.com/sgl-project/sglang/actions/runs/47623573714)
- **分支**: `feat/nemotron-decision-current`
- **总耗时**: 7.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47623573714

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357285) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | 其他 | 日志被截断，缺少真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357313) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.8min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357317) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.9min | 环境问题 | 日志中未见明确错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357328) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.8min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357335) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.9min | 环境问题 | 日志中未见测试失败的具体错误，作业在 artifact 上传后正常清理结束，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357358) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中间省略，仅见artifact上传与清理，无Traceback。按背景，退出码5多为setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357285

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅包含 runner 初始化、action 下载、artifact 上传和清理等正常步骤，中间省略部分可能含 Traceback，但未提供。无法确认是否为 setUpClass 中 server 启动失败或退出码 5 的具体来源，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357313

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357317

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志末尾仅显示artifact上传成功和清理步骤，未包含测试执行的真实Traceback。退出码5表示unittest有errors，常见于setUpClass中server启动失败（OOM/SIGKILL），需查看被省略的中间日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357328

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357335

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅含 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；关键测试执行段被省略，无法定位 Traceback。若退出码为 5，多为 setUpClass 中 sglang server 启动失败（如 host OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000357358

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000177342) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47623573714/job/146000177358) |


## [Run #47606827139](https://github.com/sgl-project/sglang/actions/runs/47606827139)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 6.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47606827139

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.0min | 环境问题 | 日志中未见测试用例执行失败的具体错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947547267) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅显示 checkout、下载 action、上传 artifact 及 post job cleanup，均成功；关键测试执行段被省略，无法定位 Traceback。若退出码为 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），需查看完整日志确认。
  - 失败用例: test_attend_packed_segments_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947547267

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947357367) |
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947357382) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47606827139/job/145947547247) |


## [Run #47509064444](https://github.com/sgl-project/sglang/actions/runs/47509064444)
- **分支**: `feature/issue-1104-stream-refactor`
- **总耗时**: 32.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47509064444

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 4.5min | 环境问题 | 性能测试日志文件未生成，测试脚本可能未正常执行或提前退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932961075) |

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码5，推测 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致测试未产出日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932961075

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931655611) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931663966) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881859) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881868) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881872) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881906) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881910) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 22.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881931) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881933) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145931881949) |
| multimodal-gen-test-4-npu-a3 (1) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932960672) |
| multimodal-gen-test-1-npu-a3 (1) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932960688) |
| multimodal-gen-test-4-npu-a3 (0) | 26.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932960724) |
| multimodal-gen-test-1-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932960774) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 19.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932961125) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932961132) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932961134) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47509064444/job/145932961173) |


## [Run #47295293417](https://github.com/sgl-project/sglang/actions/runs/47295293417)
- **分支**: `npu/optional-sgl-kernel-npu-imports`
- **总耗时**: 46.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47295293417

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | 环境问题 | 日志片段未显示实际测试错误，仅见 artifact 上传与清理，无法定位失败点 | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547284) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802611331) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志省略了中间测试执行部分，末尾仅有 artifact 上传成功和 post job cleanup，无 Traceback/RuntimeError。退出码 5 提示 unittest errors，常见为 setUpClass 中 sglang server 启动失败（host OOM 或 SIGKILL），但需查看被省略的测试日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547284


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801299164) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801300665) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547146) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547166) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547174) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547206) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547214) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547276) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145801547279) |
| multimodal-gen-test-4-npu-a3 (1) | 32.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802610765) |
| multimodal-gen-test-1-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802610789) |
| multimodal-gen-test-1-npu-a3 (1) | 27.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802610803) |
| multimodal-gen-test-4-npu-a3 (0) | 37.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802610856) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802611326) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802611350) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802611367) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47295293417/job/145802611391) |


## [Run #47244802124](https://github.com/sgl-project/sglang/actions/runs/47244802124)
- **分支**: `exp/npu-dsa-token-dcp-pd`
- **总耗时**: 29.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47244802124

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 4.9min | 环境问题 | 测试脚本退出码5，unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599428) |

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中未见具体 Traceback，但退出码5表示 unittest errors，常见于 setUpClass 时 server 启动失败（如 host OOM、进程被 SIGKILL）。同时 diffusion-failures/ 目录无文件，artifact 上传为空，需查看被省略的中间日志确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599428

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930121180) |
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930121223) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336349) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336362) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336370) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336409) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336415) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336418) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336422) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145930336435) |
| multimodal-gen-test-4-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599482) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599773) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599776) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599798) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599885) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47244802124/job/145931599912) |


---
*Auto-generated by ci_monitor.py*