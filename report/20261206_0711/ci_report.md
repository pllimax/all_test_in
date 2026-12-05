# NPU CI 执行监控（2026-12-05）
**生成时间**: 2026-12-06 07:11
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-05 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 113

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 699 个 | 失败 36 个 | 成功 Job 平均耗时 8.1min
- **Run 执行情况**: 成功 103 个 | 失败 10 个 | 成功 Run 平均耗时 14.1min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 35.5min | #47459606498 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703479) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 31.6min | #47462530284 | [job link](https://github.com/sgl-project/sglang/actions/runs/47462530284/job/145494424982) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 30.9min | #47459606498 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703921) |
| multimodal-gen-test-4-npu-a3 (0) | 30.2min | #47386252361 | [job link](https://github.com/sgl-project/sglang/actions/runs/47386252361/job/145231494451) |
| multimodal-gen-test-1-npu-a3 (1) | 27.1min | #47459606498 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703461) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 26.5min | #47459606498 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.9min | #47386252361 | [job link](https://github.com/sgl-project/sglang/actions/runs/47386252361/job/145228348945) |
| multimodal-gen-test-1-npu-a3 (0) | 24.4min | #47459606498 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703395) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.6min | #47459606498 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160719) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 23.2min | #47386252361 | [job link](https://github.com/sgl-project/sglang/actions/runs/47386252361/job/145231495286) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (1) | 32.2min | #47459606498 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703493) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.1min | #47489577803 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316979) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.0min | #47440273528 | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515474) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | #47440273528 | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515550) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.0min | #47439088217 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412419743) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | #47439088217 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412420100) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.4min | #47489577803 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316992) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | #47489577803 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316939) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.3min | #47466755091 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721330) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | #47466755091 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721335) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 81 | 74 | 2 | 1 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710822)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316979) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 81 | 73 | 1 | 1 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316994) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 78 | 74 | 1 | 0 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316967) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 74 | 67 | 1 | 0 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316992) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 74 | 69 | 1 | 0 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316939) |
| multimodal-gen-test-4-npu-a3 (1) | 3 | 2 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703493) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_pd_disaggregation.py` | 5 | 3 | 2 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710822)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316979) |
| `npu_dp_attention.py` | 3 | 2 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316994) |
| `npu_moe_runner_backend.py` | 6 | 5 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316939) |
| `npu_update_weights_from_tensor.py` | 4 | 3 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316992) |
| `npu_hicache_mha.py` | 7 | 6 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316967) |
| `minimax_h3_t2va_2npu` | 1 | 0 | 1 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703493) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #47459606498<br>[#50330 [CI] [NPU] diffusion: Install MindIE-SD and switch the MiniMax-H3 T2VA test to RainFusion](https://github.com/sgl-project/sglang/pull/50330) | `feat/mindiesd-ci-integration` | 41.9min | 1 | multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47459606498) |
| #47536936265 | `feat/amazon-ergo-wave1-core` | 19.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47536936265) |
| #47489577803 | `oss-sync-38c7a62d69` | 17.2min | 5 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47489577803) |
| #47440711111 | `oss-sync-5f7cf01691` | 15.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47440711111) |
| #47440273528 | `oss-sync-d76c943808` | 12.9min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47440273528) |
| #47439088217<br>[#51350 [Perf] gc: Run full collections together across attention-DP ranks](https://github.com/sgl-project/sglang/pull/51350) | `dp-attn-gc-lockstep` | 12.9min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47439088217) |
| #47466755091<br>[#53916 [Perf] paged-experts: read the input embedding from pinned host memory](https://github.com/sgl-project/sglang/pull/53916) | `feature/paged-experts-host-embedding` | 10.1min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47466755091) |
| #47437949049<br>[#51942 [Fix] disaggregation: Clamp routed_experts_start_len to prompt length on PD decode](https://github.com/sgl-project/sglang/pull/51942) | `fix/pd-decode-routed-experts-start-len` | 9.6min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47437949049) |
| #47439386715 | `oss-sync-5f7cf01691` | 9.4min | 5 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47439386715) |
| #47413217325<br>[#54956 [Feat] [AMD] weight-cache: Add HIP VMM support to vmm_fd](https://github.com/sgl-project/sglang/pull/54956) | `rocm-weight-cache-upstream/04-hip-vmm` | 5.8min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47413217325) |

---


## [Run #47536936265](https://github.com/sgl-project/sglang/actions/runs/47536936265)
- **分支**: `feat/amazon-ergo-wave1-core`
- **总耗时**: 19.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47536936265

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.2min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710822) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志被省略，仅见artifact上传和清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710822

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726476560) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726480192) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710728) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710742) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710751) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710775) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47536936265/job/145726710793) |


## [Run #47489577803](https://github.com/sgl-project/sglang/actions/runs/47489577803)
- **分支**: `oss-sync-38c7a62d69`
- **总耗时**: 17.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47489577803

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316939) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316967) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.1min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316979) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.4min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316992) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.9min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316994) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_moe_runner_backend.py, npu_moe_runner_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316939

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_hicache_mha.py, npu_hicache_mha.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316967

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316979

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_update_weights_from_tensor.py, npu_update_weights_from_tensor.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316992

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316994

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579144529) |
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579144603) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47489577803/job/145579316971) |


## [Run #47466755091](https://github.com/sgl-project/sglang/actions/runs/47466755091)
- **分支**: `feature/paged-experts-host-embedding`
- **总耗时**: 10.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47466755091

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.3min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721330) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721335) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.3min | 环境问题 | NPU 测试作业失败，日志中段被省略，无法看到真实错误 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721357) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.3min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721374) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.3min | 环境问题 | 日志中段被省略，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，最常见为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721394) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.3min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721420) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志被截断，仅显示artifact上传和清理成功，无Traceback。退出码5表示unittest有errors，常见于setUpClass中server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721330

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志省略了中间部分，仅显示artifact上传和清理成功，未包含真实Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721335

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志仅显示 artifact 上传成功和清理阶段，中间省略了测试执行部分，未见 Traceback/RuntimeError。若退出码为 5，通常为 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721357

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中间省略，仅见artifact上传和清理，无Traceback。按背景知识退出码5多为setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），属环境问题，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721374

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志仅显示artifact上传和清理成功，缺少测试执行段落的Traceback。退出码5表示unittest有errors，通常为setUpClass中server启动失败（如host OOM或进程被SIGKILL），需查看省略部分确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721394

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505721420

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505506165) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47466755091/job/145505506297) |


## [Run #47459606498](https://github.com/sgl-project/sglang/actions/runs/47459606498)
- **分支**: `feat/mindiesd-ci-integration`
- **总耗时**: 41.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47459606498

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 32.2min | 环境问题 | 多模态生成测试用例执行失败，退出码5表示unittest存在errors，疑似setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703493) |

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中段被省略，仅见失败产物diffusion-failures-npu-2-part1-2.zip上传成功。退出码5对应unittest errors，最常见为setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看省略段Traceback确认。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703493

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145481922427) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145481922507) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 19.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160652) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160671) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160683) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160696) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160702) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160719) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160726) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 26.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145482160762) |
| multimodal-gen-test-1-npu-a3 (0) | 24.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703395) |
| multimodal-gen-test-1-npu-a3 (1) | 27.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703461) |
| multimodal-gen-test-4-npu-a3 (0) | 35.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703479) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703891) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703898) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 21.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703916) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 30.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703921) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47459606498/job/145483703967) |


## [Run #47440711111](https://github.com/sgl-project/sglang/actions/runs/47440711111)
- **分支**: `oss-sync-5f7cf01691`
- **总耗时**: 15.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47440711111

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145420404967) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145420405019) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145417853138) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145417853175) |
| sgl-router-build-aarch64 / Build sgl-router | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145417946181) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145418272533) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145418272563) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145418272597) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440711111/job/145418272603) |


## [Run #47440273528](https://github.com/sgl-project/sglang/actions/runs/47440273528)
- **分支**: `oss-sync-d76c943808`
- **总耗时**: 12.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47440273528

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.0min | 环境问题 | 日志中段被省略，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515474) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | 环境问题 | 日志中未见测试执行失败信息，作业实际完成了产物上传与清理，失败原因需查看被省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515550) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志省略了关键错误段，仅见artifact上传与清理正常。退出码5表示unittest有errors，多为setUpClass时server启动失败（如OOM/SIGKILL），需查看完整日志确认Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515474

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分显示 artifact 上传成功、post job cleanup 正常，无 Traceback/RuntimeError。退出码 5 对应的 unittest errors 应出现在省略的中间段，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515550

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416115969) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416118529) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515502) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515587) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515620) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47440273528/job/145416515654) |


## [Run #47439386715](https://github.com/sgl-project/sglang/actions/runs/47439386715)
- **分支**: `oss-sync-5f7cf01691`
- **总耗时**: 9.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47439386715

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.5min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398489) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398498) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.6min | 环境问题 | 日志被截断，未显示真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398501) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398635) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.5min | 环境问题 | 日志中未见明确失败原因，作业在 artifact 上传后正常清理，失败信息被省略 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398676) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398489

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398498

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398501

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，未见Traceback。按背景知识，退出码5多为unittest errors，常见于setUpClass时server启动失败（host OOM或SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398635

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中间部分被省略，仅显示 artifact 上传成功和 post job cleanup，未包含实际测试错误或 Traceback。退出码 5 提示 unittest 存在 errors，可能为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL），但需查看省略的日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398676

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413011353) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413011421) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439386715/job/145413398588) |


## [Run #47439088217](https://github.com/sgl-project/sglang/actions/runs/47439088217)
- **分支**: `dp-attn-gc-lockstep`
- **总耗时**: 12.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47439088217

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.0min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412419743) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412420100) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412419743

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，常见于setUpClass阶段sglang server启动失败（如host OOM、进程被SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412420100

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412028229) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412028245) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412419721) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412419761) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412419867) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47439088217/job/145412419955) |


## [Run #47437949049](https://github.com/sgl-project/sglang/actions/runs/47437949049)
- **分支**: `fix/pd-decode-routed-experts-start-len`
- **总耗时**: 9.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47437949049

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.6min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025168) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025189) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025279) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.7min | 其他 | 日志被截断，未见真实错误，仅显示测试日志已上传且作业清理完成 | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025412) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.6min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025474) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.7min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025759) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅为 runner 初始化、下载 action、上传 artifact 和清理阶段，中间省略部分未包含 Traceback/RuntimeError 等真实错误；退出码 5 提示 unittest 存在 errors，可能为 setUpClass 中 server 启动失败，但需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025168

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM/被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025189

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025279

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 artifact 和 post job cleanup，没有 Traceback/RuntimeError 或退出码信息，无法定位失败原因，需查看省略的中间日志与测试日志 artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025412

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志仅显示artifact上传和清理阶段，缺少测试执行与Traceback部分。退出码5表示unittest有errors，常见于setUpClass中server启动失败（OOM/SIGKILL），需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025474

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中间省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），属环境问题，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145409025759

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145408664269) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47437949049/job/145408664395) |


## [Run #47413217325](https://github.com/sgl-project/sglang/actions/runs/47413217325)
- **分支**: `rocm-weight-cache-upstream/04-hip-vmm`
- **总耗时**: 5.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47413217325

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.1min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796371) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.1min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796374) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.1min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796405) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.1min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796417) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.0min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796422) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.1min | 环境问题 | 测试日志未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796453) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明用例脚本在 setUpClass 启动 sglang server 时即失败（可能 host OOM 或进程被 SIGKILL），退出码 5 对应 unittest errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796371

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传，说明测试脚本未正常产出日志；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM 或进程被 SIGKILL），但日志中未捕获具体 Traceback，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796374

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码5，最可能是 setUpClass 时 server 启动失败（如 host OOM 或进程被 SIGKILL），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796405

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明用例在 setUpClass 启动 sglang server 阶段即失败（可能 host OOM 或进程被 SIGKILL），退出码 5 对应 unittest errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796417

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，通常为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796422

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489796453

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489558528) |
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47413217325/job/145489558531) |


---
*Auto-generated by ci_monitor.py*