# NPU CI 执行监控（2026-12-03）
**生成时间**: 2026-12-04 07:18
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-03 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 146

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 891 个 | 失败 89 个 | 成功 Job 平均耗时 8.7min
- **Run 执行情况**: 成功 131 个 | 失败 15 个 | 成功 Run 平均耗时 16.8min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 35.9min | #47012153627 | [job link](https://github.com/sgl-project/sglang/actions/runs/47012153627/job/143954150594) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 35.1min | #47012153627 | [job link](https://github.com/sgl-project/sglang/actions/runs/47012153627/job/143954151058) |
| multimodal-gen-test-4-npu-a3 (0) | 34.3min | #47117162068 | [job link](https://github.com/sgl-project/sglang/actions/runs/47117162068/job/144294732645) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 33.8min | #47022662692 | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583262) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 32.4min | #47117162068 | [job link](https://github.com/sgl-project/sglang/actions/runs/47117162068/job/144294733474) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 31.0min | #47099057351 | [job link](https://github.com/sgl-project/sglang/actions/runs/47099057351/job/144235262523) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 30.2min | #47022662692 | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583308) |
| extra-b-test-2-npu-a3 / run (1) | 30.0min | #47012153627 | [job link](https://github.com/sgl-project/sglang/actions/runs/47012153627/job/143937429063) |
| multimodal-gen-test-4-npu-a3 (0) | 28.6min | #47105147576 | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262278440) |
| extra-b-test-2-npu-a3 / run (1) | 28.5min | #46700004766 | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174443) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.6min | #47031100490 | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600512) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.6min | #47055563986 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985874) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 20.6min | #47055563986 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985885) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.4min | #47055563986 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640394) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.4min | #47055563986 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640397) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 16.4min | #47105147576 | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262280250) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.2min | #47121508751 | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352222) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.5min | #46700004766 | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582406) |
| multimodal-gen-test-4-npu-a3 (0) | 14.5min | #47093198625 | [job link](https://github.com/sgl-project/sglang/actions/runs/47093198625/job/144208093732) |
| multimodal-gen-test-4-npu-a3 (0) | 13.1min | #47070505108 | [job link](https://github.com/sgl-project/sglang/actions/runs/47070505108/job/144142019550) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 36 | 22 | 2 | 9 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583258)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582149) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 77 | 71 | 3 | 3 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885571)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274172)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376857) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 78 | 73 | 3 | 2 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885639)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274121)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376701) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 77 | 71 | 2 | 3 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885700)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274294) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 78 | 73 | 2 | 3 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885578)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092924) |
| multimodal-gen-test-4-npu-a3 (0) | 15 | 10 | 5 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609310)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47093198625/job/144208093732)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120404)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368678)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/47070505108/job/144142019550) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 13 | 8 | 2 | 3 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262279923)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600370) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 17 | 10 | 4 | 1 | 2 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253610539)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175369771)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600512)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582406) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 70 | 65 | 2 | 2 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092889)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274224) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 70 | 65 | 1 | 3 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274092) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 12 | 8 | 1 | 3 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092855) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 12 | 8 | 0 | 4 | 0 | - |
| multimodal-gen-test-4-npu-a3 (1) | 15 | 12 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609188)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120369)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368873) |
| multimodal-gen-test-1-npu-a3 (1) | 6 | 3 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609180)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120419)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368726) |
| multimodal-gen-test-1-npu-a3 (0) | 6 | 3 | 3 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609113)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120332)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368927) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 3 | 0 | 0 | 3 | 0 | - |
| extra-b-test-4-npu-a3 / run (1) | 15 | 13 | 1 | 1 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011106) |
| extra-a-test-npu | 144 | 143 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211062926) |
| extra-b-test-1-npu-a3 / run (1) | 15 | 14 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011110) |
| extra-b-test-1-npu-a3 / run (0) | 15 | 14 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011085) |
| extra-b-test-16-npu-a3 / run (0) | 5 | 4 | 0 | 1 | 0 | - |
| extra-b-test-4-npu-a3 / run (0) | 15 | 14 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011049) |
| extra-b-test-2-npu-a3 / run (0) | 16 | 15 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011027) |
| extra-b-test-2-npu-a3 / run (1) | 16 | 15 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011024) |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `minimax_h3_t2va_2npu` | 4 | 2 | 2 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47093198625/job/144208093732)<br>[multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47070505108/job/144142019550) |
| `npu_moonlight_16b_a3b_bf16_1p_gsm8k.py` | 4 | 2 | 2 | [extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600512)<br>[extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582406) |
| `npu_deepseek_v4_flash_w8a8_8p_gpqa.py` | 3 | 1 | 2 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583258)<br>[extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582149) |
| `npu_ascend_backend.py` | 14 | 13 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211062926) |
| `npu_hicache_mha.py` | 8 | 7 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376701) |
| `npu_pd_disaggregation.py` | 6 | 5 | 1 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376857) |
| `npu_qwen3_6_27b_1p_in1024x1024_30_out1024_50ms.py` | 2 | 1 | 1 | [extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262279923) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #47022662692<br>[#52991 [Fix] [NPU] kvcache: Match DeepSeek V4 pool budget to physical allocations](https://github.com/sgl-project/sglang/pull/52991) | `fix/npu-dsv4-pool-budget` | 60.0min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47022662692) |
| #46700004766<br>[#32602 [Feat] [NPU] quantization: :sparkles: Support online W4A4 MoE](https://github.com/sgl-project/sglang/pull/32602) | `junlin_qwen3.5_moe_w4a4` | 54.6min | 2 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3, extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/46700004766) |
| #47055563986<br>[#52991 [Fix] [NPU] kvcache: Match DeepSeek V4 pool budget to physical allocations](https://github.com/sgl-project/sglang/pull/52991) | `fix/npu-dsv4-pool-budget` | 48.8min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3, extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47055563986) |
| #47031100490<br>[#53727 [Perf] [NPU] moe: Fuse W8A8 and W4A8 GMM1, SwiGLU and quantization](https://github.com/sgl-project/sglang/pull/53727) | `codex/a3-w4a8-gmm-swiglu-quant` | 42.2min | 2 | extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3, extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47031100490) |
| #47085941912<br>[#50330 [CI] [NPU] diffusion: Install MindIE-SD and switch the MiniMax-H3 T2VA test to RainFusion](https://github.com/sgl-project/sglang/pull/50330) | `feat/mindiesd-ci-integration` | 36.8min | 7 | extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47085941912) |
| #47105147576<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 36.3min | 1 | extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47105147576) |
| #47093198625<br>[#53105 [Feat] [NPU] diffusion: Enable and optimize MiniMax-H3-Image on Ascend A3](https://github.com/sgl-project/sglang/pull/53105) | `npu/minimax-h3-image-adapter` | 33.3min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47093198625) |
| #47056244608<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 26.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47056244608) |
| #47083191969<br>[#50330 [CI] [NPU] diffusion: Install MindIE-SD and switch the MiniMax-H3 T2VA test to RainFusion](https://github.com/sgl-project/sglang/pull/50330) | `feat/mindiesd-ci-integration` | 24.8min | 10 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), multimodal-gen-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-1-npu-a3 (0), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47083191969) |
| #47011714515<br>[#54508 [Refactor] scheduler: Replace the enable_overlap switch with the facts its readers need](https://github.com/sgl-project/sglang/pull/54508) | `lsyin/sched-overlap-facts` | 21.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47011714515) |
| #47098939666<br>[#50330 [CI] [NPU] diffusion: Install MindIE-SD and switch the MiniMax-H3 T2VA test to RainFusion](https://github.com/sgl-project/sglang/pull/50330) | `feat/mindiesd-ci-integration` | 18.6min | 9 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0), multimodal-gen-test-1-npu-a3 (0), multimodal-gen-test-1-npu-a3 (1), multimodal-gen-test-4-npu-a3 (1), multimodal-gen-test-4-npu-a3 (0), extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47098939666) |
| #47070505108<br>[#53105 [Feat] [NPU] diffusion: Enable and optimize MiniMax-H3-Image on Ascend A3](https://github.com/sgl-project/sglang/pull/53105) | `npu/minimax-h3-image-adapter` | 18.5min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47070505108) |
| #47121508751 | `feat/amazon-ergo-wave1-core` | 18.3min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/47121508751) |
| #47043928227<br>[#51742 [Fix] disaggregation: Refuse a PD peer with another metadata buffer layout](https://github.com/sgl-project/sglang/pull/51742) | `jiajun/pd-aux-layout-check` | 16.4min | 2 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47043928227) |
| #47028275245<br>[#46943 [Feat] KVShard: Support KV Sharding with Mooncake storage](https://github.com/sgl-project/sglang/pull/46943) | `codex/kvshard-mooncake-storage` | 6.6min | 6 | extra-b-test-2-npu-a3 / run (1), extra-b-test-2-npu-a3 / run (0), extra-b-test-4-npu-a3 / run (0), extra-b-test-1-npu-a3 / run (0), extra-b-test-4-npu-a3 / run (1), extra-b-test-1-npu-a3 / run (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/47028275245) |

---


## [Run #47121508751](https://github.com/sgl-project/sglang/actions/runs/47121508751)
- **分支**: `feat/amazon-ergo-wave1-core`
- **总耗时**: 18.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47121508751

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.2min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352222) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看上传的测试日志artifact确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352222

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144306793050) |
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144306793289) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352042) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352096) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352110) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352129) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47121508751/job/144307352130) |


## [Run #47105147576](https://github.com/sgl-project/sglang/actions/runs/47105147576)
- **分支**: `UnlimitedOCR`
- **总耗时**: 36.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47105147576

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260173795) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260173811) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260173953) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 8.8min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262279923) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 16.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262280250) |




- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_qwen3_6_27b_1p_in1024x1024_30_out1024_50ms.py, npu_qwen3_6_27b_1p_in1024x1024_30_out1024_50ms.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262279923


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144259724831) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144259739372) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 21.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260173800) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 27.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260173804) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260173844) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260173881) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144260174583) |
| multimodal-gen-test-4-npu-a3 (0) | 28.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262278440) |
| multimodal-gen-test-1-npu-a3 (1) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262278644) |
| multimodal-gen-test-4-npu-a3 (1) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262278693) |
| multimodal-gen-test-1-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262278914) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 26.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262280040) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 14.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47105147576/job/144262280155) |


## [Run #47098939666](https://github.com/sgl-project/sglang/actions/runs/47098939666)
- **分支**: `feat/mindiesd-ci-integration`
- **总耗时**: 18.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47098939666

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 2.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885471) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885513) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.5min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，疑似 setUpClass 阶段 server 启动失败导致用例 error。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885571) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.8min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885578) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885628) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.8min | 环境问题 | 测试日志文件未生成，测试未实际执行或提前失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885639) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885673) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.6min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885700) |
| multimodal-gen-test-1-npu-a3 (0) | 2.5min | 环境问题 | 作业在测试阶段失败，未生成 diffusion-failures 目录，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609113) |
| multimodal-gen-test-1-npu-a3 (1) | 2.7min | 环境问题 | 作业在测试执行阶段失败，日志中未见具体 Traceback，仅显示未找到 diffusion-failures/ 目录，无法上传产物。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609180) |
| multimodal-gen-test-4-npu-a3 (1) | 2.3min | 环境问题 | diffusion-failures 目录不存在，测试产物未生成，疑似用例执行失败或未产出结果 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609188) |
| multimodal-gen-test-4-npu-a3 (0) | 2.8min | 环境问题 | 作业日志中未见测试用例执行，仅显示未找到 diffusion-failures/ 目录，无实际错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609310) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253610256) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253610324) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 2.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253610413) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253610430) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 2.6min | 环境问题 | 测试日志未生成，用例脚本异常退出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253610539) |



- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试未正常执行或提前退出；结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM/进程被 SIGKILL），属环境问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885571

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示未找到/tmp/test-logs/*.log，无artifacts上传；结合退出码5，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），导致unittest出现errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885578


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示未找到 /tmp/test-logs/*.log，无任何测试输出或 Traceback，说明测试脚本未产生日志即退出，可能为容器/环境初始化异常或测试进程被提前终止，需查看被省略的中间日志确认退出码与真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885639


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无测试产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250885700

- **multimodal-gen-test-1-npu-a3 (0)**: 日志中 upload-artifact 提示未找到 diffusion-failures/ 路径，说明测试未正常产出失败用例文件；结合退出码 5 的常见原因，可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），但日志省略了关键 Traceback，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609113

- **multimodal-gen-test-1-npu-a3 (1)**: 日志被省略，缺少真实错误信息；仅见 upload-artifact 提示未找到 diffusion-failures/ 路径，无 Traceback/RuntimeError。结合退出码 5 推测可能为 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL），但日志未直接体现，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609180

- **multimodal-gen-test-4-npu-a3 (1)**: 日志显示上传 artifact 时提示 No files were found with the provided path: diffusion-failures/，说明测试未生成失败产物目录，可能用例未正常执行或提前退出；日志中未见具体 Traceback，需查看省略部分确认退出码与真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609188

- **multimodal-gen-test-4-npu-a3 (0)**: 日志仅包含 runner 初始化、action 下载和清理过程，未出现测试执行或 Traceback/RuntimeError。upload-artifact 提示未找到 diffusion-failures/ 路径，说明测试可能未产生失败产物或未真正运行，需查看被省略的中间日志确认退出码 5 的具体错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253609310





- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志中 /tmp/test-logs/*.log 未找到，无 artifact 上传，说明测试脚本未正常产出日志；结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看被省略的中间日志确认 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144253610539

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250498685) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47098939666/job/144250498733) |


## [Run #47093198625](https://github.com/sgl-project/sglang/actions/runs/47093198625)
- **分支**: `npu/minimax-h3-image-adapter`
- **总耗时**: 33.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47093198625

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 14.5min | 环境问题 | 多模态生成测试失败，失败产物已上传，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47093198625/job/144208093732) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中段被省略，仅见退出后上传 diffusion-failures-npu-2-part0-2.zip 产物，未见具体 Traceback。按退出码 5 推断为 unittest errors，最常见于 setUpClass 中 sglang server 启动失败（host OOM 或进程被 SIGKILL），需查看省略段确认。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/47093198625/job/144208093732

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47093198625/job/144207637805) |
| multimodal-gen-test-4-npu-a3 (1) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47093198625/job/144208094749) |


## [Run #47085941912](https://github.com/sgl-project/sglang/actions/runs/47085941912)
- **分支**: `feat/mindiesd-ci-integration`
- **总耗时**: 36.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47085941912

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092825) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 2.8min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092855) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.6min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092889) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092918) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 2.8min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092924) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092957) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205093044) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205093050) |
| multimodal-gen-test-1-npu-a3 (0) | 2.5min | 环境问题 | 作业未执行实际测试，diffusion-failures 目录不存在导致产物上传为空，日志中无测试错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120332) |
| multimodal-gen-test-4-npu-a3 (1) | 2.5min | 环境问题 | 作业在测试执行阶段失败，日志中未见具体 Traceback，仅显示产物目录 diffusion-failures/ 不存在，疑似 setUpClass 阶段 server 启动失败导致用例 error。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120369) |
| multimodal-gen-test-4-npu-a3 (0) | 2.5min | 环境问题 | 作业在测试阶段失败，且未生成 diffusion-failures 目录，疑似 sglang server 启动失败导致用例 error。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120404) |
| multimodal-gen-test-1-npu-a3 (1) | 2.5min | 环境问题 | 日志中未见测试执行错误，仅显示未找到 diffusion-failures/ 目录导致无产物上传，作业失败原因不明确。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120419) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208121839) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208121907) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208121927) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208121935) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208122024) |


- **extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未正常执行或提前退出，未产生日志。结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看更早的 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092855

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM、进程被 SIGKILL），但日志中未捕获具体 Traceback，需查看更早的省略部分确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092889


- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明用例脚本未正常执行或提前退出；结合退出码 5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看更早日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144205092924




- **multimodal-gen-test-1-npu-a3 (0)**: 日志仅显示 runner 初始化、action 下载和清理过程，未出现测试执行或 Traceback；upload-artifact 提示未找到 diffusion-failures/ 文件。失败原因可能是测试脚本未产出结果或 setUpClass 阶段 server 启动失败，需查看省略的中间日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120332

- **multimodal-gen-test-4-npu-a3 (1)**: 日志被截断，缺少真实错误信息；退出码 5 提示 unittest 存在 errors，常见于 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL）。上传产物路径 diffusion-failures/ 无文件，说明测试未正常产出失败记录。
  链接: https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120369

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中段被省略，仅见上传产物时提示 diffusion-failures/ 不存在，说明测试脚本未产出失败用例文件；结合退出码 5 的约定，最可能是 setUpClass 阶段 server 启动失败（如 OOM/SIGKILL），需查看省略段 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120404

- **multimodal-gen-test-1-npu-a3 (1)**: 日志被截断，可见部分仅有 Node 弃用警告和 'No files were found with the provided path: diffusion-failures/'，未出现 Traceback 或退出码 5 等真实错误，无法确认具体失败原因，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144208120419






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144204717938) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47085941912/job/144204718017) |


## [Run #47083191969](https://github.com/sgl-project/sglang/actions/runs/47083191969)
- **分支**: `feat/mindiesd-ci-integration`
- **总耗时**: 24.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47083191969

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274084) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.6min | 环境问题 | 测试日志文件未生成，用例脚本未产出 /tmp/test-logs/*.log，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274092) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 2.4min | 环境问题 | 测试日志文件未生成，用例脚本未产出结果，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274121) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274122) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 2.5min | 环境问题 | 测试日志文件未生成，用例脚本退出码5，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274172) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 2.6min | 环境问题 | 测试日志文件未生成，疑似 sglang server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274224) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274254) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 2.3min | 环境问题 | 测试日志文件未生成，用例脚本无输出，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274294) |
| multimodal-gen-test-4-npu-a3 (0) | 2.7min | 环境问题 | 作业日志中未见测试执行错误，仅显示未找到 diffusion-failures/ 目录导致无产物上传，作业本身未报失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368678) |
| multimodal-gen-test-1-npu-a3 (1) | 2.5min | 环境问题 | diffusion 测试失败且未生成 diffusion-failures 目录，疑似 setUpClass 阶段 server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368726) |
| multimodal-gen-test-4-npu-a3 (1) | 2.7min | 环境问题 | 测试脚本退出码5，setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368873) |
| multimodal-gen-test-1-npu-a3 (0) | 2.6min | 环境问题 | 日志中未见测试用例实际执行，仅显示未找到 diffusion-failures/ 目录，作业失败原因不明确 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368927) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175369563) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175369582) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175369614) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175369718) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 2.6min | 环境问题 | 测试日志文件未生成，用例脚本异常退出，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175369771) |


- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志显示 'No files were found with the provided path: /tmp/test-logs/*.log'，说明测试脚本未正常执行或提前退出，未产生日志。结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL），导致用例报错且无日志输出。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274092

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出，说明用例脚本未正常执行或提前退出；结合退出码 5，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看完整日志中的 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274121


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传；结合退出码5，最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致 unittest errors。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274172

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无产物上传；结合退出码 5 常见于 setUpClass 阶段 server 启动失败（如 host OOM 或进程被 SIGKILL），但日志中未见具体 Traceback，需查看被省略的中间段确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274224


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 日志显示 /tmp/test-logs/*.log 未找到，无任何测试输出或 Traceback，说明用例脚本未正常产出日志，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），导致退出码 5。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144173274294

- **multimodal-gen-test-4-npu-a3 (0)**: 日志仅含 Node 弃用警告和 upload-artifact 提示“No files were found with the provided path: diffusion-failures/”，无 Traceback/RuntimeError，无法确认用例失败；需查看被省略的中间日志或退出码 5 对应的 setUpClass 报错。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368678

- **multimodal-gen-test-1-npu-a3 (1)**: 日志显示 upload-artifact 找不到 diffusion-failures/ 路径，说明测试用例未正常产出失败产物；结合退出码 5（unittest errors），最可能是 setUpClass 中 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看中间省略的 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368726

- **multimodal-gen-test-4-npu-a3 (1)**: 日志显示diffusion-failures目录无文件，未上传artifact；退出码5表明unittest存在errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），属环境/资源问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368873

- **multimodal-gen-test-1-npu-a3 (0)**: 日志被截断，可见部分只有 runner 初始化、action 下载和清理阶段，未出现 Traceback 或 RuntimeError。仅提示 'No files were found with the provided path: diffusion-failures/'，说明测试产物目录不存在，可能测试未运行或提前失败，需查看完整日志确认退出码 5 对应的 setUpClass 错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175368927





- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志显示 /tmp/test-logs/*.log 未找到，无 artifact 上传，说明测试脚本未正常产出日志；结合退出码 5 的常见原因，可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看真实 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144175369771

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144172854702) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47083191969/job/144172884265) |


## [Run #47070505108](https://github.com/sgl-project/sglang/actions/runs/47070505108)
- **分支**: `npu/minimax-h3-image-adapter`
- **总耗时**: 18.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47070505108

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| multimodal-gen-test-4-npu-a3 (0) | 13.1min | 环境问题 | 多模态生成测试失败，上传了 diffusion-failures 产物，疑似 server 启动失败导致用例报错 | [job link](https://github.com/sgl-project/sglang/actions/runs/47070505108/job/144142019550) |

- **multimodal-gen-test-4-npu-a3 (0)**: 日志中上传了 diffusion-failures-npu-2-part0-3.zip 失败产物，说明测试用例执行失败；结合退出码 5 的常见原因，可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需查看产物中的 Traceback 确认。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/47070505108/job/144142019550

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47070505108/job/144141582301) |
| multimodal-gen-test-4-npu-a3 (1) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47070505108/job/144142019490) |


## [Run #47056244608](https://github.com/sgl-project/sglang/actions/runs/47056244608)
- **分支**: `UnlimitedOCR`
- **总耗时**: 26.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47056244608

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.3min | 代码错误 | test_npu_ascend_backend.py 用例执行失败（exit code 1），其余 NPU 用例均通过 | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211062926) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211473843) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211473894) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211473934) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211473941) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211474008) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211474010) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211474020) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211474305) |

- **extra-a-test-npu**: TIMINGS 显示仅 test/registered/unit/npu/attention/test_npu_ascend_backend.py 失败（passed:false），进程最终以 255 退出。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（如 setUpClass 中 server 启动失败或断言错误）。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211062926









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47056244608/job/144211074749) |


## [Run #47055563986](https://github.com/sgl-project/sglang/actions/runs/47055563986)
- **分支**: `fix/npu-dsv4-pool-budget`
- **总耗时**: 48.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47055563986

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 20.4min | 环境问题 | 测试脚本退出码5，unittest存在errors，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640394) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 20.4min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640397) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 20.6min | 环境问题 | 下载 actions/checkout 时 GitHub 返回 503，重试后作业仍失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985874) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 20.6min | 环境问题 | 精度测试作业失败，日志末尾仅显示清理与上传产物，未直接暴露错误，需查看上传的测试日志确认。 | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985885) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志末尾仅显示artifact上传成功和清理，未直接展示Traceback；退出码5表明unittest有errors，最常见为setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看上传的测试日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640394

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640397

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 日志显示下载 actions/checkout@v4 时 codeload.github.com 返回 503 Service Unavailable，触发退避重试；结合退出码 5，推测 setUpClass 阶段 server 启动失败，属环境/网络问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985874

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志被截断，可见部分为 runner 初始化、artifact 上传和 post job 清理，无 Traceback。结合退出码 5 提示，最可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM 或进程被 SIGKILL），需下载 selected-test-logs artifact 查看真实错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985885

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079351347) |
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079351509) |
| sgl-router-build-aarch64 / Build sgl-router | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079461913) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640322) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640366) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640393) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144079640417) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081607077) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 16.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081607180) |
| multimodal-gen-test-4-npu-a3 (0) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985337) |
| multimodal-gen-test-4-npu-a3 (1) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985359) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 21.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985758) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 18.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47055563986/job/144081985812) |


## [Run #47043928227](https://github.com/sgl-project/sglang/actions/runs/47043928227)
- **分支**: `jiajun/pd-aux-layout-check`
- **总耗时**: 16.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47043928227

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376701) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.9min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376857) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_hicache_mha.py, npu_hicache_mha.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376701

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376857

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039063814) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039063837) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376712) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039376842) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039377139) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47043928227/job/144039377323) |


## [Run #47031100490](https://github.com/sgl-project/sglang/actions/runs/47031100490)
- **分支**: `codex/a3-w4a8-gmm-swiglu-quant`
- **总耗时**: 42.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47031100490

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-16-npu-a3 / run (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447523) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 | 1.6min | 环境问题 | git fetch 从内部 CDN 拉取仓库时 chunked-encoding 解析失败，重试三次均失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600370) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 34.6min | 环境问题 | 精度测试作业失败，日志末尾仅显示产物上传成功，未包含真实错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600512) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600625) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600632) |


- **extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3**: checkout 阶段 git fetch 访问 git-cdn-service 报 'Illegal or missing hexadecimal sequence in chunked-encoding'，重试3次仍失败，退出码128，属内部 git 代理/CDN 服务异常，非代码或性能问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600370

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志被截断，仅见 artifact 上传与清理，无 Traceback。按退出码 5 推断为 unittest errors，常见于 setUpClass 中 sglang server 启动失败（如 host OOM、进程被 SIGKILL），需查看完整日志确认。
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143998600512



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996139570) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996139584) |
| extra-b-test-8-npu-a3 / run (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447439) |
| extra-b-test-1-npu-a3 / run (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447495) |
| extra-b-test-1-npu-a3 / run (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447498) |
| extra-b-test-4-npu-a3 / run (0) | 14.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447562) |
| extra-b-test-2-npu-a3 / run (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447571) |
| extra-b-test-2-npu-a3 / run (1) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447574) |
| extra-b-test-4-npu-a3 / run (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47031100490/job/143996447621) |


## [Run #47028275245](https://github.com/sgl-project/sglang/actions/runs/47028275245)
- **分支**: `codex/kvshard-mooncake-storage`
- **总耗时**: 6.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47028275245

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / run (1) | 1.9min | 环境问题 | git 从内部 CDN 拉取代码时 chunked-encoding 解析失败，checkout 步骤重试后仍失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011024) |
| extra-b-test-2-npu-a3 / run (0) | 1.7min | 环境问题 | git 从内部 CDN 拉取代码时 chunked-encoding 解析失败，导致 checkout 失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011027) |
| extra-b-test-4-npu-a3 / run (0) | 1.7min | 环境问题 | git 从内部 CDN 拉取代码时 chunked-encoding 解析失败，导致 checkout 失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011049) |
| extra-b-test-1-npu-a3 / run (0) | 1.5min | 环境问题 | 自托管 runner 的 git 代理/CDN 服务返回非法 chunked-encoding，导致 checkout 失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011085) |
| extra-b-test-4-npu-a3 / run (1) | 1.7min | 环境问题 | git 从内部 CDN 拉取代码时 chunked-encoding 解析失败，导致 checkout 失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011106) |
| extra-b-test-1-npu-a3 / run (1) | 1.5min | 环境问题 | git 从内部 CDN 拉取代码时 chunked-encoding 解析失败，导致 checkout 失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011110) |

- **extra-b-test-2-npu-a3 / run (1)**: git fetch 访问 git-cdn-service 报 'Illegal or missing hexadecimal sequence in chunked-encoding'，重试三次均失败，退出码 128，导致 checkout 失败、作业中止，属基础设施/网络代理问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011024

- **extra-b-test-2-npu-a3 / run (0)**: git fetch 访问 git-cdn-service 报 'Illegal or missing hexadecimal sequence in chunked-encoding'，重试三次均失败，exit code 128，属内部 git 代理/CDN 服务异常，非代码问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011027

- **extra-b-test-4-npu-a3 / run (0)**: git fetch 访问 git-cdn-service 时反复报 'Illegal or missing hexadecimal sequence in chunked-encoding'，重试后仍失败，exit code 128，属内部 git 代理/CDN 服务异常，非代码或测试问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011049

- **extra-b-test-1-npu-a3 / run (0)**: git fetch 访问 git-cdn-service 时反复报 'Illegal or missing hexadecimal sequence in chunked-encoding'，exit code 128，checkout 步骤失败，属基础设施/代理环境问题，非代码或性能问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011085

- **extra-b-test-4-npu-a3 / run (1)**: git fetch 访问 git-cdn-service 时反复报 'Illegal or missing hexadecimal sequence in chunked-encoding'，重试3次后 exit 128，checkout 步骤失败，作业在拉取代码阶段即终止，未进入测试。
  链接: https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011106

- **extra-b-test-1-npu-a3 / run (1)**: git fetch 访问 git-cdn-service 时反复报 'Illegal or missing hexadecimal sequence in chunked-encoding'，退出码 128，重试后仍失败，属内部 git 代理/CDN 服务异常，非代码或性能问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143987011110

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143986704700) |
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47028275245/job/143986704783) |


## [Run #47022662692](https://github.com/sgl-project/sglang/actions/runs/47022662692)
- **分支**: `fix/npu-dsv4-pool-budget`
- **总耗时**: 60.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47022662692

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 8.1min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583258) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583258

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969648775) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969655097) |
| extra-b-test-16-npu-a3 / run (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915317) |
| extra-b-test-4-npu-a3 / run (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915353) |
| extra-b-test-2-npu-a3 / run (1) | 20.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915382) |
| extra-b-test-4-npu-a3 / run (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915385) |
| extra-b-test-1-npu-a3 / run (0) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915408) |
| extra-b-test-8-npu-a3 / run (0) | 9.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915415) |
| extra-b-test-2-npu-a3 / run (0) | 24.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915520) |
| extra-b-test-1-npu-a3 / run (1) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143969915574) |
| multimodal-gen-test-4-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143971373547) |
| multimodal-gen-test-4-npu-a3 (0) | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143971373570) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 33.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583262) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 30.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47022662692/job/143980583308) |


## [Run #47011714515](https://github.com/sgl-project/sglang/actions/runs/47011714515)
- **分支**: `lsyin/sched-overlap-facts`
- **总耗时**: 21.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47011714515

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / run (1) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931607125) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931203234) |
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931203331) |
| extra-b-test-4-npu-a3 / run (0) | 19.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931607111) |
| extra-b-test-1-npu-a3 / run (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931607161) |
| extra-b-test-1-npu-a3 / run (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931607170) |
| extra-b-test-2-npu-a3 / run (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931607231) |
| extra-b-test-2-npu-a3 / run (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011714515/job/143931607508) |


## [Run #47011194086](https://github.com/sgl-project/sglang/actions/runs/47011194086)
- **分支**: `npu/debug-coverage-print`
- **总耗时**: 28.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/47011194086

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 0.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143962775515) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143962775592) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 0.9min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143962775653) |




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143950663521) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143950663586) |
| extra-b-test-16-npu-a3 / run (0) | 17.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009533) |
| extra-b-test-8-npu-a3 / run (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009624) |
| extra-b-test-2-npu-a3 / run (1) | 20.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009666) |
| extra-b-test-1-npu-a3 / run (0) | 17.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009678) |
| extra-b-test-1-npu-a3 / run (1) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009709) |
| extra-b-test-4-npu-a3 / run (0) | 18.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009729) |
| extra-b-test-4-npu-a3 / run (1) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009749) |
| extra-b-test-2-npu-a3 / run (0) | 25.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143951009813) |
| multimodal-gen-test-4-npu-a3 (0) | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143953308094) |
| multimodal-gen-test-4-npu-a3 (1) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/47011194086/job/143953308198) |


## [Run #46700004766](https://github.com/sgl-project/sglang/actions/runs/46700004766)
- **分支**: `junlin_qwen3.5_moe_w4a4`
- **总耗时**: 54.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/46700004766

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 7.5min | 环境问题 | sglang server 进程被 SIGKILL(-9)，通常为 host OOM 所致 | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582149) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 15.5min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582406) |

- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3**: 测试框架/fixture 检测到 server 进程异常终止（rc=-9，用例表现为 exit code 137），用例未真正执行即失败，属于环境/资源问题而非精度回归
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582149

- **extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_moonlight_16b_a3b_bf16_1p_gsm8k.py, npu_moonlight_16b_a3b_bf16_1p_gsm8k.py
  链接: https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582406

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143846511639) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143846512054) |
| multimodal-gen-test-1-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174119) |
| multimodal-gen-test-1-npu-a3 (1) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174120) |
| multimodal-gen-test-4-npu-a3 (0) | 26.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174202) |
| multimodal-gen-test-4-npu-a3 (1) | 19.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174383) |
| extra-b-test-4-npu-a3 / run (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174405) |
| extra-b-test-1-npu-a3 / run (1) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174442) |
| extra-b-test-2-npu-a3 / run (1) | 28.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174443) |
| extra-b-test-4-npu-a3 / run (1) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174454) |
| extra-b-test-8-npu-a3 / run (0) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174485) |
| extra-b-test-2-npu-a3 / run (0) | 24.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174494) |
| extra-b-test-16-npu-a3 / run (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174593) |
| extra-b-test-1-npu-a3 / run (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143849174877) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582298) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 | 19.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/46700004766/job/143865582325) |


---
*Auto-generated by ci_monitor.py*