# NPU CI 执行监控（2026-12-04）
**生成时间**: 2026-12-05 07:22
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-04 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 255

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1440 个 | 失败 203 个 | 成功 Job 平均耗时 8.0min
- **Run 执行情况**: 成功 212 个 | 失败 43 个 | 成功 Run 平均耗时 31.2min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 42.3min | #47280788817 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280788817/job/144945368679) |
| multimodal-gen-test-4-npu-a3 (0) | 40.2min | #47351552488 | [job link](https://github.com/sgl-project/sglang/actions/runs/47351552488/job/145105920623) |
| multimodal-gen-test-4-npu-a3 (0) | 34.9min | #47295757343 | [job link](https://github.com/sgl-project/sglang/actions/runs/47295757343/job/144917318483) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.2min | #47339496893 | [job link](https://github.com/sgl-project/sglang/actions/runs/47339496893/job/145066739702) |
| multimodal-gen-test-4-npu-a3 (0) | 28.7min | #47281693692 | [job link](https://github.com/sgl-project/sglang/actions/runs/47281693692/job/144871566396) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 27.7min | #47280788817 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280788817/job/144945365392) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.3min | #47303330974 | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759722) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.2min | #47281693692 | [job link](https://github.com/sgl-project/sglang/actions/runs/47281693692/job/144869496810) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 26.8min | #47298741637 | [job link](https://github.com/sgl-project/sglang/actions/runs/47298741637/job/144966779585) |
| multimodal-gen-test-4-npu-a3 (0) | 25.9min | #47298741637 | [job link](https://github.com/sgl-project/sglang/actions/runs/47298741637/job/144969027490) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 65.5min | #47303330974 | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493543) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 14.9min | #47290844977 | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155076) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.6min | #47253408290 | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511084) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.9min | #47175544206 | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184763) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.4min | #47074430552 | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693283883) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.9min | #47259536105 | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722230) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | #47259555400 | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841456) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.6min | #47259555400 | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841614) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | #47268801794 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826525075) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.7min | #47283682112 | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127201) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 176 | 133 | 1 | 20 | 22 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446299) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 176 | 141 | 1 | 17 | 17 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362895) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 167 | 134 | 0 | 17 | 16 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 174 | 141 | 0 | 17 | 16 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 174 | 140 | 0 | 16 | 18 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 167 | 133 | 1 | 15 | 18 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446270) |
| extra-a-test-npu | 251 | 237 | 11 | 1 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038016892)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927125058)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144899751499)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898263488)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144866785463) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 28 | 23 | 0 | 5 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 11 | 7 | 1 | 3 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777843) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 8 | 5 | 0 | 3 | 0 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11 | 9 | 1 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155076) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 9 | 7 | 1 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754092) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 9 | 7 | 0 | 2 | 0 | - |
| multimodal-gen-test-4-npu-a3 (1) | 9 | 8 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904753577) |
| multimodal-gen-test-4-npu-a3 (0) | 9 | 8 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493543) |
| pr-test-npu-finish | 2 | 1 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144719420210) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `sparsity_driven_kv_offload_config.py` | 44 | 41 | 3 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927125058)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144866785463)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144717793443) |
| `npu_flash_mla.py` | 41 | 39 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779447)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |
| `npu_eplb_min_rebalancing_utilization_threshold.py` | 3 | 2 | 1 | [extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777843) |
| `npu_pd_disaggregation.py` | 14 | 13 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362895) |
| `minimax_h3_t2va_2npu` | 2 | 1 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493543) |
| `npu_qwen3_6_27b_1p_in1024x1024_30_out1024_50ms.py` | 3 | 2 | 1 | [extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754092) |
| `TestGlmImageDistributedNpu::test_external_ar_batching_multi_output_disaggregation_performance` | 1 | 0 | 1 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904753577) |
| `dspark_npu_worker_lifecycle.py` | 2 | 1 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `npu_glm52_dspark_compact.py` | 2 | 1 | 1 | [extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155076) |
| `static-False-False-False-1` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `static-False-False-False-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `static-True-False-False-1` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `static-True-False-False-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `compact-False-False-False-1` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `compact-False-False-False-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `compact-True-False-False-1` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `compact-True-False-True-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `compact-True-True-True-2` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| `5-expected0` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779447) |
| `False` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779447) |
| `True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779447) |
| `test_graph_metadata_preserves_prefix_and_stable_addresses` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779447) |
| `True-None-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |
| `True-None-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |
| `True-0-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |
| `True-0-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |
| `True-1-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |
| `True-1-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #47268801794<br>[#53143 [Feat] mem_cache: Support pipeline parallelism in linker layer-wise mode](https://github.com/sgl-project/sglang/pull/53143) | `feat/pp-linker-layer-wise` | 109.0min | 6 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47268801794) |
| #47303330974<br>[#50330 [CI] [NPU] diffusion: Install MindIE-SD and switch the MiniMax-H3 T2VA test to RainFusion](https://github.com/sgl-project/sglang/pull/50330) | `feat/mindiesd-ci-integration` | 108.8min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47303330974) |
| #47268735839<br>[#52221 [Perf] hicache: Enqueue load-back layers on demand so forwards do not wait on the transfer queue](https://github.com/sgl-project/sglang/pull/52221) | `perf/hicache-layerwise-h2d-window` | 104.2min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47268735839) |
| #47290844977<br>[#49547 [Feat] [NPU] DSpark: GLM-5.2 support DSpark compact mode](https://github.com/sgl-project/sglang/pull/49547) | `feat/glm52-dspark-compact-main` | 84.8min | 1 | extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47290844977) |
| #47283076158<br>[#53081 [Feat] WeightCache: Define the weight snapshot protocol, schema, and config](https://github.com/sgl-project/sglang/pull/53081) | `weight-snapshot/protocol-schema-config` | 82.7min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47283076158) |
| #47283744264<br>[#47500 [Feat] nemotron_parse: Support Nemotron 3.5 Parse](https://github.com/sgl-project/sglang/pull/47500) | `feat/nemotron35-parse` | 81.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47283744264) |
| #47283682112<br>[#47340 [Feat] mistral3: Support Nemotron 3.5 Rerank multimodal reranking](https://github.com/sgl-project/sglang/pull/47340) | `feat/nemotron35-rerank` | 72.8min | 3 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47283682112) |
| #47291932854<br>[#47383 [Feat] [NPU] attention: Add native LIM and CopySFA KV offload](https://github.com/sgl-project/sglang/pull/47383) | `feat/hisparse-lim-copysfa-opt-217-mtp` | 65.0min | 3 | extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47291932854) |
| #47317339901<br>[#55191 [Perf] [AMD] hyperconnection: Qwen4 Day0-2 Fuse the HC combine with the next per-branch norm, and a BLAS prefill mix, on HIP](https://github.com/sgl-project/sglang/pull/55191) | `perf/qwen4-hc` | 57.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47317339901) |
| #47290617942<br>[#54517 [Perf] [AMD] dspark: Run sliding-window GQA draft attention on a FlyDSL kernel on gfx950 (Hyperloom)](https://github.com/sgl-project/sglang/pull/54517) | `perf/dspark-rocm-flydsl-draft-attention` | 49.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47290617942) |
| #47155146291<br>[#52504 [Feat] [AMD] speculative: Add per-request sliding-window draft KV ring for GQA DSpark on ROCm](https://github.com/sgl-project/sglang/pull/52504) | `k31/rocm-dspark-draft-kv-ring` | 45.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47155146291) |
| #47260650098<br>[#49547 [Feat] [NPU] DSpark: GLM-5.2 support DSpark compact mode](https://github.com/sgl-project/sglang/pull/49547) | `feat/glm52-dspark-compact-main` | 42.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47260650098) |
| #47299392110 | `fix-pd-decode-mamba-budget-upstream` | 34.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47299392110) |
| #47281084921<br>[#52921 [Refactor] runtime: Enable general optimizations by default](https://github.com/sgl-project/sglang/pull/52921) | `dsv41-cleanup/pr4-sim-draw-ahead` | 30.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47281084921) |
| #47255847859<br>[#52991 [Fix] [NPU] kvcache: Match DeepSeek V4 pool budget to physical allocations](https://github.com/sgl-project/sglang/pull/52991) | `fix/npu-dsv4-pool-budget` | 28.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47255847859) |
| #47263518800<br>[#49547 [Feat] [NPU] DSpark: GLM-5.2 support DSpark compact mode](https://github.com/sgl-project/sglang/pull/49547) | `feat/glm52-dspark-compact-main` | 27.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47263518800) |
| #47236675448<br>[#42163 [Perf] disaggregation: Shard Mooncake transfers by bootstrap room](https://github.com/sgl-project/sglang/pull/42163) | `pp-fix/mooncake-transfer-room-parallel` | 27.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47236675448) |
| #47235181334<br>[#42103 [Feat] weights: Add native ModelExpress weight transfer backend support](https://github.com/sgl-project/sglang/pull/42103) | `hwoo/delta-recipes-sglang` | 20.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47235181334) |
| #47332025355<br>[#45751 [Feat] moe: Integrate EvenMoE and retire native Waterfill/LPLB](https://github.com/sgl-project/sglang/pull/45751) | `feat/evenmoe-integration` | 19.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47332025355) |
| #47239103224<br>[#51051 [Perf] spec: sample the EAGLE verify tree over multiple CTAs](https://github.com/sgl-project/sglang/pull/51051) | `split50156/multi-cta-verify-sampling` | 18.3min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47239103224) |
| #47252711045<br>[#51502 [Perf] scheduler: Look up the external store once per request when ranking the waiting queue](https://github.com/sgl-project/sglang/pull/51502) | `perf/spf-ranking-no-external-probe` | 17.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47252711045) |
| #47253408290<br>[#55190 [Perf] [AMD] qsa: Qwen4 Day0-1 Split-K sparse decode and verify attention that reads the KV pool in place on HIP](https://github.com/sgl-project/sglang/pull/55190) | `perf/qwen4-qsa` | 17.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47253408290) |
| #47250302368<br>[#54389 [Chore] deps: Bump FlashInfer to 0.7.6.post1](https://github.com/sgl-project/sglang/pull/54389) | `bump-flashinfer-0.7.6` | 17.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47250302368) |
| #47253418036 | `perf/qwen4-hc` | 17.2min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47253418036) |
| #47258148675<br>[#55143 [Perf] [NVIDIA] diffusion: Exchange Ulysses Q/K/V in the attention backend's own format](https://github.com/sgl-project/sglang/pull/55143) | `diffusion-ulysses-consumer-format` | 17.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47258148675) |
| #47250666760<br>[#53975 [Feat] mooncake: Lend unused engine HBM to the Mooncake pool](https://github.com/sgl-project/sglang/pull/53975) | `feat/mooncake-hbm-lending` | 15.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47250666760) |
| #47175544206 | `feat/amazon-ergo-wave1-core` | 15.9min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47175544206) |
| #47074430552<br>[#54955 [Perf] [AMD] model-runner: Skip the default Kimi K3.1 cuBLASLt sweep on ROCm](https://github.com/sgl-project/sglang/pull/54955) | `rocm-weight-cache-upstream/03-kimi-gemm-warmup` | 15.1min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47074430552) |
| #47250740809<br>[#48820 [Feat] linker: Support async lookup in prefetch mode](https://github.com/sgl-project/sglang/pull/48820) | `linker-lookup-async` | 14.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47250740809) |
| #47259536105<br>[#55190 [Perf] [AMD] qsa: Qwen4 Day0-1 Split-K sparse decode and verify attention that reads the KV pool in place on HIP](https://github.com/sgl-project/sglang/pull/55190) | `perf/qwen4-qsa` | 14.7min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47259536105) |
| #47259555400 | `perf/qwen4-hc` | 14.6min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47259555400) |
| #47240903200<br>[#55161 [Perf] diffusion: Opt-in FP8 Ulysses exchanges for 16-bit attention](https://github.com/sgl-project/sglang/pull/55161) | `diffusion-ulysses-fp8-exchange` | 13.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47240903200) |
| #47249599325<br>[#53081 [Feat] WeightCache: Define the weight snapshot protocol, schema, and config](https://github.com/sgl-project/sglang/pull/53081) | `weight-snapshot/protocol-schema-config` | 10.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47249599325) |
| #47236620865<br>[#52921 [Refactor] runtime: Enable general optimizations by default](https://github.com/sgl-project/sglang/pull/52921) | `dsv41-cleanup/pr4-sim-draw-ahead` | 9.8min | 4 | extra-a-test-npu, extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), pr-test-npu-finish | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47236620865) |
| #47258352189<br>[#55161 [Perf] diffusion: Opt-in FP8 Ulysses exchanges for 16-bit attention](https://github.com/sgl-project/sglang/pull/55161) | `diffusion-ulysses-fp8-exchange` | 8.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47258352189) |
| #47191597516<br>[#52593 [Feat] models: Support Ling-3.2 VLM with native MTP and DSpark](https://github.com/sgl-project/sglang/pull/52593) | `feat/ling-3.2-vl` | 8.2min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47191597516) |
| #47255558539 | `perf/qwen4-hc` | 7.9min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47255558539) |
| #47255549238<br>[#55190 [Perf] [AMD] qsa: Qwen4 Day0-1 Split-K sparse decode and verify attention that reads the KV pool in place on HIP](https://github.com/sgl-project/sglang/pull/55190) | `perf/qwen4-qsa` | 7.7min | 6 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47255549238) |
| #47252562426 | `perf/qwen4-hc` | 7.5min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47252562426) |
| #47252553513 | `perf/qwen4-qsa` | 7.5min | 7 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47252553513) |
| #47249880817<br>[#53975 [Feat] mooncake: Lend unused engine HBM to the Mooncake pool](https://github.com/sgl-project/sglang/pull/53975) | `feat/mooncake-hbm-lending` | 6.5min | 6 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47249880817) |
| #47291135328<br>[#55161 [Perf] diffusion: Opt-in FP8 Ulysses exchanges for 16-bit attention](https://github.com/sgl-project/sglang/pull/55161) | `diffusion-ulysses-fp8-exchange` | 6.0min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47291135328) |
| #47249627322 | `fix/xpu-device-free-memory` | 5.5min | 7 | extra-a-test-npu, extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47249627322) |

---


## [Run #47332025355](https://github.com/sgl-project/sglang/actions/runs/47332025355)
- **分支**: `feat/evenmoe-integration`
- **总耗时**: 19.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47332025355

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.9min | 代码错误 | 测试文件缺少 __main__ 入口，CI 收集用例时校验失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038016892) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038588142) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038588210) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038588246) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038588270) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038588330) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038588363) |

- **extra-a-test-npu**: run_suite.py 调用 collect_tests 时，ci_register.py 检测到 test_evenmoe_collective_contracts.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError 导致作业退出码 1。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038016892







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47332025355/job/145038112647) |


## [Run #47317339901](https://github.com/sgl-project/sglang/actions/runs/47317339901)
- **分支**: `perf/qwen4-hc`
- **总耗时**: 57.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47317339901

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144988238520) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144988238626) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144988238648) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144988238680) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144988238727) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144988238781) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144987876943) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47317339901/job/144987877013) |


## [Run #47303330974](https://github.com/sgl-project/sglang/actions/runs/47303330974)
- **分支**: `feat/mindiesd-ci-integration`
- **总耗时**: 108.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47303330974

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 65.5min | 其他 | 日志被截断，未见真实错误，仅见失败产物上传，无法确定根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493543) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中段省略，可见部分只有 runner 初始化、artifact 上传和清理，没有 Traceback/RuntimeError。作业名含 multimodal-gen-test，上传了 diffusion-failures 产物，推测用例失败（退出码 5 可能为 setUpClass 中 server 启动失败），但缺少关键错误行，需查看完整日志确认。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493543

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940410481) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940410535) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759667) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759702) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759722) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759730) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759732) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759744) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759819) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144940759849) |
| multimodal-gen-test-1-npu-a3 (1) | 17.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493456) |
| multimodal-gen-test-4-npu-a3 (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493523) |
| multimodal-gen-test-1-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943493528) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943494777) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943494862) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943494941) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943495018) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 23.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47303330974/job/144943495081) |


## [Run #47299392110](https://github.com/sgl-project/sglang/actions/runs/47299392110)
- **分支**: `fix-pd-decode-mamba-budget-upstream`
- **总耗时**: 34.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47299392110

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.1min | 代码错误 | sglang.srt.mem_cache 模块缺少 kv_cache_configurator 属性，导致测试重试耗尽失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927125058) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927489973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927489978) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144929506833) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144929506884) |

- **extra-a-test-npu**: test_sparsity_driven_kv_offload_config.py 报 AttributeError: module 'sglang.srt.mem_cache' has no attribute 'kv_cache_configurator'，retry 超过最大次数抛异常，unittest 出现 1 个 error，退出码非 0。
  - 失败用例: sparsity_driven_kv_offload_config.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927125058





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927141805) |
| sgl-router-build-aarch64 / Build sgl-router | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47299392110/job/144927220958) |


## [Run #47294053046](https://github.com/sgl-project/sglang/actions/runs/47294053046)
- **分支**: `weight-snapshot/protocol-schema-config`
- **总耗时**: 33.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47294053046

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 31.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909862503) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 31.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909862533) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 31.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909862543) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 31.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909862569) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909862606) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 31.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909862644) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909501781) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47294053046/job/144909501800) |


## [Run #47292829580](https://github.com/sgl-project/sglang/actions/runs/47292829580)
- **分支**: `lsyin/sched-pr45`
- **总耗时**: 30.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47292829580

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 28.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905703709) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 28.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905703713) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 28.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905703764) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 28.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905703771) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905703829) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 28.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905703971) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905368612) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47292829580/job/144905368632) |


## [Run #47291932854](https://github.com/sgl-project/sglang/actions/runs/47291932854)
- **分支**: `feat/hisparse-lim-copysfa-opt-217-mtp`
- **总耗时**: 65.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47291932854

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777662) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777772) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777798) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777838) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 7.0min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777843) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777846) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777847) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777852) |
| multimodal-gen-test-4-npu-a3 (1) | 8.5min | 环境问题 | multimodal-gen 测试失败，上传了 diffusion-failures 产物，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904753577) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 7.4min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754092) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754213) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754236) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754285) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754299) |





- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_eplb_min_rebalancing_utilization_threshold.py, npu_eplb_min_rebalancing_utilization_threshold.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902777843




- **multimodal-gen-test-4-npu-a3 (1)**: 日志中段被省略，仅见上传 diffusion-failures-npu-2-part1-2.zip 失败产物，作业以非零退出码结束。结合退出码 5 的约定，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看省略段中的 Traceback/RuntimeError 确认。
  - 失败用例: TestGlmImageDistributedNpu::test_external_ar_batching_multi_output_disaggregation_performance, TestGlmImageDistributedNpu::test_external_ar_batching_multi_output_disaggregation_performance, TestGlmImageDistributedNpu::test_external_ar_batching_multi_output_disaggregation_performance, TestGlmImageDistributedNpu::test_external_ar_batching_multi_output_disaggregation_performance
  链接: https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904753577

- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_qwen3_6_27b_1p_in1024x1024_30_out1024_50ms.py, npu_qwen3_6_27b_1p_in1024x1024_30_out1024_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904754092





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902456475) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144902461366) |
| multimodal-gen-test-4-npu-a3 (0) | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47291932854/job/144904753600) |


## [Run #47291135328](https://github.com/sgl-project/sglang/actions/runs/47291135328)
- **分支**: `diffusion-ulysses-fp8-exchange`
- **总耗时**: 6.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47291135328

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144899751499) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144900051494) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144900051528) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144900051565) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144900051566) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144900051614) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144900051681) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_ulysses_fp8.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144899751499







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47291135328/job/144899751619) |


## [Run #47290844977](https://github.com/sgl-project/sglang/actions/runs/47290844977)
- **分支**: `feat/glm52-dspark-compact-main`
- **总耗时**: 84.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47290844977

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903154911) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155014) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155054) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 14.9min | 环境问题 | 日志中段被省略，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155076) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155089) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155155) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155161) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155188) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905862536) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905862640) |




- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 日志仅显示artifact上传和清理成功，缺少测试执行段的关键Traceback。退出码5表示unittest有errors，最可能是setUpClass中sglang server启动失败（OOM/SIGKILL），需查看省略段确认具体异常。
  - 失败用例: npu_glm52_dspark_compact.py, npu_glm52_dspark_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144903155076







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144902833607) |
| extra-a-test-npu | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144902833626) |
| multimodal-gen-test-4-npu-a3 (1) | 20.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905861931) |
| multimodal-gen-test-1-npu-a3 (1) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905861950) |
| multimodal-gen-test-4-npu-a3 (0) | 24.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905861952) |
| multimodal-gen-test-1-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905862012) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905862468) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905862530) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 21.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290844977/job/144905862577) |


## [Run #47290617942](https://github.com/sgl-project/sglang/actions/runs/47290617942)
- **分支**: `perf/dspark-rocm-flydsl-draft-attention`
- **总耗时**: 49.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47290617942

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898263488) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898562166) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898562175) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898562187) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898562205) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898562402) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898562450) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_dspark_draft_attn_flydsl.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898263488







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47290617942/job/144898263435) |


## [Run #47286678652](https://github.com/sgl-project/sglang/actions/runs/47286678652)
- **分支**: `lsyin/sched-pr45`
- **总耗时**: 45.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47286678652

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 44.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885432932) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 44.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885432968) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 44.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885432980) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 44.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885432987) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 44.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885433007) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 44.5min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885433034) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885133140) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47286678652/job/144885133287) |


## [Run #47284658420](https://github.com/sgl-project/sglang/actions/runs/47284658420)
- **分支**: `lsyin/sched-pr45`
- **总耗时**: 15.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47284658420

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144878812942) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144878812956) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144878813009) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 14.3min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144878813021) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144880594724) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144880594731) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144878490409) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144878498610) |
| sgl-router-build-aarch64 / Build sgl-router | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47284658420/job/144878573563) |


## [Run #47284629123](https://github.com/sgl-project/sglang/actions/runs/47284629123)
- **分支**: `lsyin/sched-pr44`
- **总耗时**: 58.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47284629123

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 57.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144878694546) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 57.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144878694560) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 57.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144878694570) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 57.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144878694597) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 52.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144880516957) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 52.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144880516969) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144878411591) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144878411641) |
| sgl-router-build-aarch64 / Build sgl-router | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47284629123/job/144878492519) |


## [Run #47283744264](https://github.com/sgl-project/sglang/actions/runs/47283744264)
- **分支**: `feat/nemotron35-parse`
- **总耗时**: 81.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47283744264

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876420649) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876098143) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876102890) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876420447) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876420483) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876420552) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876420571) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283744264/job/144876420579) |


## [Run #47283682112](https://github.com/sgl-project/sglang/actions/runs/47283682112)
- **分支**: `feat/nemotron35-rerank`
- **总耗时**: 72.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47283682112

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.6min | 环境问题 | 测试日志文件未生成，测试未实际执行或提前退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127180) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.7min | 环境问题 | 测试脚本退出码5，unittest存在errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127201) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 71.1min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127242) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127253) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明测试脚本未产生日志（可能 setUpClass 阶段 server 启动失败或进程被 SIGKILL），需查看更早日志确认退出码 5 的真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127180

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，未见具体Traceback。退出码5表示unittest有errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看省略部分确认真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127201


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5对应unittest errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127253

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144875824458) |
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144875824484) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127274) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283682112/job/144876127297) |


## [Run #47283076158](https://github.com/sgl-project/sglang/actions/runs/47283076158)
- **分支**: `weight-snapshot/protocol-schema-config`
- **总耗时**: 82.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47283076158

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.7min | 环境问题 | 日志被截断，无法看到真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629329) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.8min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629360) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629329

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，未见具体Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629360

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873334487) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873334516) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629234) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629264) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629407) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47283076158/job/144873629421) |


## [Run #47281084921](https://github.com/sgl-project/sglang/actions/runs/47281084921)
- **分支**: `dsv41-cleanup/pr4-sim-draw-ahead`
- **总耗时**: 30.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47281084921

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.0min | 代码错误 | 导入模块时 Envs 对象缺少 SGLANG_OPT_CUDA_GRAPH_FILL_FAST_PATH 属性导致 AttributeError | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144866785463) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144867106977) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144867106982) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144867106998) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144867107003) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144867107029) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144867107056) |

- **extra-a-test-npu**: muse_spark_hook.py 第32行引用 envs.SGLANG_OPT_CUDA_GRAPH_FILL_FAST_PATH，但 Envs 类未定义该属性，导入即抛 AttributeError，测试收集阶段报错，退出码5。
  - 失败用例: sparsity_driven_kv_offload_config.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144866785463







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47281084921/job/144866785385) |


## [Run #47280171401](https://github.com/sgl-project/sglang/actions/runs/47280171401)
- **分支**: `feat/mooncake-hbm-lending`
- **总耗时**: 5.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47280171401

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144864026724) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144864026733) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144864026756) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144864026791) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144864026793) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144864026812) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144863748058) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47280171401/job/144863753288) |


## [Run #47268801794](https://github.com/sgl-project/sglang/actions/runs/47268801794)
- **分支**: `feat/pp-linker-layer-wise`
- **总耗时**: 109.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47268801794

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.1min | 环境问题 | 上传测试产物时作业已结束，CreateArtifact 返回 403 permission_denied | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826524902) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826524943) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，疑似 server 启动失败或进程异常退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826524989) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.4min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826525017) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826525075) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.2min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 sglang server 启动失败或进程被终止 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826525093) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 upload-artifact 调用 CreateArtifact 收到 403 'job is completed'，导致进程退出码 1；属 runner/作业生命周期与产物上传时序的环境问题，非用例本身失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826524902

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未正常执行或提前退出，未产生日志。结合退出码 5（unittest errors），最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826524943

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未正常执行或提前退出，未产生日志。结合退出码 5（unittest errors），最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826524989

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志末尾仅显示artifact上传和清理，未直接给出Traceback；退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看上传的测试日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826525017

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段被省略，未见具体Traceback；退出码5表明unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826525075

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明用例脚本未正常执行完成，最可能是 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），导致退出码 5。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826525093

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826194197) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47268801794/job/144826194222) |


## [Run #47268735839](https://github.com/sgl-project/sglang/actions/runs/47268735839)
- **分支**: `perf/hicache-layerwise-h2d-window`
- **总耗时**: 104.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47268735839

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.6min | 环境问题 | 测试日志文件未生成，用例未实际执行，作业提前结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304597) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.7min | 环境问题 | 测试日志未生成，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304600) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.7min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304648) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.7min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304680) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，说明测试脚本未产生日志即退出，疑似容器/环境初始化异常或测试进程未启动，非用例收集问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304597

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 无文件，说明用例脚本未产出日志，结合退出码 5 推断 setUpClass 中 server 启动失败（如 OOM 或进程被 SIGKILL），属环境/资源问题而非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304600

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理。结合退出码 5 的常见原因，推测 setUpClass 时 server 启动失败（如 host OOM 或进程被 SIGKILL），导致用例未执行、日志缺失。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304648

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 OOM 或进程被 SIGKILL），但日志中未捕获具体 Traceback，需查看更早的容器内输出确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304680

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144825991432) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826004273) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304610) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47268735839/job/144826304642) |


## [Run #47263518800](https://github.com/sgl-project/sglang/actions/runs/47263518800)
- **分支**: `feat/glm52-dspark-compact-main`
- **总耗时**: 27.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47263518800

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.7min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581702) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581727) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581775) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581789) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581817) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581824) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581844) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 10s），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-False-False-False-1, static-False-False-False-2, static-True-False-False-1, static-True-False-False-2, compact-False-False-False-1
  链接: https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859250079








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859257217) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47263518800/job/144859581703) |


## [Run #47260650098](https://github.com/sgl-project/sglang/actions/runs/47260650098)
- **分支**: `feat/glm52-dspark-compact-main`
- **总耗时**: 42.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47260650098

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_npu_flash_mla.py 单元测试失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779447) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053426) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053454) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053504) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053513) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053524) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053564) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053618) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_flash_mla.py 的 passed 为 false（exit code 1），其余 NPU 用例均通过，最终进程以 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: 5-expected0, False, True, test_graph_metadata_preserves_prefix_and_stable_addresses, npu_flash_mla.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779447








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144801779431) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47260650098/job/144802053483) |


## [Run #47259739462](https://github.com/sgl-project/sglang/actions/runs/47259739462)
- **分支**: `perf/qwen4-qwen4exp`
- **总耗时**: 13.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47259739462

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.6min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47259739462/job/144796474476) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259739462/job/144796153068) |
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259739462/job/144796153075) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259739462/job/144796474449) |


## [Run #47259555400](https://github.com/sgl-project/sglang/actions/runs/47259555400)
- **分支**: `perf/qwen4-hc`
- **总耗时**: 14.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47259555400

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看省略的中间日志。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841456) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.6min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841614) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分显示测试日志已成功上传、post job cleanup 正常执行，无 Traceback 或退出码信息；失败点位于被省略的中间段，需结合完整日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841456

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志省略了中间关键部分，仅显示artifact上传和清理成功。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志中的Traceback确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841614

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795539407) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795551021) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841402) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841412) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841446) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259555400/job/144795841453) |


## [Run #47259536105](https://github.com/sgl-project/sglang/actions/runs/47259536105)
- **分支**: `perf/qwen4-qsa`
- **总耗时**: 14.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47259536105

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.9min | 环境问题 | 日志被截断，无法看到真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722230) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722230

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795442868) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795442883) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722145) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722170) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722193) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722221) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47259536105/job/144795722273) |


## [Run #47258352189](https://github.com/sgl-project/sglang/actions/runs/47258352189)
- **分支**: `diffusion-ulysses-fp8-exchange`
- **总耗时**: 8.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47258352189

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791479485) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791764086) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791764094) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791764121) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791764181) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791764188) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791764192) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_ulysses_fp8.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791479485







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47258352189/job/144791491037) |


## [Run #47258148675](https://github.com/sgl-project/sglang/actions/runs/47258148675)
- **分支**: `diffusion-ulysses-consumer-format`
- **总耗时**: 17.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47258148675

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144791070344) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144791070359) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144790776486) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144790791029) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144791070251) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144791070284) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144791070290) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47258148675/job/144791070332) |


## [Run #47255847859](https://github.com/sgl-project/sglang/actions/runs/47255847859)
- **分支**: `fix/npu-dsv4-pool-budget`
- **总耗时**: 28.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47255847859

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144795292897) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144795292966) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144795292982) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144795292999) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144795293102) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144793733163) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144793736202) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794004952) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794005068) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794005079) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794005089) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794005101) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 24.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794005136) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794005152) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144794005168) |
| multimodal-gen-test-4-npu-a3 (0) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144795292362) |
| multimodal-gen-test-4-npu-a3 (1) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255847859/job/144795292429) |


## [Run #47255558539](https://github.com/sgl-project/sglang/actions/runs/47255558539)
- **分支**: `perf/qwen4-hc`
- **总耗时**: 7.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47255558539

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.0min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323574) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.7min | 环境问题 | 日志中未见明确错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的测试执行段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323594) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323625) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.7min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323629) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.7min | 环境问题 | 日志中未见明确错误，作业在 artifact 上传后正常清理，失败原因需查看被省略的测试执行段 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323701) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.7min | 其他 | 日志被截断，未见真实错误，无法确定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323731) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中间省略，仅见artifact上传与清理，未见Traceback。退出码5表示unittest有errors，常见于setUpClass阶段sglang server启动失败（如host OOM、进程被SIGKILL）。需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323574

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅显示 runner 启动、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；关键测试执行与错误 Traceback 位于省略部分，无法据此判定具体原因，建议查看完整日志中退出码 5 对应的 setUpClass/server 启动错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323594

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志被截断，仅显示artifact上传和清理过程，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323625

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM或进程被SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323629

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅显示 checkout、artifact 上传和 post-job 清理均成功，无 Traceback/RuntimeError。真实失败点位于省略的测试执行部分，结合退出码 5 推测为 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323701

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段省略，仅见 artifact 上传成功与 Node.js 弃用警告，无 Traceback/RuntimeError；退出码 5 提示 unittest 有 errors，疑为 setUpClass 中 sglang server 启动失败，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782323731

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782010720) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255558539/job/144782013795) |


## [Run #47255549238](https://github.com/sgl-project/sglang/actions/runs/47255549238)
- **分支**: `perf/qwen4-qsa`
- **总耗时**: 7.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47255549238

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.4min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361751) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.5min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361777) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.4min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361793) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.4min | 环境问题 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理正常结束，无法定位具体错误。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361847) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.5min | 环境问题 | 日志中未见明确错误，作业在测试后正常上传产物并清理，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361871) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | 其他 | 日志被截断，缺少真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782362029) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5对应unittest errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361751

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，未见 Traceback/RuntimeError 或退出码 5 的上下文；需查看被省略的中间测试执行日志确认是否为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361777

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分显示测试产物上传成功、清理正常，无Traceback或退出码信息；失败点位于被省略的中间日志，需结合完整日志确认是否为server启动失败或OOM。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361793

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均成功；中间省略部分才可能含退出码5及 setUpClass 启动失败等真实错误，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361847

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分显示测试日志已成功上传、post job cleanup 正常执行，无 Traceback 或 RuntimeError。失败点位于省略的中间段，需结合退出码 5（unittest errors，常见为 setUpClass 阶段 server 启动失败）进一步定位。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782361871

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和清理阶段，均正常；中间省略部分包含实际测试执行与错误，但未提供。需查看完整日志中的 Traceback/RuntimeError 及退出码 5 对应的 setUpClass 失败信息。
  链接: https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782362029

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782095898) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47255549238/job/144782095922) |


## [Run #47253418036](https://github.com/sgl-project/sglang/actions/runs/47253418036)
- **分支**: `perf/qwen4-hc`
- **总耗时**: 17.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47253418036

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362895) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362895

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775104373) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775110144) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362848) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362878) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362885) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362923) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253418036/job/144775362953) |


## [Run #47253408290](https://github.com/sgl-project/sglang/actions/runs/47253408290)
- **分支**: `perf/qwen4-qsa`
- **总耗时**: 17.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47253408290

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.6min | 其他 | 日志被截断，未见真实错误，无法确定失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511084) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅显示 artifact 上传成功和 Node.js 弃用警告，中间省略了关键测试输出。需查看完整日志中 unittest 的 Traceback/RuntimeError 才能定位（退出码 5 提示 setUpClass 中 server 启动失败可能）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511084

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775192316) |
| extra-a-test-npu | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775192425) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511050) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511091) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511101) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511116) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47253408290/job/144775511181) |


## [Run #47252711045](https://github.com/sgl-project/sglang/actions/runs/47252711045)
- **分支**: `perf/spf-ranking-no-external-probe`
- **总耗时**: 17.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47252711045

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772761973) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772426411) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772426477) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772761951) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772761995) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772762018) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772762034) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252711045/job/144772762041) |


## [Run #47252562426](https://github.com/sgl-project/sglang/actions/runs/47252562426)
- **分支**: `perf/qwen4-hc`
- **总耗时**: 7.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47252562426

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.2min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222148) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.5min | 环境问题 | 测试脚本退出码5，unittest 存在 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222153) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.5min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222172) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.5min | 环境问题 | 日志中未见明确错误，但用例脚本退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222217) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222304) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.1min | 环境问题 | 日志被截断，无法看到真实错误，但作业在测试阶段失败并上传了测试日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222380) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段被省略，未见具体Traceback；退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222148

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，未见具体 Traceback；但退出码5对应 unittest errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL）。日志末尾仅显示 artifact 上传成功与清理，无测试通过信息，需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222153

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见 artifact 上传与清理，无 Traceback。退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222172

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（host OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222217

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 作业在artifact上传后正常清理，中间省略部分应含测试失败信息。退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志中的Traceback确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222304

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中间省略，仅见 artifact 上传与清理，未见 Traceback。按背景，退出码5多为 setUpClass 中 sglang server 启动失败（如 host OOM/进程被 SIGKILL），需查看上传的 selected-test-logs 确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144772222380

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144771892343) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252562426/job/144771902451) |


## [Run #47252553513](https://github.com/sgl-project/sglang/actions/runs/47252553513)
- **分支**: `perf/qwen4-qsa`
- **总耗时**: 7.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47252553513

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 6.3min | 其他 | 作业被取消，非测试失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144771885542) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，多为setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772189999) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.4min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190032) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | 环境问题 | 测试脚本退出码5，unittest 出现 errors，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190095) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 5.4min | 环境问题 | 日志中未见明确错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190119) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190134) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.5min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190168) |

- **extra-a-test-npu**: 日志显示所有 NPU 单元测试均 passed，随后出现 'The operation was canceled'，属外部取消（如超时或手动取消），并非用例失败或环境崩溃。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144771885542

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最常见为setUpClass时sglang server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772189999

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，未见具体Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190032

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见测试日志 artifact 上传成功、作业清理正常，未见具体 Traceback。退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看省略段真实错误确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190095

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志省略了中间部分，仅显示 artifact 上传和清理成功，无 Traceback。退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190119

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中间省略，仅见artifact上传和清理，无Traceback。退出码5表示unittest有errors，多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190134

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志仅显示artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144772190168

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47252553513/job/144771886084) |


## [Run #47250740809](https://github.com/sgl-project/sglang/actions/runs/47250740809)
- **分支**: `linker-lookup-async`
- **总耗时**: 14.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47250740809

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766532632) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766532642) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766532754) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766532935) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766248363) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766252393) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766532647) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250740809/job/144766532674) |


## [Run #47250666760](https://github.com/sgl-project/sglang/actions/runs/47250666760)
- **分支**: `feat/mooncake-hbm-lending`
- **总耗时**: 15.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47250666760

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144766080584) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144765597562) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144765599271) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144766080491) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144766080600) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144766080613) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144766080631) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250666760/job/144766080658) |


## [Run #47250302368](https://github.com/sgl-project/sglang/actions/runs/47250302368)
- **分支**: `bump-flashinfer-0.7.6`
- **总耗时**: 17.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47250302368

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031479140) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031479183) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031133534) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031145835) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031479101) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031479131) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031479142) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47250302368/job/145031479197) |


## [Run #47249880817](https://github.com/sgl-project/sglang/actions/runs/47249880817)
- **分支**: `feat/mooncake-hbm-lending`
- **总耗时**: 6.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47249880817

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092462) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.8min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092535) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.7min | 环境问题 | 测试脚本退出码5，unittest出现errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092567) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.0min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，作业失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092665) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092667) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 5.0min | 环境问题 | 日志中未见明确错误，但用例退出码5提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092794) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略部分才可能含退出码 5 的 unittest errors（如 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092462

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092535

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，未见具体Traceback。退出码5表示unittest存在errors，最常见为setUpClass时sglang server启动失败（host OOM或进程被SIGKILL）。需查看省略部分确认真实异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092567

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未生成日志，可能 setUpClass 阶段 server 启动失败或进程被 SIGKILL，导致无日志产物上传。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092665

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092667

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志被截断，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144763092794

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144762790179) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47249880817/job/144762790272) |


## [Run #47249627322](https://github.com/sgl-project/sglang/actions/runs/47249627322)
- **分支**: `fix/xpu-device-free-memory`
- **总耗时**: 5.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47249627322

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 其他 | 作业被外部取消，非测试失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144761901926) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.3min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216553) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.1min | 环境问题 | 测试日志文件未生成，用例脚本异常退出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216658) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.1min | 环境问题 | 测试日志文件未生成，测试用例未实际执行或提前退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216666) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.1min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216674) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.1min | 环境问题 | 测试日志文件未生成，测试用例未实际执行或提前退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216683) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.2min | 环境问题 | 测试日志文件未生成，测试未实际执行或提前失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216844) |

- **extra-a-test-npu**: 日志显示所有已运行测试均通过（OK），最后出现 ##[error]The operation was canceled，说明作业被取消（可能超时或手动取消），并非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144761901926

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无artifacts上传；结合退出码5，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），导致unittest出现errors，测试日志缺失。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216553

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传，说明测试脚本未正常产出日志；结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216658

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，说明测试脚本未产生日志即结束，可能为容器/环境初始化异常或测试进程提前退出，需检查作业脚本执行情况。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216666

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理。结合退出码 5 的说明，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致用例 error 且未产生日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216674

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示未找到 /tmp/test-logs/*.log，说明测试脚本未产出日志，可能 setUpClass 阶段 server 启动失败或进程被终止，导致用例未运行、无日志可上传。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216683

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无测试输出，作业在测试阶段无产物即结束，疑似测试脚本或容器环境异常导致用例未运行，需查看被省略的中间日志确认具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144762216844

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47249627322/job/144761902022) |


## [Run #47249599325](https://github.com/sgl-project/sglang/actions/runs/47249599325)
- **分支**: `weight-snapshot/protocol-schema-config`
- **总耗时**: 10.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47249599325

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144762177257) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144762177306) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144762177351) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144762177364) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144762177382) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144761824187) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144761829512) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47249599325/job/144762177254) |


## [Run #47240903200](https://github.com/sgl-project/sglang/actions/runs/47240903200)
- **分支**: `diffusion-ulysses-fp8-exchange`
- **总耗时**: 13.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47240903200

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.8min | 代码错误 | 测试文件缺少 __main__ 入口导致用例收集失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144732906357) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144733450979) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144733451028) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144733451095) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144733451112) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144733781713) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144733781754) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_ulysses_fp8.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，进程退出码 1。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144732906357







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| set-image-config | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144731928544) |
| check-changes | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144731928881) |
| pr-gate / pr-gate | 1.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144732440447) |
| pr-gate-extra / pr-gate | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144732440490) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144732906382) |
| sgl-router-build-aarch64 / Restore sgl-router | 1.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144732906610) |
| Analyze failure report / cross-reference failures with recommendations | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47240903200/job/144738116416) |


## [Run #47239103224](https://github.com/sgl-project/sglang/actions/runs/47239103224)
- **分支**: `split50156/multi-cta-verify-sampling`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47239103224

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144726154468) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144728471296) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144728471323) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144728471332) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144728471334) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144728471361) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144728471399) |








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| check-changes | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144725676757) |
| Recommend tests from coverage | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144726227039) |
| Analyze failure report / cross-reference failures with recommendations | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47239103224/job/144731306824) |


## [Run #47236675448](https://github.com/sgl-project/sglang/actions/runs/47236675448)
- **分支**: `pp-fix/mooncake-transfer-room-parallel`
- **总耗时**: 27.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47236675448

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47236675448/job/144721565986) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| pr-gate-extra / pr-gate | 2.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236675448/job/144717725019) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236675448/job/144717792676) |
| sgl-router-build-aarch64 / Restore sgl-router | 2.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236675448/job/144717792844) |
| Recommend tests from coverage | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236675448/job/144718702726) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236675448/job/144721566009) |
| Analyze failure report / cross-reference failures with recommendations | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236675448/job/144723432535) |


## [Run #47236620865](https://github.com/sgl-project/sglang/actions/runs/47236620865)
- **分支**: `dsv41-cleanup/pr4-sim-draw-ahead`
- **总耗时**: 9.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47236620865

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.7min | 代码错误 | 导入模块时 Envs 对象缺少 SGLANG_OPT_CUDA_GRAPH_FILL_FAST_PATH 属性，导致测试收集阶段报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144717793443) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.2min | 环境问题 | 测试日志未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446270) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 环境问题 | 测试日志文件未生成，用例未实际执行，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446299) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446342) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446345) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446378) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446436) |
| pr-test-npu-finish | 1.7min | 其他 | 汇总作业检测到多个依赖测试作业失败，因此主动报错退出。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144719420210) |

- **extra-a-test-npu**: muse_spark_hook.py 第32行引用 envs.SGLANG_OPT_CUDA_GRAPH_FILL_FAST_PATH，但 Envs 类未定义该属性，触发 AttributeError，test_sparsity_driven_kv_offload_config.py 导入失败，unittest 报 errors=1，退出码 5。
  - 失败用例: sparsity_driven_kv_offload_config.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144717793443

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446270

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，作业在 k8s 步骤后直接进入清理。结合退出码 5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致用例未运行、日志缺失。
  链接: https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144718446299





- **pr-test-npu-finish**: pr-test-npu-finish 仅汇总 needs 结果：extra-a-test-npu、extra-b-test-1/2/4-npu-a3 均为 failure，脚本检测到 failure/cancelled 后 exit 1。日志未含具体测试错误，需查看这些子作业日志（如 setUpClass 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144719420210

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| pr-gate / pr-gate | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144717488092) |
| Recommend tests from coverage | 1.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144717793403) |
| Analyze failure report / cross-reference failures with recommendations | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47236620865/job/144719419900) |


## [Run #47235181334](https://github.com/sgl-project/sglang/actions/runs/47235181334)
- **分支**: `hwoo/delta-recipes-sglang`
- **总耗时**: 20.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47235181334

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144719099506) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144719099570) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144719099604) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144719362603) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144719362611) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| pr-gate-extra / pr-gate | 1.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144718050238) |
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144718186033) |
| sgl-router-build-aarch64 / Restore sgl-router | 2.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144718186208) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144718659167) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144719099503) |
| Analyze failure report / cross-reference failures with recommendations | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47235181334/job/144723317448) |


## [Run #47191597516](https://github.com/sgl-project/sglang/actions/runs/47191597516)
- **分支**: `feat/ling-3.2-vl`
- **总耗时**: 8.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47191597516

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.2min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219761) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 6.2min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219791) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.2min | 环境问题 | 日志中未见明确错误，但作业以退出码5结束，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219806) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示产物上传和清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219811) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.1min | 其他 | 日志被截断，未见真实错误，仅显示测试日志已上传且作业正常清理 | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219886) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.1min | 环境问题 | 日志被截断，无法看到真实错误，但作业在测试阶段失败并上传了测试日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559220120) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。按退出码5推断为unittest errors，常见于setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219761

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219791

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志省略了中间部分，仅显示artifact上传和清理成功，无Traceback。退出码5表示unittest存在errors，最常见为setUpClass时server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219806

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志为作业准备、artifact 上传与 post-job 清理，均成功；中间省略部分才可能含退出码5及setUpClass server启动失败等真实错误，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219811

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅为 runner 初始化、下载 action、上传 artifact 和 post job 清理，未包含 unittest 失败或退出码 5 的 Traceback，无法定位具体原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559219886

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中间省略，仅见 artifact 上传与清理，未见 Traceback。按背景，退出码5多为 setUpClass 中 sglang server 启动失败（如 OOM/SIGKILL），需查看上传的 selected-test-logs 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144559220120

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144558591855) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47191597516/job/144558591875) |


## [Run #47175544206](https://github.com/sgl-project/sglang/actions/runs/47175544206)
- **分支**: `feat/amazon-ergo-wave1-core`
- **总耗时**: 15.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47175544206

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.9min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184763) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184763

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144500573990) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144500574025) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184370) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184463) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184501) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184527) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47175544206/job/144501184764) |


## [Run #47167598724](https://github.com/sgl-project/sglang/actions/runs/47167598724)
- **分支**: `lora-quant-stack-06-loader-integration`
- **总耗时**: 5.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47167598724

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| set-image-config | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47167598724/job/144471869827) |



## [Run #47155146291](https://github.com/sgl-project/sglang/actions/runs/47155146291)
- **分支**: `k31/rocm-dspark-draft-kv-ring`
- **总耗时**: 45.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47155146291

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | test_npu_flash_mla.py 测试失败，退出码 1 | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144902134589) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144902134611) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144902134641) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144902134651) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144902134716) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144902134748) |

- **extra-a-test-npu**: NPU 单元测试中 test_npu_flash_mla.py 执行失败（exit code 1），其余用例均通过，最终进程退出码 255。日志省略了具体 Traceback，需查看该用例详细报错定位原因。
  - 失败用例: True-None-False-True-True, True-None-True-True-True, True-0-False-True-True, True-0-True-True-True, True-1-False-True-True
  链接: https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901772646







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47155146291/job/144901784724) |


## [Run #47074430552](https://github.com/sgl-project/sglang/actions/runs/47074430552)
- **分支**: `rocm-weight-cache-upstream/03-kimi-gemm-warmup`
- **总耗时**: 15.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47074430552

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13.4min | 环境问题 | 日志中未见明确错误，作业在清理阶段正常结束，失败原因需查看被省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693283883) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志首尾均为正常流程（下载 action、上传 artifact、post cleanup），无 Traceback/RuntimeError。中间省略部分可能含真实错误，如 setUpClass 中 server 启动失败或 OOM，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693283883

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144692923529) |
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144692923634) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693283736) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693283799) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693283849) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693283851) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47074430552/job/144693284043) |


---
*Auto-generated by ci_monitor.py*