# NPU CI 执行监控（2026-12-26）
**生成时间**: 2026-12-27 07:15
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-26 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 159

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 826 个 | 失败 45 个 | 成功 Job 平均耗时 9.2min
- **Run 执行情况**: 成功 147 个 | 失败 12 个 | 成功 Run 平均耗时 12.9min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 43.1min | #51883106252 | [job link](https://github.com/sgl-project/sglang/actions/runs/51883106252/job/160564206712) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.1min | #51907412065 | [job link](https://github.com/sgl-project/sglang/actions/runs/51907412065/job/160488562983) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.2min | #51923206747 | [job link](https://github.com/sgl-project/sglang/actions/runs/51923206747/job/160535983742) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 34.1min | #51874877826 | [job link](https://github.com/sgl-project/sglang/actions/runs/51874877826/job/160438235593) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 33.9min | #51923206747 | [job link](https://github.com/sgl-project/sglang/actions/runs/51923206747/job/160537622100) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.6min | #51786658036 | [job link](https://github.com/sgl-project/sglang/actions/runs/51786658036/job/160560213306) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.1min | #51883106252 | [job link](https://github.com/sgl-project/sglang/actions/runs/51883106252/job/160562703050) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.8min | #51901148752 | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269821) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 31.1min | #51883106252 | [job link](https://github.com/sgl-project/sglang/actions/runs/51883106252/job/160562703017) |
| multimodal-gen-test-4-npu-a3 (0) | 29.5min | #51773677499 | [job link](https://github.com/sgl-project/sglang/actions/runs/51773677499/job/160438727804) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 33.5min | #51486607565 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316530) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.1min | #51927809980 | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878793) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.6min | #51966173993 | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909628) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.6min | #51889722650 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489233) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.6min | #51889722650 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489235) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.6min | #51889722650 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489243) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.6min | #51889722650 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489293) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.5min | #51889722650 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489273) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | #51896746049 | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144548) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.2min | #51896746049 | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144529) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-a-test-npu | 158 | 155 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396055373)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344382085)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160290809937) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 8 | 5 | 1 | 2 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669712) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 77 | 71 | 1 | 1 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909628) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 77 | 71 | 1 | 1 | 4 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316530) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 79 | 74 | 1 | 1 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878793) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 8 | 6 | 0 | 2 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 8 | 6 | 0 | 2 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 9 | 7 | 0 | 2 | 0 | - |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 8 | 6 | 0 | 2 | 0 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 76 | 71 | 0 | 1 | 4 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 76 | 72 | 0 | 1 | 3 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 8 | 7 | 0 | 1 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9 | 8 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `npu_decode_resident_admission.py` | 12 | 9 | 3 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396055373)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344382085)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160290809937) |
| `npu_dp_attention.py` | 7 | 6 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909628) |
| `npu_dcp_pack.py` | 5 | 4 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878793) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #51486607565<br>[#55256 [Fix] [NPU] mem_cache: Honor indexer quantization in hybrid DSA pools](https://github.com/sgl-project/sglang/pull/55256) | `npu-a5-mxfp4-indexer` | 36.9min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51486607565) |
| #51901148752<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 35.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51901148752) |
| #51930064316<br>[#54061 [Feat] [NPU] gigachat35: Enable the unfused Ascend gated-norm attention path](https://github.com/sgl-project/sglang/pull/54061) | `npu-gigachat35-gated-norm` | 25.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51930064316) |
| #51879670305<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 20.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51879670305) |
| #51927809980<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 19.5min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51927809980) |
| #51863641596<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 17.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51863641596) |
| #51846953213<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 17.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51846953213) |
| #51966173993<br>[#61073 [Perf] multimodal/cache: Generalize image preprocess caching across VLM processors](https://github.com/sgl-project/sglang/pull/61073) | `mick/mm-preprocess-cache-generic` | 15.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51966173993) |
| #51889722650<br>[#61552 [Feat] [MLU] moe: Add runner and all-to-all backends](https://github.com/sgl-project/sglang/pull/61552) | `feat/mlu-moe-runner-a2a` | 11.9min | 5 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51889722650) |
| #51896746049 | `xpu/weekly-simple-model-enablement-2026-12-21` | 11.7min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51896746049) |
| #51885107549<br>[#61552 [Feat] [MLU] moe: Add runner and all-to-all backends](https://github.com/sgl-project/sglang/pull/61552) | `feat/mlu-moe-runner-a2a` | 11.5min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51885107549) |
| #51926812706<br>[#57953 [Perf] [AMD] dsa: Fuse the MLA KV store into the gfx950 FP4 indexer front](https://github.com/sgl-project/sglang/pull/57953) | `rocm/k31-dsa-fp4-front-kv` | 7.3min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51926812706) |

---


## [Run #51966173993](https://github.com/sgl-project/sglang/actions/runs/51966173993)
- **分支**: `mick/mm-preprocess-cache-generic`
- **总耗时**: 15.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51966173993

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.6min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909628) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_dp_attention.py, npu_dp_attention.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909628

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670525158) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670545551) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909673) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909675) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909754) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909755) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51966173993/job/160670909759) |


## [Run #51930064316](https://github.com/sgl-project/sglang/actions/runs/51930064316)
- **分支**: `npu-gigachat35-gated-norm`
- **总耗时**: 25.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51930064316

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376354) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376374) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376395) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376410) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376438) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376449) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376452) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160558387406) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160558387419) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160558387420) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160558387508) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160558387542) |













### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557058457) |
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557058474) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51930064316/job/160557376408) |


## [Run #51927809980](https://github.com/sgl-project/sglang/actions/runs/51927809980)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 19.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51927809980

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.1min | 其他 | 日志片段未包含实际失败错误，仅显示产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878793) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post job 清理，未见 Traceback/RuntimeError 或退出码 5 的用例错误，需查看被省略的测试执行段。
  - 失败用例: npu_dcp_pack.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878793

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584503772) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584503775) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878618) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878643) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878669) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51927809980/job/160584878670) |


## [Run #51926812706](https://github.com/sgl-project/sglang/actions/runs/51926812706)
- **分支**: `rocm/k31-dsa-fp4-front-kv`
- **总耗时**: 7.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51926812706

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.0min | 其他 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621066) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621112) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621128) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.0min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段正常结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621147) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.0min | 环境问题 | 日志被截断，仅见 artifact 上传与清理，未见实际测试失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621187) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.8min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621531) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传（8118 字节）及 post job 清理，无 Traceback/RuntimeError/退出码 5 等错误；需查看被省略的中间测试日志或 selected-test-logs artifact 才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621066

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段应含实际失败原因（如退出码 5 的 unittest errors），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621112

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志或 selected-test-logs artifact。
  链接: https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621128

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传（178 字节）和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621147

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；测试执行段被省略，无法定位 Traceback/RuntimeError，需查看完整日志确认是否 setUpClass 启动 server 失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621187

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段应含实际失败原因（如退出码5/setUpClass server启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547621531

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547263615) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51926812706/job/160547263620) |


## [Run #51901148752](https://github.com/sgl-project/sglang/actions/runs/51901148752)
- **分支**: `UnlimitedOCR`
- **总耗时**: 35.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51901148752

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896252) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896258) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896286) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896292) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896426) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160464917743) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160464917789) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269762) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269815) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 32.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269821) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269832) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269835) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269844) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269849) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160465269870) |
| multimodal-gen-test-1-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466895998) |
| multimodal-gen-test-4-npu-a3 (1) | 24.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896000) |
| multimodal-gen-test-1-npu-a3 (1) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896002) |
| multimodal-gen-test-4-npu-a3 (0) | 27.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51901148752/job/160466896022) |


## [Run #51896746049](https://github.com/sgl-project/sglang/actions/runs/51896746049)
- **分支**: `xpu/weekly-simple-model-enablement-2026-12-21`
- **总耗时**: 11.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51896746049

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144494) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.2min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144529) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.0min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144538) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144548) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144494

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段应含真实失败原因（如退出码 5 对应的 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144529

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；缺少实际测试执行与报错段落，无法定位失败原因，需查看完整日志中退出码 5 对应的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144538

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的真实报错，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144548

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160450776381) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160450776399) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144530) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51896746049/job/160451144531) |


## [Run #51889722650](https://github.com/sgl-project/sglang/actions/runs/51889722650)
- **分支**: `feat/mlu-moe-runner-a2a`
- **总耗时**: 11.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51889722650

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.6min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489233) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.6min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489235) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489243) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.5min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489273) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.6min | 其他 | 日志被截断，未见真实错误，仅见 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489293) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；缺少实际测试执行与报错段落，无法定位失败原因，需查看完整日志或退出码 5 对应的 unittest errors 详情。
  链接: https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489233

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码信息，需查看完整日志（尤其 setUpClass 与 server 启动段）确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489235

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码 5 的 unittest errors），需提供完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489243

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均正常；中间省略段应含实际失败信息（如退出码5对应的 unittest errors / server 启动失败），需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489273

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略部分才含失败信息，需查看完整日志或 selected-test-logs 产物确认退出码 5 的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489293

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438127430) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438127535) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51889722650/job/160438489254) |


## [Run #51885107549](https://github.com/sgl-project/sglang/actions/runs/51885107549)
- **分支**: `feat/mlu-moe-runner-a2a`
- **总耗时**: 11.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51885107549

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956539) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.1min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956572) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.1min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956575) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.0min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956583) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.0min | 环境问题 | 日志被截断，未见具体错误，仅显示测试日志产物上传成功，无法定位失败根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956610) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 9.0min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956623) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956539

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956572

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956575

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码等失败证据，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956583

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段应含真实报错（如 setUpClass 启动 server 失败或退出码 5），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956610

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志仅显示 runner 初始化、action 下载、artifact 上传与清理等正常步骤，中间关键测试输出被省略，未出现 Traceback/RuntimeError/退出码 5 等失败证据，需查看完整日志或测试日志 artifact 才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413956623

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413558494) |
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51885107549/job/160413558518) |


## [Run #51879670305](https://github.com/sgl-project/sglang/actions/runs/51879670305)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 20.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51879670305

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396055373) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_decode_resident_admission.py 的 passed 为 false（耗时 4s），其余用例均通过，随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该测试的失败断言或异常信息。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396055373

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396055283) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396459309) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 12.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396459317) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396459346) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396459356) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396459366) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51879670305/job/160396459403) |


## [Run #51863641596](https://github.com/sgl-project/sglang/actions/runs/51863641596)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51863641596

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.3min | 代码错误 | NPU 稀疏 KV offload 单元测试 test_npu_decode_resident_admission.py 执行失败，作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344382085) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test_npu_decode_resident_admission.py passed=false（耗时 4s），其余 NPU 用例均通过，随后进程以 exit code 255 退出；日志未给出具体 Traceback，需查看该用例详细输出定位断言或异常。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344382085

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344382156) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344767425) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344767426) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344767449) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344767460) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344767477) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51863641596/job/160344767487) |


## [Run #51846953213](https://github.com/sgl-project/sglang/actions/runs/51846953213)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 17.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51846953213

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | NPU 单元测试 test_npu_decode_resident_admission.py 失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160290809937) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/sparsity_driven_kv_offload/test_npu_decode_resident_admission.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位断言或异常。
  - 失败用例: npu_decode_resident_admission.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160290809937

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160290816273) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160291165935) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160291165977) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160291165983) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160291165997) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160291166009) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51846953213/job/160291166031) |


## [Run #51486607565](https://github.com/sgl-project/sglang/actions/runs/51486607565)
- **分支**: `npu-a5-mxfp4-indexer`
- **总耗时**: 36.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51486607565

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 33.5min | 环境问题 | 上传 artifact 时进度停滞，导致作业失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316530) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 6.9min | 环境问题 | 作业 Pod 因 NPU 设备不足被调度拒绝，未能启动。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669712) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 'Upload progress stalled'，仅上传 59296 字节后卡住，最终 exit code 1，属 runner/网络环境问题，非用例代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316530

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: Pod 状态 Failed(UnexpectedAdmissionError)：请求 16 个 huawei.com/ascend-1980 设备，可用为 0，导致容器未上线、后续步骤全部失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669712

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160497976992) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498000626) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316409) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316428) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 27.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316479) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 27.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316495) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 26.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316501) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316518) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160498316528) |
| multimodal-gen-test-4-npu-a3 (0) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669424) |
| multimodal-gen-test-4-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669454) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669686) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669702) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669725) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51486607565/job/160499669728) |


---
*Auto-generated by ci_monitor.py*