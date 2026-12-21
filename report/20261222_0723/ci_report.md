# NPU CI 执行监控（2026-12-21）
**生成时间**: 2026-12-22 07:22
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-21 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 195

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1282 个 | 失败 147 个 | 成功 Job 平均耗时 10.2min
- **Run 执行情况**: 成功 118 个 | 失败 77 个 | 成功 Run 平均耗时 19.2min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 43.2min | #50444636483 | [job link](https://github.com/sgl-project/sglang/actions/runs/50444636483/job/156471155364) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 38.6min | #50807355599 | [job link](https://github.com/sgl-project/sglang/actions/runs/50807355599/job/156797623928) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.8min | #50740499216 | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636324) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.6min | #50704763694 | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020333) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.3min | #50730811590 | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227789) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 34.5min | #50741503284 | [job link](https://github.com/sgl-project/sglang/actions/runs/50741503284/job/156581115985) |
| multimodal-gen-test-4-npu-a3 (0) | 33.8min | #50806412580 | [job link](https://github.com/sgl-project/sglang/actions/runs/50806412580/job/156794172646) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 33.1min | #50787251702 | [job link](https://github.com/sgl-project/sglang/actions/runs/50787251702/job/156782968522) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 32.3min | #50748648735 | [job link](https://github.com/sgl-project/sglang/actions/runs/50748648735/job/156603889301) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 32.1min | #50741701411 | [job link](https://github.com/sgl-project/sglang/actions/runs/50741701411/job/156584271877) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 30.3min | #50810623121 | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810628434) |
| multimodal-gen-test-4-npu-a3 (1) | 23.8min | #50704763694 | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268192) |
| multimodal-gen-test-4-npu-a3 (1) | 23.7min | #50740499216 | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052427) |
| multimodal-gen-test-4-npu-a3 (1) | 23.2min | #50730811590 | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939238) |
| multimodal-gen-test-4-npu-a3 (1) | 16.9min | #50706935943 | [job link](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780366947) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.9min | #50685465537 | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400969994) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.7min | #50729335968 | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868432) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.4min | #50740499216 | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636481) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | #50719420248 | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470213) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 12.1min | #50804969733 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350213) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 141 | 70 | 60 | 6 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657493)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382862)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638499165)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549006)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404474) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 141 | 130 | 1 | 7 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864228) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 139 | 126 | 1 | 7 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50716508568/job/156499255567) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 139 | 127 | 1 | 6 | 5 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470213) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 137 | 129 | 1 | 5 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193445) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 137 | 127 | 0 | 5 | 5 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 22 | 17 | 0 | 4 | 1 | - |
| multimodal-gen-test-4-npu-a3 (1) | 25 | 20 | 4 | 0 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052427)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939238)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780366947)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268192) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 22 | 18 | 0 | 3 | 1 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 22 | 17 | 0 | 3 | 2 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 22 | 18 | 0 | 3 | 1 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 19 | 15 | 0 | 3 | 1 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 22 | 18 | 0 | 3 | 1 | - |
| extra-a-test-npu | 189 | 187 | 2 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868040150)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782449824) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 19 | 16 | 0 | 2 | 1 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `dspark_npu_dispatch.py` | 60 | 0 | 60 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657493)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382862)<br>[extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638499165) |
| `minimax_h3_t2va_2npu` | 4 | 0 | 4 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052427)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939238)<br>[multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780366947) |
| `npu_dsa_cache_layer_split.py` | 76 | 74 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868040150)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782449824) |
| `npu_pd_disaggregation.py` | 65 | 63 | 2 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470213)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50716508568/job/156499255567) |
| `npu_cudagraph_backend_capture.py` | 25 | 24 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864228) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #50740499216 | `feat/megamoe_single` | 46.4min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50740499216) |
| #50738000249<br>[#58572 [Feat] mm: Bound the /dev/shm bytes in-flight multimodal features hold](https://github.com/sgl-project/sglang/pull/58572) | `mick/mm-shm-budget-offloop` | 44.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50738000249) |
| #50737956007<br>[#59852 [Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | `mick/ora-model-support` | 44.5min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50737956007) |
| #50737989895<br>[#58559 [Perf] multimodal/cache: Serve resent DeepSeek-V4.1 screenshots from the preprocess cache](https://github.com/sgl-project/sglang/pull/58559) | `mick/mm-preprocess-cache-cua` | 44.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50737989895) |
| #50704763694 | `feat/megamoe_single` | 43.4min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50704763694) |
| #50738443642<br>[#54843 [Fix] dflash: Add a dflash-draft TP sync site for the drafted block](https://github.com/sgl-project/sglang/pull/54843) | `kevin/dflash-draft-tp-sync` | 42.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50738443642) |
| #50719420248<br>[#57155 [Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | `opt/mxfp4_w4a8` | 42.2min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50719420248) |
| #50730811590<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 40.0min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50730811590) |
| #50717626781<br>[#46927 [Feat] clover: Add native serving and self-speculative decoding](https://github.com/sgl-project/sglang/pull/46927) | `feature/clover-support` | 36.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50717626781) |
| #50729335968<br>[#51057 [Perf] spec: let the post-verify graph key bound be raised](https://github.com/sgl-project/sglang/pull/51057) | `split50156/post-verify-graph-key-bound` | 36.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50729335968) |
| #50810623121<br>[#54400 [Feat] [NPU] deepseek-v4.1: Support interleaved prefill context parallelism](https://github.com/sgl-project/sglang/pull/54400) | `12011` | 35.5min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50810623121) |
| #50740214824<br>[#56712 [Perf] hisparse: Copy speculative misses in host-address order](https://github.com/sgl-project/sglang/pull/56712) | `hisparse_kernel_opt` | 31.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50740214824) |
| #50748982742<br>[#59307 [Fix] [NPU] attention: Use compressed sliding-window masks for eager FIA decode](https://github.com/sgl-project/sglang/pull/59307) | `feat/step35-fia-a3-main` | 31.1min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50748982742) |
| #50804907813<br>[#60014 [Fix] [NPU] graph: Wait for input updates before first replay](https://github.com/sgl-project/sglang/pull/60014) | `fix/npu-first-replay-main-207005` | 30.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50804907813) |
| #50720937424<br>[#59852 [Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | `mick/ora-model-support` | 26.5min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50720937424) |
| #50739965748<br>[#54949 [Feat] scheduler: Prefill chunk sharing, and a small class and age caps for shortest-prefill-first](https://github.com/sgl-project/sglang/pull/54949) | `pohanh/spf-small-class-age-caps` | 25.5min | 3 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50739965748) |
| #50718764023<br>[#57213 [Feat] [CPU] DeepSeek-V4.1-Flash: [2/N] Add interleaved apply_rotary_emb_cpu kernel](https://github.com/sgl-project/sglang/pull/57213) | `xg/dsv41flash/p2/rope` | 24.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50718764023) |
| #50668229202<br>[#59333 [Perf] pd-decode: Skip unused vision tower and VLM cache reservation on pure PD decode](https://github.com/sgl-project/sglang/pull/59333) | `JustinTong0323/pd-decode-skip-vit` | 24.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50668229202) |
| #50739919182<br>[#58106 [Feat] nemotron_shortcut: Offload SDSA index keys through HiCache](https://github.com/sgl-project/sglang/pull/58106) | `shreyasm/upstream-hicache-index-keys` | 24.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50739919182) |
| #50739970494<br>[#54634 [Feat] disaggregation: Cap PD decode admission at k running requests with a max-wait guard](https://github.com/sgl-project/sglang/pull/54634) | `pohanh/k31up-pd-decode-admit-cap` | 24.1min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50739970494) |
| #50685465537<br>[#59852 [Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | `mick/ora-model-support` | 23.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50685465537) |
| #50741586613<br>[#60044 [Feat] [Intel] GLM-5.3-Flash: [4/N] Add mHC CPU kernels](https://github.com/sgl-project/sglang/pull/60044) | `opt/glm5.3/mhc` | 21.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50741586613) |
| #50758934663<br>[#55896 [Feat] hicache: Add int8 temporal state storage for MambaPoolHost](https://github.com/sgl-project/sglang/pull/55896) | `feat/hicache-mamba-int8` | 21.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50758934663) |
| #50724388237 | `tlx-ops-gfx950-triton` | 20.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50724388237) |
| #50758885907<br>[#58031 [Feat] [NVIDIA] moe: Run deterministic BF16 MoE on FlashInfer's batch-invariant MoELayer](https://github.com/sgl-project/sglang/pull/58031) | `feat/flashinfer-bi-moe-bf16` | 20.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50758885907) |
| #50688475477<br>[#59855 [Fix] sessions: Bound retained multimodal feature payloads in StreamingSession](https://github.com/sgl-project/sglang/pull/59855) | `mick/session-release-mm-inputs` | 20.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50688475477) |
| #50685211408<br>[#59791 [Fix] disaggregation: Validate encoder results against a shared MessagePack schema](https://github.com/sgl-project/sglang/pull/59791) | `codex/epd-embedding-schema` | 20.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50685211408) |
| #50755522730<br>[#53316 [Feat] sail: support MegaMoE fused MoE and MegaGate routing [6/N]](https://github.com/sgl-project/sglang/pull/53316) | `ywj/upstream_pla` | 20.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50755522730) |
| #50646434591<br>[#59086 [Refactor] kernels: Share SM120 MLA dispatch and speculative verification setup](https://github.com/sgl-project/sglang/pull/59086) | `bbuf/cleanup-round12-1217` | 20.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50646434591) |
| #50658265079<br>[#59853 [Perf] multimodal: Cut VLM pre-forward host latency across token expansion, feature hashing, and IPC/VMM lease recycling](https://github.com/sgl-project/sglang/pull/59853) | `mick/vlm-prefwd-hotpath` | 20.0min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50658265079) |
| #50658284571<br>[#59855 [Fix] sessions: Bound retained multimodal feature payloads in StreamingSession](https://github.com/sgl-project/sglang/pull/59855) | `mick/session-release-mm-inputs` | 19.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50658284571) |
| #50725756346<br>[#59052 [Feat] [AMD] dsv4: Enable gfx950 native MXFP4 KV-cache serving](https://github.com/sgl-project/sglang/pull/59052) | `codex/upstream-mxfp4-dsv41-17` | 19.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50725756346) |
| #50760243255<br>[#54844 [Perf] [AMD] dsv4: aiter MegaMoEv2 fused routes and ROCm router gate for V4.1 DEP on HIP](https://github.com/sgl-project/sglang/pull/54844) | `dsv41/aiter-megamoe-dep-routes` | 19.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50760243255) |
| #50712907418<br>[#59852 [Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | `mick/ora-model-support` | 19.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50712907418) |
| #50716065668<br>[#50720 [Feat] HiCache: Support page_unified for hybrid full attention and GDN/KDA state](https://github.com/sgl-project/sglang/pull/50720) | `page-unified-mamba` | 19.5min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50716065668) |
| #50710772345<br>[#59333 [Perf] pd-decode: Skip unused vision tower and VLM cache reservation on pure PD decode](https://github.com/sgl-project/sglang/pull/59333) | `JustinTong0323/pd-decode-skip-vit` | 19.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50710772345) |
| #50673097954<br>[#59086 [Refactor] kernels: Share SM120 MLA dispatch and speculative verification setup](https://github.com/sgl-project/sglang/pull/59086) | `bbuf/cleanup-round12-1217` | 19.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50673097954) |
| #50729241250<br>[#54815 [Fix] disaggregation: Deduplicate replicated DSA and DSA_TAIL mooncake transfers across heterogeneous attn_tp](https://github.com/sgl-project/sglang/pull/54815) | `pr-mooncake-dsa-dedup` | 18.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50729241250) |
| #50661776653<br>[#59333 [Perf] pd-decode: Skip unused vision tower and VLM cache reservation on pure PD decode](https://github.com/sgl-project/sglang/pull/59333) | `JustinTong0323/pd-decode-skip-vit` | 18.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50661776653) |
| #50475585248<br>[#59307 [Fix] [NPU] attention: Use compressed sliding-window masks for eager FIA decode](https://github.com/sgl-project/sglang/pull/59307) | `feat/step35-fia-a3-main` | 18.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50475585248) |
| #50672192912<br>[#59855 [Fix] sessions: Bound retained multimodal feature payloads in StreamingSession](https://github.com/sgl-project/sglang/pull/59855) | `mick/session-release-mm-inputs` | 18.8min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50672192912) |
| #50735472922<br>[#53202 [Feat] megakernel: Select providers for out-of-tree platforms](https://github.com/sgl-project/sglang/pull/53202) | `dev/dlal/oot-megakernel-selection` | 18.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50735472922) |
| #50724010889<br>[#58559 [Perf] multimodal/cache: Serve resent DeepSeek-V4.1 screenshots from the preprocess cache](https://github.com/sgl-project/sglang/pull/58559) | `mick/mm-preprocess-cache-cua` | 18.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50724010889) |
| #50696905876<br>[#59852 [Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | `mick/ora-model-support` | 18.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50696905876) |
| #50658914470<br>[#58572 [Feat] mm: Bound the /dev/shm bytes in-flight multimodal features hold](https://github.com/sgl-project/sglang/pull/58572) | `mick/mm-shm-budget-offloop` | 18.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50658914470) |
| #50462842645<br>[#60008 [Perf] [NPU] DCP: Optimize small-batch Kimi K3.1 target verification](https://github.com/sgl-project/sglang/pull/60008) | `npu/kimi-k31-dcp` | 18.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50462842645) |
| #50763957885<br>[#57984 [Feat] [MLU] sampling: Support native sampling and speculative verification](https://github.com/sgl-project/sglang/pull/57984) | `mlu-sampling` | 18.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50763957885) |
| #50748853451<br>[#58327 [Refactor] quantization: :recycle: Unify online quantization capabilities and config contract](https://github.com/sgl-project/sglang/pull/58327) | `junlin/online-quant-capabilities` | 18.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50748853451) |
| #50674156140<br>[#59852 [Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | `mick/ora-model-support` | 18.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50674156140) |
| #50711831749<br>[#57155 [Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | `opt/mxfp4_w4a8` | 18.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50711831749) |
| #50687097278<br>[#57043 [Fix] parser: Recover template-opened skipped-think answers on natural EOS](https://github.com/sgl-project/sglang/pull/57043) | `fix/glm45-eos-skipped-think` | 18.3min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50687097278) |
| #50744953118<br>[#46927 [Feat] clover: Add native serving and self-speculative decoding](https://github.com/sgl-project/sglang/pull/46927) | `feature/clover-support` | 18.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50744953118) |
| #50724017467<br>[#58572 [Feat] mm: Bound the /dev/shm bytes in-flight multimodal features hold](https://github.com/sgl-project/sglang/pull/58572) | `mick/mm-shm-budget-offloop` | 18.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50724017467) |
| #50660092912<br>[#59852 [Feat] ora: Support Amazon-FAR Ora (Real-time Omni Action Model)](https://github.com/sgl-project/sglang/pull/59852) | `mick/ora-model-support` | 18.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50660092912) |
| #50760503421<br>[#56082 [Perf] [AMD] dsv4: Pass the V4.1 shared expert to aiter MegaMoEv2 fused routes](https://github.com/sgl-project/sglang/pull/56082) | `dsv41/aiter-megamoe-shared-in` | 18.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50760503421) |
| #50742800260<br>[#58640 [Feat] [AMD] pd: Support GLM-5.x DSA DCP decodes on ROCm Mooncake](https://github.com/sgl-project/sglang/pull/58640) | `amd/glm5-pd-dsa-dcp-rocm` | 18.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50742800260) |
| #50737052423<br>[#54950 [Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950) | `opt/glm5.3/silu_and_mul_clamp_cpu` | 18.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50737052423) |
| #50706935943<br>[#55840 [Fix] diffusion: support Cache-DiT under hybrid TP x SP x CFG parallelism](https://github.com/sgl-project/sglang/pull/55840) | `fix/dit-cache-wan22-16npu` | 18.1min | 1 | multimodal-gen-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50706935943) |
| #50660035614<br>[#58831 [Feat] decision: Support PPLX-Decider v1.2 and v1.3 checkpoints](https://github.com/sgl-project/sglang/pull/58831) | `feat/pplx-decider-v12-v13` | 18.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50660035614) |
| #50732596914<br>[#56082 [Perf] [AMD] dsv4: Pass the V4.1 shared expert to aiter MegaMoEv2 fused routes](https://github.com/sgl-project/sglang/pull/56082) | `dsv41/aiter-megamoe-dep-routes` | 18.0min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50732596914) |
| #50732698709<br>[#56082 [Perf] [AMD] dsv4: Pass the V4.1 shared expert to aiter MegaMoEv2 fused routes](https://github.com/sgl-project/sglang/pull/56082) | `dsv41/aiter-megamoe-shared-in` | 17.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50732698709) |
| #50707913816<br>[#57155 [Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | `opt/mxfp4_w4a8` | 17.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50707913816) |
| #50732847724<br>[#59333 [Perf] pd-decode: Skip unused vision tower and VLM cache reservation on pure PD decode](https://github.com/sgl-project/sglang/pull/59333) | `JustinTong0323/pd-decode-skip-vit` | 17.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50732847724) |
| #50706272489<br>[#57984 [Feat] [MLU] sampling: Support native sampling and speculative verification](https://github.com/sgl-project/sglang/pull/57984) | `mlu-sampling` | 17.6min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50706272489) |
| #50735788374<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 17.5min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50735788374) |
| #50748152958<br>[#60044 [Feat] [Intel] GLM-5.3-Flash: [4/N] Add mHC CPU kernels](https://github.com/sgl-project/sglang/pull/60044) | `opt/glm5.3/mhc` | 17.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50748152958) |
| #50662361630<br>[#59662 [Perf] [NVIDIA] moe: Add SM100/SM103 JIT MXFP4 prefill MoE kernel behind SGLANG_USE_CUDA_MXFP4_PREFILL_MOE](https://github.com/sgl-project/sglang/pull/59662) | `dark/mxfp4-prefill-moe` | 17.2min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50662361630) |
| #50697815233<br>[#59855 [Fix] sessions: Bound retained multimodal feature payloads in StreamingSession](https://github.com/sgl-project/sglang/pull/59855) | `mick/session-release-mm-inputs` | 17.1min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50697815233) |
| #50646924357<br>[#46927 [Feat] clover: Add native serving and self-speculative decoding](https://github.com/sgl-project/sglang/pull/46927) | `feature/clover-support` | 16.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50646924357) |
| #50696576214<br>[#58559 [Perf] multimodal/cache: Serve resent DeepSeek-V4.1 screenshots from the preprocess cache](https://github.com/sgl-project/sglang/pull/58559) | `mick/mm-preprocess-cache-cua` | 16.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50696576214) |
| #50739948547<br>[#54815 [Fix] disaggregation: Deduplicate replicated DSA and DSA_TAIL mooncake transfers across heterogeneous attn_tp](https://github.com/sgl-project/sglang/pull/54815) | `pr-mooncake-dsa-dedup` | 16.2min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50739948547) |
| #50804969733<br>[#48923 [Feat] [NPU] moe: Support Arch35 W4A4 in native MegaMoE with 1M context](https://github.com/sgl-project/sglang/pull/48923) | `megamoe_a5_support` | 14.2min | 6 | extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0), extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50804969733) |
| #50731531425<br>[#59333 [Perf] pd-decode: Skip unused vision tower and VLM cache reservation on pure PD decode](https://github.com/sgl-project/sglang/pull/59333) | `JustinTong0323/pd-decode-skip-vit` | 11.9min | 5 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50731531425) |
| #50744312191<br>[#46927 [Feat] clover: Add native serving and self-speculative decoding](https://github.com/sgl-project/sglang/pull/46927) | `feature/clover-support` | 11.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50744312191) |
| #50716508568<br>[#51530 [Feat] HiCache: Support packing component pools into a single Mooncake key per page](https://github.com/sgl-project/sglang/pull/51530) | `packing_component_pools_l3` | 10.4min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50716508568) |
| #50827877492<br>[#42599 [Feat] [NPU] Indexer: Add support for MXFP4 quantization](https://github.com/sgl-project/sglang/pull/42599) | `b00920894_quant_li_mxfp4` | 9.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50827877492) |
| #50803090558<br>[#42599 [Feat] [NPU] Indexer: Add support for MXFP4 quantization](https://github.com/sgl-project/sglang/pull/42599) | `b00920894_quant_li_mxfp4` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50803090558) |

---


## [Run #50827877492](https://github.com/sgl-project/sglang/actions/runs/50827877492)
- **分支**: `b00920894_quant_li_mxfp4`
- **总耗时**: 9.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50827877492

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.3min | 代码错误 | test_npu_dsa_cache_layer_split.py 用例失败，退出码 1，其余 8 个 NPU 单测均通过。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868040150) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727525) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727611) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727655) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727684) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727698) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727725) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727729) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868727841) |

- **extra-a-test-npu**: 101 个用例中 8 个通过，仅 test_npu_dsa_cache_layer_split.py 失败（exit code 1，耗时 5s），日志未给出具体 Traceback，需查看该用例详细输出定位断言或异常。
  - 失败用例: npu_dsa_cache_layer_split.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868040150









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50827877492/job/156868047169) |


## [Run #50810623121](https://github.com/sgl-project/sglang/actions/runs/50810623121)
- **分支**: `12011`
- **总耗时**: 35.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50810623121

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 30.3min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810628434) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/RuntimeError 或退出码 5 的 errors 详情）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810628434

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808049270) |
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808049340) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808604720) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 19.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808604776) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 26.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808604824) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808604840) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808604866) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808604874) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808605066) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156808605244) |
| multimodal-gen-test-4-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810627440) |
| multimodal-gen-test-4-npu-a3 (0) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810627551) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810628352) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810628381) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810628518) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 22.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50810623121/job/156810628609) |


## [Run #50804969733](https://github.com/sgl-project/sglang/actions/runs/50804969733)
- **分支**: `megamoe_a5_support`
- **总耗时**: 14.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50804969733

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 12.1min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350213) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350276) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350290) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350304) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350326) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 2.2min | 环境问题 | 作业在测试阶段未产生任何测试日志，/tmp/test-logs/*.log 不存在，疑似 NPU 容器/runner 环境异常导致用例未真正执行。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350351) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350403) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350404) |
| multimodal-gen-test-4-npu-a3 (0) | 3.5min | 环境问题 | 日志中未出现测试用例执行或报错信息，作业在准备/清理阶段结束，疑似 runner 环境或作业调度异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791670237) |
| multimodal-gen-test-1-npu-a3 (0) | 4.9min | 其他 | 多模态生成测试失败，上传了 diffusion-failures 产物，但日志中未显示具体错误堆栈。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791670272) |
| multimodal-gen-test-4-npu-a3 (1) | 3.5min | 环境问题 | 日志中未出现测试失败的具体错误，仅显示未找到 diffusion-failures/ 目录，无法上传产物。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791670281) |
| multimodal-gen-test-1-npu-a3 (1) | 7.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791670538) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 7.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791671010) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 7.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791671012) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 7.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791671078) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 2.5min | 环境问题 | 作业未产生任何测试日志，测试脚本未实际执行即结束 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791671088) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 7.8min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791671569) |

- **extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行段与退出码，无法定位失败原因，需查看完整日志中 Traceback/RuntimeError。
  链接: https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350213





- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 日志中仅有 runner 初始化与清理，未见任何测试输出或 Traceback；上传 artifact 时提示 /tmp/test-logs/*.log 未找到，说明测试脚本未运行或提前退出，属环境/runner 问题，非用例收集失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156789350351



- **multimodal-gen-test-4-npu-a3 (0)**: 日志仅含 runner 初始化、action 下载、git 清理等步骤，无 unittest 输出或 Traceback；仅提示 diffusion-failures/ 无文件可上传，无法定位具体失败点，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791670237

- **multimodal-gen-test-1-npu-a3 (0)**: 作业在 NPU a3 上运行 multimodal-gen-test-1，最终上传了 diffusion-failures-npu-1-part0-1.zip（579 字节）并清理退出；日志被省略，未见 Traceback/RuntimeError，无法定位具体失败原因，需查看该 artifact 或完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791670272

- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，可见部分只有 Node 弃用警告和“No files were found with the provided path: diffusion-failures/”，没有 Traceback/RuntimeError 等真实错误，无法确认失败根因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791670281





- **extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0)**: 日志中仅见 runner 初始化与清理，未出现测试执行输出，且提示 /tmp/test-logs/*.log 未找到，说明测试阶段未运行或提前退出，属环境/调度问题，非用例失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156791671088


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156788797369) |
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804969733/job/156788797735) |


## [Run #50804907813](https://github.com/sgl-project/sglang/actions/runs/50804907813)
- **分支**: `fix/npu-first-replay-main-207005`
- **总耗时**: 30.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50804907813

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864228) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156792285073) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156792285218) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156792285239) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156792285253) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: npu_cudagraph_backend_capture.py, npu_cudagraph_backend_capture.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864228





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789416622) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789416713) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864187) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864223) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864320) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864347) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156789864348) |
| multimodal-gen-test-4-npu-a3 (1) | 12.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156792284376) |
| multimodal-gen-test-4-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156792284424) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50804907813/job/156792285193) |


## [Run #50803090558](https://github.com/sgl-project/sglang/actions/runs/50803090558)
- **分支**: `b00920894_quant_li_mxfp4`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50803090558

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.8min | 代码错误 | NPU 单元测试 test_npu_dsa_cache_layer_split.py 执行失败（exit code 1），101 个用例仅 8 个通过。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782449824) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782964843) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782964865) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782964924) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782964948) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782964949) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782964968) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782964989) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782965044) |

- **extra-a-test-npu**: 测试汇总显示 8/101 通过，仅 test_npu_dsa_cache_layer_split.py 失败（exit code 1，耗时 6s），其余 8 个 NPU 单测均通过；日志未给出具体 Traceback，需查看该用例详细输出定位断言或异常。
  - 失败用例: npu_dsa_cache_layer_split.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782449824









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50803090558/job/156782449760) |


## [Run #50763957885](https://github.com/sgl-project/sglang/actions/runs/50763957885)
- **分支**: `mlu-sampling`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50763957885

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.6min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657493) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试执行结果，无法确认失败原因，需查看完整日志或 selected-test-logs artifact。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657493

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650247840) |
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650247933) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657301) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657318) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657344) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657413) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50763957885/job/156650657431) |


## [Run #50760503421](https://github.com/sgl-project/sglang/actions/runs/50760503421)
- **分支**: `dsv41/aiter-megamoe-shared-in`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50760503421

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.1min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382862) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行阶段的 Traceback/RuntimeError 或退出码信息，无法定位失败原因，需查看完整日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382862

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156638932379) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156638932420) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382741) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382791) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382822) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382858) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760503421/job/156639382936) |


## [Run #50760243255](https://github.com/sgl-project/sglang/actions/runs/50760243255)
- **分支**: `dsv41/aiter-megamoe-dep-routes`
- **总耗时**: 19.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50760243255

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638499165) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156641194065) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638499165


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638020067) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638020186) |
| sgl-router-build-aarch64 / Build sgl-router | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638148713) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638499084) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638499092) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156638499182) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50760243255/job/156641193802) |


## [Run #50758934663](https://github.com/sgl-project/sglang/actions/runs/50758934663)
- **分支**: `feat/hicache-mamba-int8`
- **总耗时**: 21.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50758934663

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.4min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549006) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549006

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634105650) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634119778) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549063) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549075) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549083) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549169) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758934663/job/156634549179) |


## [Run #50758885907](https://github.com/sgl-project/sglang/actions/runs/50758885907)
- **分支**: `feat/flashinfer-bi-moe-bf16`
- **总耗时**: 20.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50758885907

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.7min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404474) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404474

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156633953128) |
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156633953132) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404420) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404480) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404484) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404495) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50758885907/job/156634404556) |


## [Run #50755522730](https://github.com/sgl-project/sglang/actions/runs/50755522730)
- **分支**: `ywj/upstream_pla`
- **总耗时**: 20.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50755522730

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.7min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156629200434) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略段可能含 Traceback/RuntimeError，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156629200434

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156628732767) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156628733035) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156629200407) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156629200457) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156629200464) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156629200476) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50755522730/job/156629200486) |


## [Run #50748982742](https://github.com/sgl-project/sglang/actions/runs/50748982742)
- **分支**: `feat/step35-fia-a3-main`
- **总耗时**: 31.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50748982742

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193425) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.9min | 环境问题 | 测试日志未生成，作业在运行测试前即结束，疑似 runner/容器环境异常。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193445) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193476) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193526) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156702359394) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156702359445) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156702359507) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156702359583) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156702359672) |


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中仅见 Node 弃用警告与“No files were found with the provided path: /tmp/test-logs/*.log”，无任何测试执行或 Traceback 输出，说明测试脚本未真正运行，属环境/runner 侧问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193445








### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156699630468) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156699660602) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193350) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 26.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193388) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193389) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156700193399) |
| multimodal-gen-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156702358793) |
| multimodal-gen-test-4-npu-a3 (0) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748982742/job/156702358810) |


## [Run #50748853451](https://github.com/sgl-project/sglang/actions/runs/50748853451)
- **分支**: `junlin/online-quant-capabilities`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50748853451

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.6min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814791427) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814791427

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814194180) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814194284) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814791343) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814791475) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814791490) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814791530) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748853451/job/156814791853) |


## [Run #50748152958](https://github.com/sgl-project/sglang/actions/runs/50748152958)
- **分支**: `opt/glm5.3/mhc`
- **总耗时**: 17.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50748152958

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.3min | 其他 | 日志被截断，未见真实错误，仅显示测试日志产物上传成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156599345177) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均正常；中间省略段应含实际失败信息（如退出码 5 对应的 setUpClass 报错），需查看完整日志或 selected-test-logs 产物。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156599345177

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156598916319) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156598918454) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156599345057) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156599345073) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156599345112) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156599345130) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50748152958/job/156599345134) |


## [Run #50744953118](https://github.com/sgl-project/sglang/actions/runs/50744953118)
- **分支**: `feature/clover-support`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50744953118

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.3min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597635390) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/RuntimeError 及退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597635390

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597161970) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597168622) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597635132) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597635179) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597635234) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597635235) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744953118/job/156597635264) |


## [Run #50744312191](https://github.com/sgl-project/sglang/actions/runs/50744312191)
- **分支**: `feature/clover-support`
- **总耗时**: 11.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50744312191

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156589097364) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156589097377) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156589097409) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156589097411) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156589097438) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156589097519) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156588683718) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50744312191/job/156588683804) |


## [Run #50742800260](https://github.com/sgl-project/sglang/actions/runs/50742800260)
- **分支**: `amd/glm5-pd-dsa-dcp-rocm`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50742800260

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595924514) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均成功；中间省略段可能含真实错误，需查看完整日志或退出码 5 对应的 Traceback。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595924514

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595531116) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595532640) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595924283) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595924291) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595924345) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595924379) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50742800260/job/156595924397) |


## [Run #50741586613](https://github.com/sgl-project/sglang/actions/runs/50741586613)
- **分支**: `opt/glm5.3/mhc`
- **总耗时**: 21.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50741586613

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.5min | 环境问题 | 日志被截断，未见具体错误，仅显示测试日志已上传并清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578403637) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，无 Traceback/RuntimeError；中间省略段可能含退出码 5 的 setUpClass 启动失败信息，需查看完整日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578403637

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578065988) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578076262) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578403587) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578403652) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578403677) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578403683) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50741586613/job/156578403686) |


## [Run #50740499216](https://github.com/sgl-project/sglang/actions/runs/50740499216)
- **分支**: `feat/megamoe_single`
- **总耗时**: 46.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50740499216

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.4min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636481) |
| multimodal-gen-test-4-npu-a3 (1) | 23.7min | 其他 | 作业日志被截断，未见真实错误，仅显示上传了 diffusion-failures 产物，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052427) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636481

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中段被省略，可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2.zip）和 post job cleanup，无 Traceback/RuntimeError/退出码信息，需查看完整日志确认失败点。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052427

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575240134) |
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575240164) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636215) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636247) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636275) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636310) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 28.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636320) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636324) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 20.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156575636345) |
| multimodal-gen-test-1-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052417) |
| multimodal-gen-test-1-npu-a3 (1) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052523) |
| multimodal-gen-test-4-npu-a3 (0) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577052562) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577053188) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 23.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577053223) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577053302) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577053309) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740499216/job/156577053340) |


## [Run #50740214824](https://github.com/sgl-project/sglang/actions/runs/50740214824)
- **分支**: `hisparse_kernel_opt`
- **总耗时**: 31.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50740214824

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.2min | 环境问题 | 日志被截断，未见真实错误，仅见 artifact 上传与清理成功，无法定位失败点。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156574063394) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段应含实际失败信息（如 setUpClass 启动 server 失败或退出码 5），需查看完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156574063394

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156573668573) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156573668584) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156574063184) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156574063200) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156574063238) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156574063250) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50740214824/job/156574063316) |


## [Run #50739970494](https://github.com/sgl-project/sglang/actions/runs/50739970494)
- **分支**: `pohanh/k31up-pd-decode-admit-cap`
- **总耗时**: 24.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50739970494

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.4min | 其他 | 日志被截断，未见真实错误，仅见 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239495) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.4min | 其他 | 日志被截断，未见真实错误信息，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239528) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.3min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239545) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.4min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239550) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；退出码 5 对应的 unittest errors/Traceback 位于省略的中间段，需查看完整日志确认是否为 setUpClass 阶段 server 启动失败。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239495

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段可能含 Traceback/退出码 5，需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239528

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，缺少测试执行与 Traceback/RuntimeError 等真实错误，无法定位失败原因，需查看被省略的中间日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239545

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略部分才含测试失败原因，无法据此判定。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239550

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156572891714) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156572891748) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239466) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739970494/job/156573239510) |


## [Run #50739965748](https://github.com/sgl-project/sglang/actions/runs/50739965748)
- **分支**: `pohanh/spf-small-class-age-caps`
- **总耗时**: 25.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50739965748

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279736) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279783) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279795) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均正常；中间省略段应含实际失败点，需完整日志确认（如退出码 5 对应的 setUpClass server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279736

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279783

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码信息，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279795

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156572900147) |
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156572900188) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279719) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279837) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739965748/job/156573279905) |


## [Run #50739948547](https://github.com/sgl-project/sglang/actions/runs/50739948547)
- **分支**: `pr-mooncake-dsa-dedup`
- **总耗时**: 16.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50739948547

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50739948547/job/156573627508) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50739948547/job/156573627549) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739948547/job/156573239327) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739948547/job/156573242875) |


## [Run #50739919182](https://github.com/sgl-project/sglang/actions/runs/50739919182)
- **分支**: `shreyasm/upstream-hicache-index-keys`
- **总耗时**: 24.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50739919182

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.6min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50739919182/job/156573505576) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；缺少测试执行与退出码 5 的 Traceback，无法定位具体失败原因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50739919182/job/156573505576

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739919182/job/156573176133) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739919182/job/156573176142) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739919182/job/156573505428) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739919182/job/156573505614) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50739919182/job/156573505651) |


## [Run #50738443642](https://github.com/sgl-project/sglang/actions/runs/50738443642)
- **分支**: `kevin/dflash-draft-tp-sync`
- **总耗时**: 42.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50738443642

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568437144) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568437144

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568104732) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568104745) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568437091) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568437133) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568437161) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568437193) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738443642/job/156568437239) |


## [Run #50738124447](https://github.com/sgl-project/sglang/actions/runs/50738124447)
- **分支**: `kevin/mamba-reclaim-host-copies`
- **总耗时**: 6.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50738124447

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567448346) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 4.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567448357) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567448369) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567448422) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567448429) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.7min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567448448) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567117194) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738124447/job/156567117206) |


## [Run #50738000249](https://github.com/sgl-project/sglang/actions/runs/50738000249)
- **分支**: `mick/mm-shm-budget-offloop`
- **总耗时**: 44.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50738000249

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.1min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156567028795) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅为 runner 初始化、artifact 上传与清理，无 Traceback/RuntimeError。退出码5表示 unittest 存在 errors，常见于 setUpClass 中 server 启动失败（如 host OOM、进程被 SIGKILL），需查看被省略的测试日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156567028795

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156566724898) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156566724902) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156567028717) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156567028770) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156567028783) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156567028829) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50738000249/job/156567028864) |


## [Run #50737989895](https://github.com/sgl-project/sglang/actions/runs/50737989895)
- **分支**: `mick/mm-preprocess-cache-cua`
- **总耗时**: 44.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50737989895

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | 其他 | 日志被截断，未见真实错误信息，仅显示测试日志产物上传成功与清理阶段。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156567069178) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的中间日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156567069178

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156566703936) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156566704024) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156567069167) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156567069173) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156567069179) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156567069180) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737989895/job/156567069212) |


## [Run #50737956007](https://github.com/sgl-project/sglang/actions/runs/50737956007)
- **分支**: `mick/ora-model-support`
- **总耗时**: 44.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50737956007

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | 其他 | 日志被截断，未见真实错误，仅见产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566981630) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、artifact 上传和 post-job 清理，退出码 5 对应的 unittest errors 及 Traceback 未出现在日志中，需查看完整日志或 selected-test-logs 产物确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566981630

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566582259) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566582269) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566981600) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566981604) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566981625) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566981643) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737956007/job/156566981645) |


## [Run #50737052423](https://github.com/sgl-project/sglang/actions/runs/50737052423)
- **分支**: `opt/glm5.3/silu_and_mul_clamp_cpu`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50737052423

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156564138648) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post job 清理，均成功；失败原因位于被省略的中间日志，需查看完整日志或 selected-test-logs artifact 确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156564138648

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156563769384) |
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156563769416) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156564138586) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156564138594) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156564138600) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156564138680) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50737052423/job/156564138714) |


## [Run #50735788374](https://github.com/sgl-project/sglang/actions/runs/50735788374)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 17.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50735788374

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156560304281) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156560304281

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156559893943) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156559893966) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156560304215) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156560304262) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156560304283) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156560304323) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735788374/job/156560304342) |


## [Run #50735472922](https://github.com/sgl-project/sglang/actions/runs/50735472922)
- **分支**: `dev/dlal/oot-megakernel-selection`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50735472922

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见真实失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156559265716) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError；需查看被省略的测试阶段日志确认退出码 5 的具体原因。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156559265716

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156558908126) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156558908172) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156559265629) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156559265630) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156559265697) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156559265710) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50735472922/job/156559265730) |


## [Run #50732847724](https://github.com/sgl-project/sglang/actions/runs/50732847724)
- **分支**: `JustinTong0323/pd-decode-skip-vit`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50732847724

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.4min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156551257183) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段确认失败点。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156551257183

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156550869643) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156550869699) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156551257086) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156551257095) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156551257104) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156551257111) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732847724/job/156551257143) |


## [Run #50732698709](https://github.com/sgl-project/sglang/actions/runs/50732698709)
- **分支**: `dsv41/aiter-megamoe-shared-in`
- **总耗时**: 17.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50732698709

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.1min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550858435) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段应含实际失败原因（如退出码 5 对应的 setUpClass server 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550858435

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550534984) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550535023) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550858338) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550858382) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550858423) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550858426) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732698709/job/156550858434) |


## [Run #50732596914](https://github.com/sgl-project/sglang/actions/runs/50732596914)
- **分支**: `dsv41/aiter-megamoe-dep-routes`
- **总耗时**: 18.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50732596914

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.3min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550368962) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为正常步骤（下载 action、上传 selected-test-logs artifact、post job cleanup），无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550368962

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550018694) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550036607) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550368878) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550368907) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550368909) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550368942) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50732596914/job/156550368977) |


## [Run #50731531425](https://github.com/sgl-project/sglang/actions/runs/50731531425)
- **分支**: `JustinTong0323/pd-decode-skip-vit`
- **总耗时**: 11.9min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50731531425

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.5min | 其他 | 日志被截断，未见真实错误，仅显示测试日志产物上传成功与清理，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910464) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910469) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.5min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见 artifact 上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910473) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.5min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910477) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910530) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，无 Traceback/RuntimeError/退出码信息；需查看被省略的中间日志（尤其 setUpClass 与 server 启动段）确认是否 host OOM 或 SIGKILL。
  链接: https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910464

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910469

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；缺少测试执行阶段的 Traceback/RuntimeError，无法定位退出码 5 的具体原因，需查看完整日志中 setUpClass 或 server 启动部分。
  链接: https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910473

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略部分才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  链接: https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910477

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才可能含 Traceback/退出码 5 等真实错误，需提供完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910530

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546545619) |
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546545630) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50731531425/job/156546910451) |


## [Run #50730811590](https://github.com/sgl-project/sglang/actions/runs/50730811590)
- **分支**: `UnlimitedOCR`
- **总耗时**: 40.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50730811590

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227814) |
| multimodal-gen-test-4-npu-a3 (1) | 23.2min | 其他 | 日志被截断，未包含实际失败的错误信息，仅见产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939238) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227814

- **multimodal-gen-test-4-npu-a3 (1)**: 可见日志只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2.zip）和 post job 清理，均成功；中间省略部分才含真实失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939238

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156667675573) |
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156667675685) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227511) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227536) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227692) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 18.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227709) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227720) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227732) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156668227789) |
| multimodal-gen-test-1-npu-a3 (0) | 17.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939243) |
| multimodal-gen-test-4-npu-a3 (0) | 29.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939248) |
| multimodal-gen-test-1-npu-a3 (1) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939285) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939722) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939797) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939893) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669939943) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50730811590/job/156669940101) |


## [Run #50729335968](https://github.com/sgl-project/sglang/actions/runs/50729335968)
- **分支**: `split50156/post-verify-graph-key-bound`
- **总耗时**: 36.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50729335968

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.7min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868432) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post job cleanup，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/RuntimeError 及退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868432

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539555352) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539566383) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868451) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868455) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868504) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868511) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729335968/job/156539868569) |


## [Run #50729241250](https://github.com/sgl-project/sglang/actions/runs/50729241250)
- **分支**: `pr-mooncake-dsa-dedup`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50729241250

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50729241250/job/156540012118) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50729241250/job/156540012129) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729241250/job/156539653668) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50729241250/job/156539683793) |


## [Run #50725756346](https://github.com/sgl-project/sglang/actions/runs/50725756346)
- **分支**: `codex/upstream-mxfp4-dsv41-17`
- **总耗时**: 19.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50725756346

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156549078400) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位根因，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156549078400

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156548756380) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156548756409) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156549078486) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156549078532) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156549078545) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156549078561) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50725756346/job/156549078609) |


## [Run #50724388237](https://github.com/sgl-project/sglang/actions/runs/50724388237)
- **分支**: `tlx-ops-gfx950-triton`
- **总耗时**: 20.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50724388237

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525345583) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码5/setUpClass 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525345583

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525011624) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525013067) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525345662) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525345666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525345674) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525345683) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724388237/job/156525345775) |


## [Run #50724017467](https://github.com/sgl-project/sglang/actions/runs/50724017467)
- **分支**: `mick/mm-shm-budget-offloop`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50724017467

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156523061310) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、下载 action、上传 selected-test-logs artifact 和 post job cleanup，均成功；中间省略段才含实际失败原因，无法判定。需提供完整日志（尤其退出码 5 前的 Traceback/RuntimeError）。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156523061310

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156522751332) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156522759418) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156523061247) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156523061255) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156523061301) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156523061314) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724017467/job/156523061339) |


## [Run #50724010889](https://github.com/sgl-project/sglang/actions/runs/50724010889)
- **分支**: `mick/mm-preprocess-cache-cua`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50724010889

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156523095722) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156523095722

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156522742947) |
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156522742999) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156523095684) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156523095694) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156523095733) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156523095755) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50724010889/job/156523095781) |


## [Run #50720937424](https://github.com/sgl-project/sglang/actions/runs/50720937424)
- **分支**: `mick/ora-model-support`
- **总耗时**: 26.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50720937424

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156513393473) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156513393473

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156512999503) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156512999517) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156513393467) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156513393502) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156513393516) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156513393531) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50720937424/job/156513393585) |


## [Run #50719420248](https://github.com/sgl-project/sglang/actions/runs/50719420248)
- **分支**: `opt/mxfp4_w4a8`
- **总耗时**: 42.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50719420248

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.7min | 其他 | 日志被截断，仅见产物上传与清理，未见真实失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470208) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | 其他 | 日志被截断，缺少实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470213) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，无法据此判定具体原因，需查看完整日志中 setUpClass/server 启动报错。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470208

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传与 post job 清理，均正常；中间省略部分未包含 Traceback/RuntimeError/退出码等失败证据，需查看完整日志或测试日志 artifact 才能判断。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470213

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508192316) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508192318) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470249) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470267) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470273) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50719420248/job/156508470309) |


## [Run #50718764023](https://github.com/sgl-project/sglang/actions/runs/50718764023)
- **分支**: `xg/dsv41flash/p2/rope`
- **总耗时**: 24.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50718764023

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515908843) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515908843

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515546528) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515546534) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515908854) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515908880) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515908895) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515908900) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50718764023/job/156515908917) |


## [Run #50717626781](https://github.com/sgl-project/sglang/actions/runs/50717626781)
- **分支**: `feature/clover-support`
- **总耗时**: 36.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50717626781

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502924001) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502924006) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，未见具体错误信息，仅显示测试日志产物上传成功与作业清理。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502924019) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502924022) |



- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分只有 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码等失败证据，无法定位根因，需查看被省略的中间日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502924019


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502584472) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502584515) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502923985) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50717626781/job/156502923993) |


## [Run #50716508568](https://github.com/sgl-project/sglang/actions/runs/50716508568)
- **分支**: `packing_component_pools_l3`
- **总耗时**: 10.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50716508568

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 8.3min | 其他 | 日志被截断，未见具体错误信息，仅显示测试日志已上传并正常清理。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50716508568/job/156499255567) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分均为 runner 初始化、action 下载、artifact 上传与 post job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据；需查看被省略的中间日志定位真实失败原因。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50716508568/job/156499255567

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716508568/job/156498978075) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716508568/job/156498978112) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716508568/job/156499255644) |


## [Run #50716065668](https://github.com/sgl-project/sglang/actions/runs/50716065668)
- **分支**: `page-unified-mamba`
- **总耗时**: 19.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50716065668

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497911055) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志为作业收尾阶段（artifact 上传、git 清理、orphan 进程清理），均成功；中间省略部分未包含 Traceback/RuntimeError，无法定位失败原因，需查看完整日志中退出码 5 对应的 unittest errors 详情。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497911055

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497598349) |
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497598407) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497911074) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497911095) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497911102) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497911107) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50716065668/job/156497911117) |


## [Run #50712907418](https://github.com/sgl-project/sglang/actions/runs/50712907418)
- **分支**: `mick/ora-model-support`
- **总耗时**: 19.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50712907418

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487910181) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487910181

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487494798) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487494830) |
| sgl-router-build-aarch64 / Build sgl-router | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487602844) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487910057) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487910104) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156487910216) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156489006833) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50712907418/job/156489006896) |


## [Run #50711831749](https://github.com/sgl-project/sglang/actions/runs/50711831749)
- **分支**: `opt/mxfp4_w4a8`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50711831749

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484356954) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post job 清理，均正常；失败原因位于省略的中间段，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应的 setUpClass 报错。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484356954

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484061247) |
| extra-a-test-npu | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484061291) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484356666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484356701) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484356705) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484356739) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50711831749/job/156484356741) |


## [Run #50710772345](https://github.com/sgl-project/sglang/actions/runs/50710772345)
- **分支**: `JustinTong0323/pd-decode-skip-vit`
- **总耗时**: 19.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50710772345

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.1min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156481033716) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，无 Traceback/RuntimeError/退出码 5 等失败证据，无法定位原因，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156481033716

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156480699880) |
| extra-a-test-npu | 4.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156480699924) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156481033631) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156481033657) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156481033667) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156481033699) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50710772345/job/156481033736) |


## [Run #50707913816](https://github.com/sgl-project/sglang/actions/runs/50707913816)
- **分支**: `opt/mxfp4_w4a8`
- **总耗时**: 17.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50707913816

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.1min | 环境问题 | 上传测试日志 artifact 时 GitHub API 请求超时，重试后成功，但作业最终失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156472081444) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 CreateArtifact 请求两次超时（Request timeout），重试后上传成功；失败源于 GitHub Actions 服务/网络超时，非用例本身错误。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156472081444

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156471785130) |
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156471785132) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156472081366) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156472081382) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156472081387) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156472081409) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50707913816/job/156472081441) |


## [Run #50706935943](https://github.com/sgl-project/sglang/actions/runs/50706935943)
- **分支**: `fix/dit-cache-wan22-16npu`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50706935943

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (1) | 16.9min | 其他 | 日志被截断，未见具体错误，仅显示上传了 diffusion-failures 失败产物，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780366947) |

- **multimodal-gen-test-4-npu-a3 (1)**: 可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-3.zip）和清理，缺少测试失败 Traceback/退出码，需查看完整日志中 setUpClass 或 server 启动报错。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780366947

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| multimodal-gen-test-4-npu-a3 (0) | 28.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780368788) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780368933) |
| multimodal-gen-test-1-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780369126) |
| multimodal-gen-test-1-npu-a3 (1) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706935943/job/156780369377) |


## [Run #50706272489](https://github.com/sgl-project/sglang/actions/runs/50706272489)
- **分支**: `mlu-sampling`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50706272489

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466873379) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段可能含真实错误（如退出码 5 对应的 setUpClass 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466873379

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466584552) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466584596) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466873216) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466873217) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466873229) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466873314) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50706272489/job/156466873351) |


## [Run #50704763694](https://github.com/sgl-project/sglang/actions/runs/50704763694)
- **分支**: `feat/megamoe_single`
- **总耗时**: 43.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50704763694

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020329) |
| multimodal-gen-test-4-npu-a3 (1) | 23.8min | 其他 | 作业日志被截断，未见明确失败错误，仅显示产物上传与清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268192) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 启动、下载 action、上传测试日志 artifact 及 post job 清理，均正常；中间省略段应含真实失败原因（如退出码 5 对应 setUpClass 中 server 启动失败），需查看完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020329

- **multimodal-gen-test-4-npu-a3 (1)**: 日志中段被省略，可见部分只有 runner 初始化、artifact 上传（diffusion-failures-npu-2-part1-2）和 post job cleanup，均正常结束，未出现 Traceback/RuntimeError 或退出码 5 的报错信息，无法定位具体失败原因，需查看完整日志。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268192

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156490649703) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156490649766) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020210) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020275) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 20.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020287) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020315) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020333) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 17.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020347) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156491020374) |
| multimodal-gen-test-4-npu-a3 (0) | 27.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268142) |
| multimodal-gen-test-1-npu-a3 (0) | 14.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268152) |
| multimodal-gen-test-1-npu-a3 (1) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268170) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268460) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268555) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 17.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268581) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268582) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50704763694/job/156492268596) |


## [Run #50697815233](https://github.com/sgl-project/sglang/actions/runs/50697815233)
- **分支**: `mick/session-release-mm-inputs`
- **总耗时**: 17.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50697815233

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.1min | 其他 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156440088486) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，未见 Traceback/RuntimeError/退出码 5 等错误，需查看被省略的中间测试日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156440088486

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156439773486) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156439773497) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156440088425) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156440088434) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156440088522) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156440088527) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50697815233/job/156440088535) |


## [Run #50696905876](https://github.com/sgl-project/sglang/actions/runs/50696905876)
- **分支**: `mick/ora-model-support`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50696905876

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156437155986) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156437155986

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156436866052) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156436879017) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156437155891) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156437155902) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156437155930) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156437156004) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696905876/job/156437156251) |


## [Run #50696576214](https://github.com/sgl-project/sglang/actions/runs/50696576214)
- **分支**: `mick/mm-preprocess-cache-cua`
- **总耗时**: 16.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50696576214

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.5min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156436066713) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156436066713

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156435803623) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156435803641) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156436066664) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156436066687) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156436066714) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156436066765) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50696576214/job/156436066779) |


## [Run #50688475477](https://github.com/sgl-project/sglang/actions/runs/50688475477)
- **分支**: `mick/session-release-mm-inputs`
- **总耗时**: 20.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50688475477

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410404581) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试阶段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410404581

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410135670) |
| extra-a-test-npu | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410135682) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410404486) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410404496) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410404511) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410404520) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50688475477/job/156410404543) |


## [Run #50687097278](https://github.com/sgl-project/sglang/actions/runs/50687097278)
- **分支**: `fix/glm45-eos-skipped-think`
- **总耗时**: 18.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50687097278

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156406032856) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156406032856

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156405751765) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156405751811) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156406032766) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156406032767) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156406032773) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156406032783) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50687097278/job/156406032813) |


## [Run #50685465537](https://github.com/sgl-project/sglang/actions/runs/50685465537)
- **分支**: `mick/ora-model-support`
- **总耗时**: 23.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50685465537

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.9min | 其他 | 日志被截断，未包含实际失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400969994) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均正常；中间省略段才含测试执行与报错，需提供完整日志（含 Traceback/RuntimeError 及退出码）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400969994

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400619353) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400624853) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400969995) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400970020) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 20.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400970038) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400970040) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685465537/job/156400970055) |


## [Run #50685211408](https://github.com/sgl-project/sglang/actions/runs/50685211408)
- **分支**: `codex/epd-embedding-schema`
- **总耗时**: 20.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50685211408

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.3min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156400073615) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；缺少测试阶段 Traceback/RuntimeError，无法定位失败原因，需查看被省略的中间日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156400073615

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156399794181) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156399794206) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156400073539) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156400073560) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156400073569) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156400073600) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50685211408/job/156400073630) |


## [Run #50674156140](https://github.com/sgl-project/sglang/actions/runs/50674156140)
- **分支**: `mick/ora-model-support`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50674156140

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.3min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156365252361) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均正常；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 的 setUpClass 报错。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156365252361

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156364946235) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156364946287) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156365252271) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156365252281) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156365252313) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156365252392) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50674156140/job/156365252393) |


## [Run #50673097954](https://github.com/sgl-project/sglang/actions/runs/50673097954)
- **分支**: `bbuf/cleanup-round12-1217`
- **总耗时**: 19.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50673097954

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156362230135) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，无 Traceback/RuntimeError/退出码 5 等失败证据，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156362230135

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156361620905) |
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156361620906) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156362230050) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156362230105) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156362230137) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156362230150) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50673097954/job/156362230198) |


## [Run #50672192912](https://github.com/sgl-project/sglang/actions/runs/50672192912)
- **分支**: `mick/session-release-mm-inputs`
- **总耗时**: 18.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50672192912

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.7min | 其他 | 日志被截断，未包含实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156359056485) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传与 post-job 清理，均正常；中间省略段才含测试执行与退出码 5 的 Traceback，需提供完整日志（尤其 setUpClass/server 启动报错）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156359056485

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156358744408) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156358756051) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156359056431) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156359056452) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156359056458) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156359056472) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50672192912/job/156359056491) |


## [Run #50668229202](https://github.com/sgl-project/sglang/actions/runs/50668229202)
- **分支**: `JustinTong0323/pd-decode-skip-vit`
- **总耗时**: 24.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50668229202

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346691678) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段含实际失败原因，需查看完整日志（如退出码 5 对应的 Traceback/RuntimeError）才能定位。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346691678

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346309455) |
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346309520) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346691592) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346691599) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346691611) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346691650) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50668229202/job/156346691710) |


## [Run #50662361630](https://github.com/sgl-project/sglang/actions/runs/50662361630)
- **分支**: `dark/mxfp4-prefill-moe`
- **总耗时**: 17.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50662361630

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156328309548) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需完整日志确认（退出码5多为 setUpClass 阶段 server 启动失败）。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156328309548

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156327996871) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156327996877) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156328309477) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156328309554) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156328309581) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156328309596) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50662361630/job/156328309641) |


## [Run #50661776653](https://github.com/sgl-project/sglang/actions/runs/50661776653)
- **分支**: `JustinTong0323/pd-decode-skip-vit`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50661776653

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326524298) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传及 post-job 清理，均成功；缺少测试执行段与退出码，无法定位失败原因，需查看完整日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326524298

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326175405) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326180021) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326524255) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326524318) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326524341) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326524342) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50661776653/job/156326524394) |


## [Run #50660092912](https://github.com/sgl-project/sglang/actions/runs/50660092912)
- **分支**: `mick/ora-model-support`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50660092912

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.2min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156321328372) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均正常；中间省略段应含实际失败点（如退出码 5 对应的 setUpClass server 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156321328372

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156320964680) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156320964710) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156321328373) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156321328389) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156321328412) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156321328442) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660092912/job/156321328462) |


## [Run #50660035614](https://github.com/sgl-project/sglang/actions/runs/50660035614)
- **分支**: `feat/pplx-decider-v12-v13`
- **总耗时**: 18.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50660035614

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156321070503) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156321070503

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156320754289) |
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156320754404) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156321070479) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156321070513) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156321070525) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156321070541) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50660035614/job/156321070549) |


## [Run #50658914470](https://github.com/sgl-project/sglang/actions/runs/50658914470)
- **分支**: `mick/mm-shm-budget-offloop`
- **总耗时**: 18.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50658914470

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.2min | 其他 | 日志被截断，仅见 artifact 上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317615334) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传和 post-job 清理，均成功；中间省略段可能含真实失败原因（如退出码5的 unittest errors），需查看完整日志或 selected-test-logs artifact 才能定位。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317615334

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317321974) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317322007) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317615328) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317615331) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317615347) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317615366) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658914470/job/156317615377) |


## [Run #50658284571](https://github.com/sgl-project/sglang/actions/runs/50658284571)
- **分支**: `mick/session-release-mm-inputs`
- **总耗时**: 19.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50658284571

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315628341) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs artifact 及 post job cleanup，均成功；中间省略段才含实际测试输出，无法定位退出码 5 的 Traceback，需查看完整日志。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315628341

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315302306) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315302355) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315628327) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315628330) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315628331) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315628356) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658284571/job/156315628375) |


## [Run #50658265079](https://github.com/sgl-project/sglang/actions/runs/50658265079)
- **分支**: `mick/vlm-prefwd-hotpath`
- **总耗时**: 20.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50658265079

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.2min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315564741) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分均为 runner 初始化、action 下载、artifact 上传成功及 post job 清理，无 Traceback/RuntimeError/退出码信息；需查看被省略的测试执行段（尤其 setUpClass 与退出码 5 附近）才能判断。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315564741

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315251792) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315251834) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315564666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315564687) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315564713) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315564748) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50658265079/job/156315564856) |


## [Run #50646924357](https://github.com/sgl-project/sglang/actions/runs/50646924357)
- **分支**: `feature/clover-support`
- **总耗时**: 16.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50646924357

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.2min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156321191015) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均成功；中间省略段可能含真实错误（如退出码5/setUpClass server 启动失败），需完整日志确认。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156321191015

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156320894467) |
| extra-a-test-npu | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156320894488) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156321191011) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156321191023) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156321191026) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156321191029) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646924357/job/156321191075) |


## [Run #50646434591](https://github.com/sgl-project/sglang/actions/runs/50646434591)
- **分支**: `bbuf/cleanup-round12-1217`
- **总耗时**: 20.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50646434591

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.6min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278795049) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应错误。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278795049

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278190317) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278190353) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278795029) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278795037) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278795039) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278795046) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50646434591/job/156278795065) |


## [Run #50475585248](https://github.com/sgl-project/sglang/actions/runs/50475585248)
- **分支**: `feat/step35-fia-a3-main`
- **总耗时**: 18.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50475585248

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583966345) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583966382) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583966393) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583966429) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583966457) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583966464) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156585296835) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156585296878) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156585296882) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156585296912) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156585296923) |












### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583533169) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156583541582) |
| multimodal-gen-test-4-npu-a3 (1) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156585296514) |
| multimodal-gen-test-4-npu-a3 (0) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50475585248/job/156585296575) |


## [Run #50462842645](https://github.com/sgl-project/sglang/actions/runs/50462842645)
- **分支**: `npu/kimi-k31-dcp`
- **总耗时**: 18.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50462842645

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50462842645/job/156509873145) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50462842645/job/156509873150) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50462842645/job/156509873188) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50462842645/job/156509873215) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50462842645/job/156509561824) |


---
*Auto-generated by ci_monitor.py*