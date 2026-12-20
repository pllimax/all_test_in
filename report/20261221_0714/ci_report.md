# NPU CI 执行监控（2026-12-20）
**生成时间**: 2026-12-21 07:12
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-20 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 103

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 695 个 | 失败 46 个 | 成功 Job 平均耗时 9.4min
- **Run 执行情况**: 成功 79 个 | 失败 24 个 | 成功 Run 平均耗时 16.2min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 42.1min | #50534042566 | [job link](https://github.com/sgl-project/sglang/actions/runs/50534042566/job/156206396955) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.6min | #50600607895 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144987) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.1min | #50504637714 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504637714/job/155836223272) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.9min | #50504694724 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504694724/job/155836692752) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.2min | #50504694724 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504694724/job/155836007135) |
| multimodal-gen-test-4-npu-a3 (0) | 29.4min | #50504694724 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504694724/job/155836692195) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.2min | #50630790899 | [job link](https://github.com/sgl-project/sglang/actions/runs/50630790899/job/156235452650) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 27.4min | #50504694724 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504694724/job/155836007151) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 26.5min | #50504694724 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504694724/job/155836692583) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 26.4min | #50504637714 | [job link](https://github.com/sgl-project/sglang/actions/runs/50504637714/job/155836954512) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 26.2min | #50600607895 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181979) |
| multimodal-gen-test-4-npu-a3 (1) | 25.1min | #50600607895 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181894) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.8min | #50642174465 | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137689) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.1min | #50595662355 | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438106) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.0min | #50626337138 | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504603) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.0min | #50624539792 | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870596) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | #50598906646 | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274845) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | #50622149922 | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202430983) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.2min | #50566873429 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242930) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.2min | #50566873429 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242942) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 83 | 61 | 16 | 0 | 6 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101532)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137689)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075747)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817061)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504603) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 78 | 71 | 2 | 0 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50576823297/job/156061341398)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859276028) |
| multimodal-gen-test-4-npu-a3 (0) | 5 | 4 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181979) |
| multimodal-gen-test-4-npu-a3 (1) | 5 | 4 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181894) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `dspark_npu_dispatch.py` | 16 | 0 | 16 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101532)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137689)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075747) |
| `npu_pd_disaggregation.py` | 19 | 17 | 2 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50576823297/job/156061341398)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859276028) |
| `minimax_h3_t2va_2npu` | 1 | 0 | 1 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181894) |
| `wan2_2_t2v_14b_w8a8_2npu` | 1 | 0 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181979) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #50600607895<br>[#55353 [Feat] diffusion: Dynamic cache parameters: add opt-in Adaptive RDT](https://github.com/sgl-project/sglang/pull/55353) | `investigate_cache` | 38.1min | 3 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50600607895) |
| #50602038389<br>[#57435 [Perf] moe: Reserve SMs in Blackwell MegaMoE for concurrent HiCache/HiSparse kernel IO](https://github.com/sgl-project/sglang/pull/57435) | `feat/megamoe-reserve-sms-for-io` | 26.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50602038389) |
| #50642181182<br>[#58572 [Feat] mm: Bound the /dev/shm bytes in-flight multimodal features hold](https://github.com/sgl-project/sglang/pull/58572) | `mick/mm-shm-budget-offloop` | 19.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50642181182) |
| #50632493900<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 19.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50632493900) |
| #50595662355<br>[#50720 [Feat] HiCache: Support page_unified for hybrid full attention and GDN/KDA state](https://github.com/sgl-project/sglang/pull/50720) | `page-unified-mamba` | 19.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50595662355) |
| #50622149922<br>[#57984 [Feat] [MLU] sampling: Support native sampling and speculative verification](https://github.com/sgl-project/sglang/pull/57984) | `mlu-sampling` | 19.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50622149922) |
| #50624532638<br>[#57155 [Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | `opt/mxfp4_w4a8` | 19.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50624532638) |
| #50642174465<br>[#58559 [Perf] multimodal/cache: Serve resent DeepSeek-V4.1 screenshots from the preprocess cache](https://github.com/sgl-project/sglang/pull/58559) | `mick/mm-preprocess-cache-cua` | 18.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50642174465) |
| #50626337138<br>[#57984 [Feat] [MLU] sampling: Support native sampling and speculative verification](https://github.com/sgl-project/sglang/pull/57984) | `mlu-sampling` | 18.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50626337138) |
| #50596383155<br>[#57155 [Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | `opt/mxfp4_w4a8` | 18.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50596383155) |
| #50624539792<br>[#54950 [Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950) | `opt/glm5.3/silu_and_mul_clamp_cpu` | 18.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50624539792) |
| #50596693354<br>[#58663 [Feat] qwen4: Support Cloudflare Clef-2 decision model and cookbook](https://github.com/sgl-project/sglang/pull/58663) | `feat/clef2-decision-support` | 18.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50596693354) |
| #50642167235<br>[#57319 [Perf] multimodal: Split a deferred long Qwen3-VL video on a single GPU](https://github.com/sgl-project/sglang/pull/57319) | `qwen3-vl-video-split-deferred-tp1` | 18.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50642167235) |
| #50598906646<br>[#50829 [Feat] [Intel] disaggregation: Support PD incremental KV transfer on XPU](https://github.com/sgl-project/sglang/pull/50829) | `jeeja/xpu-pd-incremental-kv-transfer` | 17.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50598906646) |
| #50608831409<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 17.5min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50608831409) |
| #50596428378<br>[#54950 [Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950) | `opt/glm5.3/silu_and_mul_clamp_cpu` | 17.5min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50596428378) |
| #50566873429<br>[#59791 [Fix] disaggregation: Validate encoder results against a shared MessagePack schema](https://github.com/sgl-project/sglang/pull/59791) | `codex/epd-embedding-schema` | 13.0min | 3 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50566873429) |
| #50458601549<br>[#50078 [Feat] [AMD] deterministic: Allow the dsa attention backend for GLM-5.3-Flash on gfx950](https://github.com/sgl-project/sglang/pull/50078) | `rocm-deterministic-allow-dsa` | 12.0min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50458601549) |
| #50576823297<br>[#51530 [Feat] HiCache: Support packing component pools into a single Mooncake key per page](https://github.com/sgl-project/sglang/pull/51530) | `packing_component_pools_l3` | 11.3min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50576823297) |
| #50543276510<br>[#59756 [Perf] cuda_graph: Replay the full prefill graph for reads at selected prompt positions](https://github.com/sgl-project/sglang/pull/59756) | `oss-sync-014f111962` | 9.9min | 5 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50543276510) |
| #50566074682<br>[#59791 [Fix] disaggregation: Validate encoder results against a shared MessagePack schema](https://github.com/sgl-project/sglang/pull/59791) | `codex/epd-embedding-schema` | 9.7min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50566074682) |
| #50543340566<br>[#59757 [Fix] logprob: Reject booleans in token_ids_logprob](https://github.com/sgl-project/sglang/pull/59757) | `oss-sync-5ac973dc20` | 9.4min | 5 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50543340566) |
| #50600683686<br>[#59812 [Fix] kimi-k3: Use shared vision attention backend selection and auto support](https://github.com/sgl-project/sglang/pull/59812) | `mick/kimi-k3-vision-auto-attn` | 7.7min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50600683686) |
| #50601874934<br>[#57435 [Perf] moe: Reserve SMs in Blackwell MegaMoE for concurrent HiCache/HiSparse kernel IO](https://github.com/sgl-project/sglang/pull/57435) | `feat/megamoe-reserve-sms-for-io` | 7.0min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50601874934) |

---


## [Run #50642181182](https://github.com/sgl-project/sglang/actions/runs/50642181182)
- **分支**: `mick/mm-shm-budget-offloop`
- **总耗时**: 19.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50642181182

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101532) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError；失败原因需查看被省略的测试阶段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101532

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156264819877) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156264834139) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101395) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101491) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101550) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101560) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642181182/job/156265101575) |


## [Run #50642174465](https://github.com/sgl-project/sglang/actions/runs/50642174465)
- **分支**: `mick/mm-preprocess-cache-cua`
- **总耗时**: 18.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50642174465

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137689) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137689

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156264816148) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156264816169) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137663) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137669) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137691) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265137712) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642174465/job/156265138503) |


## [Run #50642167235](https://github.com/sgl-project/sglang/actions/runs/50642167235)
- **分支**: `qwen3-vl-video-split-deferred-tp1`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50642167235

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | 其他 | 日志被截断，未见真实错误信息，仅显示测试日志产物上传成功与作业清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075747) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，缺少 Traceback/RuntimeError 等关键错误；需查看被省略的中间日志或 selected-test-logs 产物确认退出码 5 的具体原因。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075747

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156264769840) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156264769868) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075698) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075715) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075742) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075750) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50642167235/job/156265075796) |


## [Run #50632493900](https://github.com/sgl-project/sglang/actions/runs/50632493900)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 19.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50632493900

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817061) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看中间省略的测试执行日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817061

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234447183) |
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234447217) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817049) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817073) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817075) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817130) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50632493900/job/156234817169) |


## [Run #50626337138](https://github.com/sgl-project/sglang/actions/runs/50626337138)
- **分支**: `mlu-sampling`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50626337138

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504603) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504603

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215190841) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215190882) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504582) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504587) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504596) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504658) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50626337138/job/156215504681) |


## [Run #50624539792](https://github.com/sgl-project/sglang/actions/runs/50624539792)
- **分支**: `opt/glm5.3/silu_and_mul_clamp_cpu`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50624539792

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.0min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870596) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试失败原因，无法据此判断具体错误。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870596

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209612544) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209622905) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870572) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870574) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870589) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870594) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624539792/job/156209870654) |


## [Run #50624532638](https://github.com/sgl-project/sglang/actions/runs/50624532638)
- **分支**: `opt/mxfp4_w4a8`
- **总耗时**: 19.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50624532638

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209885800) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传和 post job 清理，均成功；中间省略部分才含测试失败原因，无法据此判定具体错误。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209885800

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209594361) |
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209594369) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209885757) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209885790) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209885802) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209885803) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50624532638/job/156209885818) |


## [Run #50622149922](https://github.com/sgl-project/sglang/actions/runs/50622149922)
- **分支**: `mlu-sampling`
- **总耗时**: 19.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50622149922

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202430983) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202430983

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202173549) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202174098) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202430973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202430999) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202431051) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202431076) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50622149922/job/156202431084) |


## [Run #50608831409](https://github.com/sgl-project/sglang/actions/runs/50608831409)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 17.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50608831409

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.3min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160790085) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实错误，需查看完整日志或退出码 5 对应的 Traceback。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160790085

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160478694) |
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160478736) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160790119) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160790145) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160790147) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160790155) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50608831409/job/156160790164) |


## [Run #50602038389](https://github.com/sgl-project/sglang/actions/runs/50602038389)
- **分支**: `feat/megamoe-reserve-sms-for-io`
- **总耗时**: 26.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50602038389

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140946068) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行段与退出码，无法定位失败原因，需查看完整日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140946068

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140709170) |
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140709284) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140945970) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140946018) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140946030) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140946048) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50602038389/job/156140946099) |


## [Run #50601874934](https://github.com/sgl-project/sglang/actions/runs/50601874934)
- **分支**: `feat/megamoe-reserve-sms-for-io`
- **总耗时**: 7.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50601874934

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.4min | 环境问题 | 作业在运行第10个NPU单测时被外部取消，非用例本身失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50601874934/job/156138640042) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50601874934/job/156138891126) |

- **extra-a-test-npu**: 前9个用例均通过，test_npu_cmo.py 运行中出现 Triton 不支持回退 CPU 的警告后，日志显示 'The operation was canceled.'，随后清理进程，属作业被取消/环境中断，非代码错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/50601874934/job/156138640042


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50601874934/job/156138639937) |


## [Run #50600683686](https://github.com/sgl-project/sglang/actions/runs/50600683686)
- **分支**: `mick/kimi-k3-vision-auto-attn`
- **总耗时**: 7.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50600683686

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.7min | 环境问题 | 自托管 runner 的容器文件拷贝校验未收敛，导致作业在启动阶段失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125730) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125741) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125742) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.2min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125769) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125786) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.2min | 环境问题 | 测试日志未生成，作业在测试阶段异常退出，疑似 NPU 环境或服务启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125825) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志报错 execCpToPod: listing verification did not converge for /__w/_temp after 15 attempts，pod 侧拷贝不完整，属 runner/容器环境问题，非代码或测试用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125730

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传成功及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125741

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志产物及 post job 清理，均成功；失败点位于被省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125742

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段可能含 Traceback，需完整日志确认是否 setUpClass 启动 server 失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125769

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传成功和 post-job 清理，无 Traceback/RuntimeError；退出码 5 的用例失败细节在省略的中间段，需查看完整日志或 selected-test-logs artifact 才能定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125786

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中未见 Traceback，仅提示 /tmp/test-logs/*.log 未找到，说明测试脚本未产出日志即退出；结合退出码 5，多为 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156135125825

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156134876837) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600683686/job/156134876877) |


## [Run #50600607895](https://github.com/sgl-project/sglang/actions/runs/50600607895)
- **分支**: `investigate_cache`
- **总耗时**: 38.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50600607895

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144911) |
| multimodal-gen-test-4-npu-a3 (1) | 25.1min | 其他 | 多模态生成测试失败，失败用例产物已上传，但日志省略部分未显示具体错误 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181894) |
| multimodal-gen-test-4-npu-a3 (0) | 26.2min | 其他 | 作业失败但日志中未见具体错误，仅显示上传了 diffusion-failures 产物，疑似测试用例失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181979) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；中间省略段可能含真实失败原因（如退出码5对应的 setUpClass 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144911

- **multimodal-gen-test-4-npu-a3 (1)**: 作业上传了 diffusion-failures-npu-2-part1-2.zip（10个文件），说明测试用例失败；但日志中间被省略，未见 Traceback/RuntimeError 等真实错误，无法确定是 server 启动失败还是用例断言失败，需查看完整日志或失败产物。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181894

- **multimodal-gen-test-4-npu-a3 (0)**: 日志被截断，仅见 artifact diffusion-failures-npu-2-part0-2.zip 上传成功及清理步骤，无 Traceback/RuntimeError 等真实错误信息，无法定位具体失败原因，需查看完整日志或失败用例输出。
  - 失败用例: wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu, wan2_2_t2v_14b_w8a8_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181979

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156170860485) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156170873604) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144921) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144954) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144962) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144976) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144981) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171144987) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156171145017) |
| multimodal-gen-test-1-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181890) |
| multimodal-gen-test-1-npu-a3 (1) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172181932) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172182385) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172182453) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172182461) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172182468) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 20.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50600607895/job/156172182527) |


## [Run #50598906646](https://github.com/sgl-project/sglang/actions/runs/50598906646)
- **分支**: `jeeja/xpu-pd-incremental-kv-transfer`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50598906646

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274845) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274845

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156152967863) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156152978875) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274818) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274844) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274894) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274895) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50598906646/job/156153274944) |


## [Run #50596693354](https://github.com/sgl-project/sglang/actions/runs/50596693354)
- **分支**: `feat/clef2-decision-support`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50596693354

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.5min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122681515) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122681515

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122432124) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122432142) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122681506) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122681516) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122681518) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122681519) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596693354/job/156122681567) |


## [Run #50596428378](https://github.com/sgl-project/sglang/actions/runs/50596428378)
- **分支**: `opt/glm5.3/silu_and_mul_clamp_cpu`
- **总耗时**: 17.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50596428378

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121786411) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121786411

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121546960) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121549234) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121786352) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121786361) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121786387) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121786391) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596428378/job/156121786403) |


## [Run #50596383155](https://github.com/sgl-project/sglang/actions/runs/50596383155)
- **分支**: `opt/mxfp4_w4a8`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50596383155

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121640309) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121640309

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121412800) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121419423) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121640280) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121640287) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121640299) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121640304) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50596383155/job/156121640322) |


## [Run #50595662355](https://github.com/sgl-project/sglang/actions/runs/50595662355)
- **分支**: `page-unified-mamba`
- **总耗时**: 19.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50595662355

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438106) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行与 Traceback/退出码信息，无法定位失败原因，需查看完整日志或 selected-test-logs artifact。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438106

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119179607) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119179621) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438081) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438089) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438104) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438117) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50595662355/job/156119438128) |


## [Run #50576823297](https://github.com/sgl-project/sglang/actions/runs/50576823297)
- **分支**: `packing_component_pools_l3`
- **总耗时**: 11.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50576823297

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.9min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50576823297/job/156061341398) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志或测试日志产物确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50576823297/job/156061341398

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50576823297/job/156061127066) |
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50576823297/job/156061127068) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50576823297/job/156061341423) |


## [Run #50566873429](https://github.com/sgl-project/sglang/actions/runs/50566873429)
- **分支**: `codex/epd-embedding-schema`
- **总耗时**: 13.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50566873429

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.2min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242930) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242942) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.2min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030243013) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post job 清理，均正常；中间省略段应含真实失败原因（如退出码5对应的 setUpClass 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242930

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均正常；中间省略段含实际失败原因，需查看完整日志或该 artifact 中的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242942

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 artifact 上传成功和 post job cleanup，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030243013

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030009998) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030010436) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242968) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030242969) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50566873429/job/156030243008) |


## [Run #50566074682](https://github.com/sgl-project/sglang/actions/runs/50566074682)
- **分支**: `codex/epd-embedding-schema`
- **总耗时**: 9.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50566074682

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622113) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622116) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622124) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622162) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.6min | 其他 | 日志被截断，未见具体错误，仅显示测试日志产物上传成功并正常清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622174) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.6min | 环境问题 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622203) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622113

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常；中间省略段可能含真实错误（如退出码 5 的 setUpClass server 启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622116

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622124

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622162

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均成功；中间省略段应含真实失败信息（如退出码5/setUpClass 启动失败），需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622174

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、artifact 上传和 post job 清理，均成功；缺少测试阶段 Traceback/RuntimeError 及退出码信息，需查看被省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027622203

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027342718) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50566074682/job/156027346640) |


## [Run #50543340566](https://github.com/sgl-project/sglang/actions/runs/50543340566)
- **分支**: `oss-sync-5ac973dc20`
- **总耗时**: 9.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50543340566

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.3min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350497) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.3min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350503) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.3min | 其他 | 日志被截断，未见真实错误信息，仅显示测试日志产物上传成功与清理流程。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350517) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350579) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350619) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需完整日志确认（如退出码5对应的 setUpClass 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350497

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需完整日志确认（如退出码5对应的 setUpClass 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350503

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350517

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段可能含真实错误，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350579

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/RuntimeError 及退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350619

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956083235) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956083282) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50543340566/job/155956350564) |


## [Run #50543276510](https://github.com/sgl-project/sglang/actions/runs/50543276510)
- **分支**: `oss-sync-014f111962`
- **总耗时**: 9.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50543276510

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956127978) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.0min | 环境问题 | 日志被截断，未见具体错误，仅显示测试日志已上传、作业清理完成，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956127986) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.0min | 其他 | 日志被截断，仅见产物上传与清理，未见实际失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956127987) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956128020) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.9min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实失败错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956128045) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（尤其 Traceback/退出码 5 附近）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956127978

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅为 runner 初始化、artifact 上传与 post-job 清理，无 Traceback/RuntimeError；中间省略部分可能含退出码 5 的 setUpClass 启动失败，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956127986

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段才含测试执行与退出码 5 的真实错误，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956127987

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的真实 Traceback，需提供完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956128020

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 及 post job cleanup，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956128045

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155955882681) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155955892704) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50543276510/job/155956128055) |


## [Run #50458601549](https://github.com/sgl-project/sglang/actions/runs/50458601549)
- **分支**: `rocm-deterministic-allow-dsa`
- **总耗时**: 12.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50458601549

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.6min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859276028) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段可能含真实失败原因（如退出码 5 对应的 setUpClass server 启动失败），需查看完整日志确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859276028

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859050878) |
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859050891) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859275950) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859275952) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859275960) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859275998) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50458601549/job/155859276024) |


---
*Auto-generated by ci_monitor.py*