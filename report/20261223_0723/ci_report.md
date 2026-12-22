# NPU CI 执行监控（2026-12-22）
**生成时间**: 2026-12-23 07:23
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-22 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 247

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 1733 个 | 失败 214 个 | 成功 Job 平均耗时 10.9min
- **Run 执行情况**: 成功 204 个 | 失败 43 个 | 成功 Run 平均耗时 22.1min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 45.0min | #50851821241 | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954282739) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 43.2min | #50989730841 | [job link](https://github.com/sgl-project/sglang/actions/runs/50989730841/job/157420003030) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 42.5min | #50998129878 | [job link](https://github.com/sgl-project/sglang/actions/runs/50998129878/job/157448752978) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 37.3min | #50989668211 | [job link](https://github.com/sgl-project/sglang/actions/runs/50989668211/job/157418682829) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.8min | #50950454004 | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478509) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.0min | #51017468786 | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112615) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.6min | #51039783867 | [job link](https://github.com/sgl-project/sglang/actions/runs/51039783867/job/157629836542) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.5min | #50991584099 | [job link](https://github.com/sgl-project/sglang/actions/runs/50991584099/job/157500446160) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.4min | #51076962634 | [job link](https://github.com/sgl-project/sglang/actions/runs/51076962634/job/157713360440) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.3min | #50955046826 | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144409) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 24.6min | #50851821241 | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620336) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.8min | #50984106132 | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653249) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.4min | #50941346730 | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785990) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.6min | #50989551554 | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379147) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 12.1min | #51017468786 | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529808) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | #51023577487 | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557500) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.2min | #51074544421 | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595091) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.1min | #51074544421 | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595198) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | #50751377145 | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318386) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.7min | #50987165007 | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751748) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 192 | 161 | 2 | 28 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379147)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751748) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 192 | 161 | 0 | 29 | 2 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 190 | 160 | 3 | 26 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557500)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785990)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620336) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 190 | 164 | 0 | 26 | 0 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 193 | 167 | 1 | 24 | 1 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318386) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 193 | 168 | 0 | 25 | 0 | - |
| extra-a-test-npu | 243 | 224 | 19 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157703909078)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157678652469)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157489470562)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447170216)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 29 | 22 | 0 | 7 | 0 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 29 | 22 | 0 | 7 | 0 | - |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 23 | 20 | 0 | 3 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 24 | 21 | 1 | 2 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529808) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 23 | 21 | 0 | 2 | 0 | - |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 24 | 22 | 0 | 2 | 0 | - |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 24 | 22 | 0 | 2 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `dspark_npu_compact.py` | 24 | 22 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157489470562)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447170216) |
| `npu_pd_disaggregation.py` | 11 | 9 | 2 | [extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379147)<br>[extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751748) |
| `ascend_ops.py` | 27 | 26 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157703909078) |
| `npu_kv_capability.py` | 28 | 27 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425601091) |
| `npu_ascend_backend.py` | 26 | 25 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157678652469) |
| `npu_flash_mla.py` | 25 | 24 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |
| `dspark_npu_dispatch.py` | 9 | 8 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318386) |
| `npu_update_weights_from_tensor.py` | 15 | 14 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557500) |
| `npu_tp2_fia_bf16.py` | 14 | 13 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785990) |
| `npu_compile_graph_tp2_bf16.py` | 4 | 3 | 1 | [extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620336) |
| `npu_deepseek_v4_flash_w8a8_8p_gpqa.py` | 2 | 1 | 1 | [extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529808) |
| `True-None-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |
| `True-None-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |
| `True-0-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |
| `True-0-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |
| `True-1-False-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |
| `True-1-True-True-True` | 1 | 0 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #50851821241<br>[#56741 [Perf] [NPU] dsa: Exchange narrow queries and project local rows on A3 and A5](https://github.com/sgl-project/sglang/pull/56741) | `megamoe_a5_support` | 51.6min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50851821241) |
| #51017468786<br>[#49522 [Feat] [NPU] unlimited-ocr: Support Unlimited-OCR reference sliding windows on Ascend](https://github.com/sgl-project/sglang/pull/49522) | `UnlimitedOCR` | 50.7min | 1 | extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51017468786) |
| #51060519607<br>[#55488 [Fix] scheduler: Mark non-leader CP ranks as noop in SchedulerInputBlocker](https://github.com/sgl-project/sglang/pull/55488) | `fix/input-blocker-attn-cp-rank` | 49.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51060519607) |
| #51064293802<br>[#55256 [Feat] [NPU] attention: Add an MXFP4 DSA indexer](https://github.com/sgl-project/sglang/pull/55256) | `npu-a5-mxfp4-indexer` | 47.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51064293802) |
| #50950454004 | `UnlimitedOCR` | 40.8min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50950454004) |
| #50955046826 | `feat/megamoe_single` | 37.7min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50955046826) |
| #50989551554<br>[#54634 [Feat] disaggregation: Cap PD decode admission at k running requests with a max-wait guard](https://github.com/sgl-project/sglang/pull/54634) | `pohanh/k31up-pd-decode-admit-cap` | 36.5min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50989551554) |
| #50787115128<br>[#59993 [Fix] [NPU] attention: Use the shared index length for A5 FP8 draft decode](https://github.com/sgl-project/sglang/pull/59993) | `fix/npu-indexshare-kv-length` | 27.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50787115128) |
| #50966794910 | `feat/npu/paged-experts` | 25.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50966794910) |
| #50751377145<br>[#53786 [Perf] [AMD] sampling: Opt-in greedy decode on TP vocabulary shards](https://github.com/sgl-project/sglang/pull/53786) | `amd-sharded-greedy-decode` | 22.9min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50751377145) |
| #51023577487 | `mistral5-pr3-model` | 21.9min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51023577487) |
| #50987165007<br>[#54950 [Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950) | `opt/glm5.3/silu_and_mul_clamp_cpu` | 20.9min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50987165007) |
| #51011547742 | `b00920894_quant_li_mxfp4` | 19.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51011547742) |
| #50981005719<br>[#52504 [Feat] [AMD] speculative: Add per-request sliding-window draft KV ring for GQA DSpark on ROCm](https://github.com/sgl-project/sglang/pull/52504) | `k31/rocm-dspark-draft-kv-ring` | 18.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50981005719) |
| #50951985483<br>[#60235 [Fix] model-loader: Guard remote_instance NCCL loading via /weights_checker per-TP param digests](https://github.com/sgl-project/sglang/pull/60235) | `JustinTong0323/pd-nccl-param-digest` | 18.2min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50951985483) |
| #50965632840 | `oss-sync-50f989a56c` | 17.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50965632840) |
| #50941346730<br>[#60235 [Fix] model-loader: Guard remote_instance NCCL loading via /weights_checker per-TP param digests](https://github.com/sgl-project/sglang/pull/60235) | `JustinTong0323/pd-nccl-param-digest` | 17.8min | 1 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50941346730) |
| #51024616955<br>[#51232 [Fix] [NPU] moe: Fix NZ w13 weight corruption during flattened bucket updates](https://github.com/sgl-project/sglang/pull/51232) | `fix/npu-packed-weight-view` | 17.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/51024616955) |
| #50984106132<br>[#60096 [Feat] [Intel] GLM-5.3-Flash: [5/N] Support KDA prefill and optimize GDN/KDA on CPU](https://github.com/sgl-project/sglang/pull/60096) | `opt/glm5.3/kda_prefill` | 17.1min | 1 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50984106132) |
| #50871580657<br>[#58824 [Feat] multimodal: Support metadata-only image_sizes on PD decode](https://github.com/sgl-project/sglang/pull/58824) | `yhyang201/mm-decode-image-sizes-engine` | 15.2min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50871580657) |
| #50963455469 | `oss-sync-50f989a56c` | 15.1min | 2 | extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1), extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/50963455469) |
| #50958423470<br>[#58723 [Feat] sgl-router: Forward rendered input_ids for image chats](https://github.com/sgl-project/sglang/pull/58723) | `yhyang201/mm-router-forward-image-ids` | 15.1min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50958423470) |
| #50966524392<br>[#54949 [Feat] scheduler: Prefill chunk sharing, and a small class and age caps for shortest-prefill-first](https://github.com/sgl-project/sglang/pull/54949) | `pohanh/spf-small-class-age-caps` | 12.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50966524392) |
| #50966530385<br>[#54634 [Feat] disaggregation: Cap PD decode admission at k running requests with a max-wait guard](https://github.com/sgl-project/sglang/pull/54634) | `pohanh/k31up-pd-decode-admit-cap` | 12.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50966530385) |
| #51074544421<br>[#56741 [Perf] [NPU] dsa: Exchange narrow queries and project local rows on A3 and A5](https://github.com/sgl-project/sglang/pull/56741) | `megamoe_a5_support` | 12.0min | 3 | extra-a-test-npu, extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/51074544421) |
| #50950942737<br>[#58572 [Feat] mm: Bound the /dev/shm bytes in-flight multimodal features hold](https://github.com/sgl-project/sglang/pull/58572) | `mick/mm-shm-budget-offloop` | 11.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50950942737) |
| #50998563389 | `b00920894_quant_li_mxfp4` | 11.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50998563389) |
| #50966817988<br>[#59459 [Fix] [NVIDIA] muse-spark: Enable fused QK-norm, RoPE, and KV store in prefill](https://github.com/sgl-project/sglang/pull/59459) | `wookjeh/prefill-fused-kv-store` | 9.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50966817988) |
| #50486291267<br>[#56494 [Perf] [NPU] MTP: Eliminate two sequence-length D2H transfers during prefill](https://github.com/sgl-project/sglang/pull/56494) | `codex/npu-mtp-prefill-d2h` | 9.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50486291267) |
| #50966675905<br>[#57523 [Fix] function_call: Keep literal <|tool_call> mentions in Gemma4 prose](https://github.com/sgl-project/sglang/pull/57523) | `contrib/57521-gemma4-literal-tool-call-marker` | 9.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50966675905) |
| #50966879026<br>[#55004 [Fix] http_server: Warm DeepSeek-V4.1 images with CUDA encoder replay](https://github.com/sgl-project/sglang/pull/55004) | `fix/dsv41-warmup-images-with-encoder-replay` | 9.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50966879026) |
| #50950963778<br>[#59855 [Fix] sessions: Bound retained multimodal feature payloads in StreamingSession](https://github.com/sgl-project/sglang/pull/59855) | `mick/session-release-mm-inputs` | 8.5min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50950963778) |
| #50967173662<br>[#60244 [Fix] moe: Quantize online MXFP8 experts for FlashInfer MegaMoE](https://github.com/sgl-project/sglang/pull/60244) | `fix-flashinfer-megamoe-online-mxfp8` | 8.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50967173662) |
| #50960494645<br>[#51166 [Feat] disaggregation: Let PD decode servers prefill short requests locally, routed by sgl-router](https://github.com/sgl-project/sglang/pull/51166) | `shangming/pd-decode-local-prefill` | 8.0min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50960494645) |
| #50946873904<br>[#58801 [Feat] multimodal: Enable router input_ids forwarding for GLM-4V / GLM-5.3-Flash image chats](https://github.com/sgl-project/sglang/pull/58801) | `yhyang201/mm-glm53-input-ids` | 7.7min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50946873904) |
| #50964950033 | `oss-sync-e827fadf56` | 7.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50964950033) |
| #50950932015<br>[#58559 [Perf] multimodal/cache: Serve resent DeepSeek-V4.1 screenshots from the preprocess cache](https://github.com/sgl-project/sglang/pull/58559) | `mick/mm-preprocess-cache-cua` | 7.4min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50950932015) |
| #50962148088<br>[#56646 [Fix] moe: Handle partial blocks and strided inputs in the zero-expert identity kernel](https://github.com/sgl-project/sglang/pull/56646) | `fix-zero-expert-identity-kernel` | 6.6min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50962148088) |
| #50967561326 | `oss-sync-e827fadf56` | 6.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50967561326) |
| #50964847497<br>[#58748 [Feat] [MLU] attention: Support deepseek sparse attention](https://github.com/sgl-project/sglang/pull/58748) | `mlu-dsa-bf16` | 6.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50964847497) |
| #50967366510<br>[#51976 [Perf] [NVIDIA] qsa: FlashInfer prims-ts sparse decode attention backend (opt-in)](https://github.com/sgl-project/sglang/pull/51976) | `dhiraj113/qsa-flashinfer-sparse-decode` | 6.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50967366510) |
| #50714348734<br>[#58991 [Fix] weight_cache: Make the post-load barrier timeout configurable](https://github.com/sgl-project/sglang/pull/58991) | `fix/model-loading-barrier-timeout` | 5.9min | 0 |  | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50714348734) |
| #50964170994<br>[#55804 [Fix] speculative: Raise a clear error when topk or draft tokens are set without num steps](https://github.com/sgl-project/sglang/pull/55804) | `fix/eagle-params-need-num-steps` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/50964170994) |

---


## [Run #51074544421](https://github.com/sgl-project/sglang/actions/runs/51074544421)
- **分支**: `megamoe_a5_support`
- **总耗时**: 12.0min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51074544421

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU 单元测试 test_ascend_ops.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157703909078) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.2min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595091) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595152) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595170) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595171) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.1min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息，无法定位原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595198) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595352) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595537) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595617) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/moe/test_ascend_ops.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位断言或异常。
  - 失败用例: ascend_ops.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157703909078

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job cleanup，均正常；中间省略段可能含真实错误（如退出码5/setUpClass server启动失败），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595091




- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，均正常；中间省略段应含真实失败点（如退出码 5 的 unittest errors），需完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157704595198




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51074544421/job/157703909120) |


## [Run #51064293802](https://github.com/sgl-project/sglang/actions/runs/51064293802)
- **分支**: `npu-a5-mxfp4-indexer`
- **总耗时**: 47.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51064293802

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU attention 单元测试 test_npu_ascend_backend.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157678652469) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679253840) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679253841) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679253860) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679253882) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679253907) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679253940) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679254079) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157679254090) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_ascend_backend.py 的 passed 为 false（耗时 6s），其余 NPU 单测均通过；随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情定位。
  - 失败用例: npu_ascend_backend.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157678652469









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51064293802/job/157678652416) |


## [Run #51060519607](https://github.com/sgl-project/sglang/actions/runs/51060519607)
- **分支**: `fix/input-blocker-attn-cp-rank`
- **总耗时**: 49.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51060519607

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157677567779) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157677567784) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157677567839) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157677567926) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157677568027) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157676919235) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157676947159) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51060519607/job/157677567691) |


## [Run #51024616955](https://github.com/sgl-project/sglang/actions/runs/51024616955)
- **分支**: `fix/npu-packed-weight-view`
- **总耗时**: 17.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51024616955

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51024616955/job/157629485201) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51024616955/job/157629485227) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51024616955/job/157629485375) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51024616955/job/157629485402) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51024616955/job/157629485567) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51024616955/job/157629485803) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51024616955/job/157628808451) |


## [Run #51023577487](https://github.com/sgl-project/sglang/actions/runs/51023577487)
- **分支**: `mistral5-pr3-model`
- **总耗时**: 21.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51023577487

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557500) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_update_weights_from_tensor.py, npu_update_weights_from_tensor.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557500

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157529809142) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157529814392) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 12.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557246) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557248) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557252) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557294) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51023577487/job/157530557414) |


## [Run #51017468786](https://github.com/sgl-project/sglang/actions/runs/51017468786)
- **分支**: `UnlimitedOCR`
- **总耗时**: 50.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51017468786

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112622) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 12.1min | 其他 | 日志被截断，未包含实际测试失败的错误信息，仅见产物上传与清理步骤。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529808) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529972) |


- **extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0)**: 可见日志只有 runner 初始化、action 下载、artifact 上传和 post job cleanup，缺少测试执行阶段的 Traceback/RuntimeError，无法定位退出码 5 的具体原因，需查看被省略的中间日志。
  - 失败用例: npu_deepseek_v4_flash_w8a8_8p_gpqa.py, npu_deepseek_v4_flash_w8a8_8p_gpqa.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529808


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157589308323) |
| Recommend tests from coverage | 1.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157589324968) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 22.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112586) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112615) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112657) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112670) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 26.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112678) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590112813) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 18.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157590113038) |
| multimodal-gen-test-4-npu-a3 (0) | 27.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529190) |
| multimodal-gen-test-4-npu-a3 (1) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529216) |
| multimodal-gen-test-1-npu-a3 (0) | 20.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529218) |
| multimodal-gen-test-1-npu-a3 (1) | 21.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529225) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 31.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529939) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 25.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592529961) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 16.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51017468786/job/157592530087) |


## [Run #51011547742](https://github.com/sgl-project/sglang/actions/runs/51011547742)
- **分支**: `b00920894_quant_li_mxfp4`
- **总耗时**: 19.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/51011547742

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.9min | 代码错误 | NPU 单元测试 test_dspark_npu_compact.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157489470562) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490064989) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490065037) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490065092) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490065137) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490065143) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490065218) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490065253) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157490065404) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 5s），其余 NPU 用例均通过；随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件详细输出定位失败原因。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157489470562









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/51011547742/job/157489487107) |


## [Run #50998563389](https://github.com/sgl-project/sglang/actions/runs/50998563389)
- **分支**: `b00920894_quant_li_mxfp4`
- **总耗时**: 11.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50998563389

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | NPU 单元测试 test_dspark_npu_compact.py 执行失败，导致作业退出码 255。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447170216) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727177) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727221) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727229) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727352) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727402) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727434) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727474) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447727561) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/spec/test_dspark_npu_compact.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过，随后进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: dspark_npu_compact.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447170216









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50998563389/job/157447189134) |


## [Run #50989551554](https://github.com/sgl-project/sglang/actions/runs/50989551554)
- **分支**: `pohanh/k31up-pd-decode-admit-cap`
- **总耗时**: 36.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50989551554

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379082) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.6min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379147) |


- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均正常；中间省略段含实际失败原因，需查看完整日志或测试日志产物确认。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379147

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157416881979) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157416884703) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379039) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379090) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379155) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50989551554/job/157417379164) |


## [Run #50987165007](https://github.com/sgl-project/sglang/actions/runs/50987165007)
- **分支**: `opt/glm5.3/silu_and_mul_clamp_cpu`
- **总耗时**: 20.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50987165007

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 8.7min | 其他 | 日志被截断，仅见 artifact 上传与清理，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751748) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分均为 runner 初始化、下载 action、上传测试日志 artifact 及 post job 清理，无 Traceback/RuntimeError/退出码信息，无法定位失败原因，需查看被省略的测试执行段日志。
  - 失败用例: npu_pd_disaggregation.py, npu_pd_disaggregation.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751748

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409229344) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409243755) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751592) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751700) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751720) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751886) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50987165007/job/157409751899) |


## [Run #50984106132](https://github.com/sgl-project/sglang/actions/runs/50984106132)
- **分支**: `opt/glm5.3/kda_prefill`
- **总耗时**: 17.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50984106132

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 14.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653249) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分为 runner 初始化、action 下载、artifact 上传及 post job 清理，均正常；缺少测试执行与报错段落，无法定位失败原因，需查看完整日志中退出码 5 对应的 Traceback。
  链接: https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653249

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399170296) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399170361) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653287) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653303) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653318) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653384) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50984106132/job/157399653393) |


## [Run #50981005719](https://github.com/sgl-project/sglang/actions/runs/50981005719)
- **分支**: `k31/rocm-dspark-draft-kv-ring`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50981005719

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.6min | 代码错误 | NPU 单元测试 test_npu_flash_mla.py 执行失败，导致作业以退出码 255 结束。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/npu/attention/test_npu_flash_mla.py 的 passed 为 false（耗时 4s），其余 NPU 用例均通过，随后进程以 exit code 255 退出。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: True-None-False-True-True, True-None-True-True-True, True-0-False-True-True, True-0-True-True-True, True-1-False-True-True
  链接: https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768150975

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768153698) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768925012) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768925090) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768925094) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768925188) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768925214) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50981005719/job/157768925537) |


## [Run #50967561326](https://github.com/sgl-project/sglang/actions/runs/50967561326)
- **分支**: `oss-sync-e827fadf56`
- **总耗时**: 6.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50967561326

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345040666) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345457567) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345457658) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345457672) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345457729) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345457744) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345457788) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_native_amax.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，尚未执行任何 NPU 用例。
  链接: https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345040666







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50967561326/job/157345062523) |


## [Run #50967366510](https://github.com/sgl-project/sglang/actions/runs/50967366510)
- **分支**: `dhiraj113/qsa-flashinfer-sparse-decode`
- **总耗时**: 6.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50967366510

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157344946026) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157345339919) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157345339978) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157345340061) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157345340067) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157345340110) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157345340130) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，尚未执行任何 NPU 用例。
  链接: https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157344946026







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50967366510/job/157344955380) |


## [Run #50967173662](https://github.com/sgl-project/sglang/actions/runs/50967173662)
- **分支**: `fix-flashinfer-megamoe-online-mxfp8`
- **总耗时**: 8.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50967173662

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157343809803) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157344203839) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157344203891) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157344203938) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157344203939) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157344203941) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157344203979) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，属测试脚本规范问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157343809803







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50967173662/job/157343812175) |


## [Run #50966879026](https://github.com/sgl-project/sglang/actions/runs/50966879026)
- **分支**: `fix/dsv41-warmup-images-with-encoder-replay`
- **总耗时**: 9.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50966879026

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343331296) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343785843) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343785847) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343785884) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343785932) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343785961) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343786165) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，属测试脚本规范问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343331296







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50966879026/job/157343366839) |


## [Run #50966817988](https://github.com/sgl-project/sglang/actions/runs/50966817988)
- **分支**: `wookjeh/prefill-fused-kv-store`
- **总耗时**: 9.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50966817988

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343165398) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343570172) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343570182) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343570218) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343570255) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343570262) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343570282) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，尚未执行任何 NPU 用例。
  链接: https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343165398







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50966817988/job/157343165341) |


## [Run #50966794910](https://github.com/sgl-project/sglang/actions/runs/50966794910)
- **分支**: `feat/npu/paged-experts`
- **总耗时**: 25.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50966794910

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427408201) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427937994) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427937998) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427938014) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427938118) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427938128) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427938137) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427938175) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427938177) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427408201









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50966794910/job/157427408169) |


## [Run #50966675905](https://github.com/sgl-project/sglang/actions/runs/50966675905)
- **分支**: `contrib/57521-gemma4-literal-tool-call-marker`
- **总耗时**: 9.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50966675905

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343274541) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343629690) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343629699) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343629712) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343629714) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343629727) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343629787) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，属测试脚本规范问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343274541







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50966675905/job/157343274571) |


## [Run #50966530385](https://github.com/sgl-project/sglang/actions/runs/50966530385)
- **分支**: `pohanh/k31up-pd-decode-admit-cap`
- **总耗时**: 12.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50966530385

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157341679076) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157342085062) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157342085070) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157342085105) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157342085115) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157342085151) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157342085166) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，尚未执行任何 NPU 用例。
  链接: https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157341679076







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50966530385/job/157341685944) |


## [Run #50966524392](https://github.com/sgl-project/sglang/actions/runs/50966524392)
- **分支**: `pohanh/spf-small-class-age-caps`
- **总耗时**: 12.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50966524392

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157341667941) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157342074041) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157342074076) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157342074092) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157342074098) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157342074102) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157342074335) |

- **extra-a-test-npu**: collect_tests 校验发现 test_fp8_linear_deterministic.py 缺少 if __name__ == "__main__" 入口，抛出 ValueError，作业以退出码 1 失败，属测试脚本规范问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157341667941







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50966524392/job/157341670774) |


## [Run #50965632840](https://github.com/sgl-project/sglang/actions/runs/50965632840)
- **分支**: `oss-sync-50f989a56c`
- **总耗时**: 17.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50965632840

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.7min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157338974597) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157339386377) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157339386387) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157339386485) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157339386507) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157339386514) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157339386535) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，尚未执行任何 NPU 用例。
  链接: https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157338974597







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50965632840/job/157338974581) |


## [Run #50964950033](https://github.com/sgl-project/sglang/actions/runs/50964950033)
- **分支**: `oss-sync-e827fadf56`
- **总耗时**: 7.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50964950033

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.1min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336467501) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336833768) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 3.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336833790) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336833796) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336833808) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336833974) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336834040) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，属测试脚本代码问题。
  链接: https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336467501







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50964950033/job/157336475696) |


## [Run #50964847497](https://github.com/sgl-project/sglang/actions/runs/50964847497)
- **分支**: `mlu-dsa-bf16`
- **总耗时**: 6.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50964847497

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.9min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157336845736) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157337356336) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157337356351) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157337356365) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157337356380) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157337356447) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157337356477) |

- **extra-a-test-npu**: run_suite.py 收集用例时，ci_register.py 检测到 test_fp8_linear_deterministic.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157336845736







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50964847497/job/157336878676) |


## [Run #50964170994](https://github.com/sgl-project/sglang/actions/runs/50964170994)
- **分支**: `fix/eagle-params-need-num-steps`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50964170994

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.8min | 代码错误 | 测试文件缺少 __main__ 入口，导致用例收集阶段报错退出 | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157333944577) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157334352453) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157334352454) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157334352497) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157334352514) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157334352606) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157334352653) |

- **extra-a-test-npu**: collect_tests 校验 test_fp8_linear_deterministic.py 时发现缺少 `if __name__ == "__main__":` 入口，抛出 ValueError，作业以退出码 1 失败，尚未执行任何用例。
  链接: https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157333944577







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50964170994/job/157333944598) |


## [Run #50963455469](https://github.com/sgl-project/sglang/actions/runs/50963455469)
- **分支**: `oss-sync-50f989a56c`
- **总耗时**: 15.1min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50963455469

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 7.1min | 其他 | 日志被截断，仅见产物上传与清理，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157334504744) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 7.0min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157334504844) |

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均正常；中间省略段含实际失败原因，需查看完整日志中的 Traceback/RuntimeError 或退出码 5 对应错误。
  链接: https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157334504744

- **extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0)**: 可见部分仅为 runner 初始化、action 下载、artifact 上传和 post job 清理，均正常；中间省略段未包含 Traceback/RuntimeError 等真实错误，无法判断失败原因。
  链接: https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157334504844

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157331537330) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157331551120) |
| sgl-router-build-aarch64 / Build sgl-router | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157331665760) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157331936474) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157331936487) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157331936616) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50963455469/job/157331936698) |


## [Run #50962148088](https://github.com/sgl-project/sglang/actions/runs/50962148088)
- **分支**: `fix-zero-expert-identity-kernel`
- **总耗时**: 6.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50962148088

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350785587) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350785596) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350785615) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350785624) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350785625) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350785648) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350271488) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50962148088/job/157350292567) |


## [Run #50960494645](https://github.com/sgl-project/sglang/actions/runs/50960494645)
- **分支**: `shangming/pd-decode-local-prefill`
- **总耗时**: 8.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50960494645

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157322274738) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157322274754) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157322274869) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157322274909) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157323701816) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157323701832) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157321741518) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157321741582) |
| sgl-router-build-aarch64 / Build sgl-router | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50960494645/job/157321856485) |


## [Run #50958423470](https://github.com/sgl-project/sglang/actions/runs/50958423470)
- **分支**: `yhyang201/mm-router-forward-image-ids`
- **总耗时**: 15.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50958423470

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157317690188) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157317690347) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157314995414) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157314995552) |
| sgl-router-build-aarch64 / Build sgl-router | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157315104370) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157315380217) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157315380228) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157315380234) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50958423470/job/157315380241) |


## [Run #50955046826](https://github.com/sgl-project/sglang/actions/runs/50955046826)
- **分支**: `feat/megamoe_single`
- **总耗时**: 37.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50955046826

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315113241) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315113260) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315113267) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315113274) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315113349) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157312652521) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157312688430) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 35.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144409) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144416) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144417) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144443) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 19.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144448) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 22.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144468) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144473) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157313144481) |
| multimodal-gen-test-1-npu-a3 (1) | 16.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315112814) |
| multimodal-gen-test-4-npu-a3 (0) | 26.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315112831) |
| multimodal-gen-test-1-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315112859) |
| multimodal-gen-test-4-npu-a3 (1) | 21.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50955046826/job/157315112891) |


## [Run #50951985483](https://github.com/sgl-project/sglang/actions/runs/50951985483)
- **分支**: `JustinTong0323/pd-nccl-param-digest`
- **总耗时**: 18.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50951985483

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157294231196) |


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157293663288) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157293680636) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157294231118) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157294231174) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157294231181) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157294231219) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50951985483/job/157294231249) |


## [Run #50950963778](https://github.com/sgl-project/sglang/actions/runs/50950963778)
- **分支**: `mick/session-release-mm-inputs`
- **总耗时**: 8.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50950963778

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157290691994) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157290692006) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157290692024) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157290692048) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157293385293) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157293385321) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157290251625) |
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157290251747) |
| sgl-router-build-aarch64 / Build sgl-router | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950963778/job/157290410416) |


## [Run #50950942737](https://github.com/sgl-project/sglang/actions/runs/50950942737)
- **分支**: `mick/mm-shm-budget-offloop`
- **总耗时**: 11.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50950942737

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157290591772) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157290591849) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157293343848) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157293343862) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157290166365) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157290166384) |
| sgl-router-build-aarch64 / Build sgl-router | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157290319671) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157290591727) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950942737/job/157290591739) |


## [Run #50950932015](https://github.com/sgl-project/sglang/actions/runs/50950932015)
- **分支**: `mick/mm-preprocess-cache-cua`
- **总耗时**: 7.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50950932015

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157290637869) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157290637959) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157290637962) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157290638028) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157292166544) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157292166595) |







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157290122982) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157290157241) |
| sgl-router-build-aarch64 / Build sgl-router | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950932015/job/157290254038) |


## [Run #50950454004](https://github.com/sgl-project/sglang/actions/runs/50950454004)
- **分支**: `UnlimitedOCR`
- **总耗时**: 40.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50950454004

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290922069) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290922117) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290922144) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290922155) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290922179) |






### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157288959817) |
| extra-a-test-npu | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157288959851) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478181) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478244) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478298) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478312) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478320) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478327) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 17.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478361) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 36.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157289478509) |
| multimodal-gen-test-1-npu-a3 (1) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290921167) |
| multimodal-gen-test-1-npu-a3 (0) | 14.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290921213) |
| multimodal-gen-test-4-npu-a3 (0) | 34.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290921362) |
| multimodal-gen-test-4-npu-a3 (1) | 28.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50950454004/job/157290921417) |


## [Run #50946873904](https://github.com/sgl-project/sglang/actions/runs/50946873904)
- **分支**: `yhyang201/mm-glm53-input-ids`
- **总耗时**: 7.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50946873904

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50946873904/job/157277201762) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50946873904/job/157277201838) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50946873904/job/157276708152) |
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50946873904/job/157276708204) |


## [Run #50941346730](https://github.com/sgl-project/sglang/actions/runs/50941346730)
- **分支**: `JustinTong0323/pd-nccl-param-digest`
- **总耗时**: 17.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50941346730

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.4min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785990) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_tp2_fia_bf16.py, npu_tp2_fia_bf16.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785990

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258250658) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258289338) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785864) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785904) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785988) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258785996) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 15.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50941346730/job/157258786016) |


## [Run #50871580657](https://github.com/sgl-project/sglang/actions/runs/50871580657)
- **分支**: `yhyang201/mm-decode-image-sizes-engine`
- **总耗时**: 15.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50871580657

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157023708563) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157023708616) |



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157019923517) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157019938404) |
| sgl-router-build-aarch64 / Build sgl-router | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157020088548) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157020558966) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157020558973) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157020558996) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50871580657/job/157020559112) |


## [Run #50851821241](https://github.com/sgl-project/sglang/actions/runs/50851821241)
- **分支**: `megamoe_a5_support`
- **总耗时**: 51.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50851821241

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 24.6min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620336) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_compile_graph_tp2_bf16.py, npu_compile_graph_tp2_bf16.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620336

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156950970405) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156950970423) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620113) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 22.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620177) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620234) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 22.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620262) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620391) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620444) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156951620468) |
| multimodal-gen-test-1-npu-a3 (0) | 16.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954281811) |
| multimodal-gen-test-1-npu-a3 (1) | 19.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954281836) |
| multimodal-gen-test-4-npu-a3 (0) | 27.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954281876) |
| multimodal-gen-test-4-npu-a3 (1) | 24.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954281957) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 45.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954282739) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 15.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954282757) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954282809) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 18.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954282827) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 20.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50851821241/job/156954282879) |


## [Run #50787115128](https://github.com/sgl-project/sglang/actions/runs/50787115128)
- **分支**: `fix/npu-indexshare-kv-length`
- **总耗时**: 27.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50787115128

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 1.6min | 代码错误 | test_npu_kv_capability.py 单元测试出现 1 个 error，导致该文件退出码 1、作业失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425601091) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425602060) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425602134) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425602182) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425602206) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425603185) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425603227) |

- **extra-a-test-npu**: 日志显示 Ran 34 tests，FAILED (errors=1)，test_npu_kv_capability.py 返回 exit code 1；其余 5 个 NPU 单测通过。需查看该文件 Traceback 定位具体异常（如 setUpClass 失败）。
  - 失败用例: npu_kv_capability.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425601091







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425602081) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 15.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425602099) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50787115128/job/157425603250) |


## [Run #50751377145](https://github.com/sgl-project/sglang/actions/runs/50751377145)
- **分支**: `amd-sharded-greedy-decode`
- **总耗时**: 22.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50751377145

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.8min | 其他 | 日志被截断，仅见产物上传与清理成功，未见失败错误信息 | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318386) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见部分为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；缺少测试执行段与退出码 5 的 Traceback，无法定位具体失败原因，需查看完整日志中 setUpClass/server 启动错误。
  - 失败用例: dspark_npu_dispatch.py, dspark_npu_dispatch.py
  链接: https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318386

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157634662117) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157634663245) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 9.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318229) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 18.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318259) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318397) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318401) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50751377145/job/157635318479) |


## [Run #50714348734](https://github.com/sgl-project/sglang/actions/runs/50714348734)
- **分支**: `fix/model-loading-barrier-timeout`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50714348734

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50714348734/job/157206215920) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50714348734/job/157206215924) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50714348734/job/157206215986) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50714348734/job/157206215998) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50714348734/job/157205740688) |
| extra-a-test-npu | 4.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50714348734/job/157205740713) |


## [Run #50486291267](https://github.com/sgl-project/sglang/actions/runs/50486291267)
- **分支**: `codex/npu-mtp-prefill-d2h`
- **总耗时**: 9.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/50486291267

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50486291267/job/157342871453) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50486291267/job/157342871595) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50486291267/job/157342871631) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/50486291267/job/157342871639) |





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/50486291267/job/157342491446) |


---
*Auto-generated by ci_monitor.py*