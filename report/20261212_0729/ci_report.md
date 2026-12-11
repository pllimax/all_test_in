# NPU CI 执行监控（2026-12-11）
**生成时间**: 2026-12-12 07:29
**统计窗口**: 按 run **完成时间**（北京时间 2026-12-11 00:00 ~ 24:00），排队积压、晚完成的 run 归入其完成日的次日报告
**分析口径**: 成功 run 仅计数（不下载日志），失败 run 逐 job 下载日志并 AI 归因
**分析 Run 数**: 260

---

## 📊 本次执行总结

- **Job 执行情况**: 成功 914 个 | 失败 379 个 | 成功 Job 平均耗时 6.2min
- **Run 执行情况**: 成功 66 个 | 失败 194 个 | 成功 Run 平均耗时 13.1min

### ✅ 耗时最长的成功 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 29.4min | #48705975858 | [job link](https://github.com/sgl-project/sglang/actions/runs/48705975858/job/149721209029) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.8min | #48692626303 | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804545) |
| multimodal-gen-test-4-npu-a3 (1) | 28.4min | #48755021122 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786069) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.2min | #48780746302 | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962576) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 27.1min | #48755021122 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786705) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.6min | #48755021122 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293499) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 25.1min | #48562355042 | [job link](https://github.com/sgl-project/sglang/actions/runs/48562355042/job/149654603069) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.0min | #48692626303 | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804461) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.2min | #48755021122 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293595) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 24.1min | #48705975858 | [job link](https://github.com/sgl-project/sglang/actions/runs/48705975858/job/149721209083) |

### ❌ 耗时最长的失败 Job（Top 10）

| Job 名称 | 耗时 | 所属 Run | 链接 |
|----------|------|----------|------|
| multimodal-gen-test-4-npu-a3 (0) | 65.2min | #48755021122 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786096) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.6min | #48750696278 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671570) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.1min | #48585558812 | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292086264) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.8min | #48585558812 | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292085781) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.1min | #48768458094 | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882130) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | #48768458094 | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882146) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.4min | #48651756986 | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610460) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | #48651756986 | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610470) |
| extra-a-test-npu | 6.8min | #48749345428 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861093079) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.8min | #48689910984 | [job link](https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149663082732) |

---

## 📋 各任务执行统计

| 任务名称 | 执行次数 | 成功 | 执行失败 | 健康检查失败 | 取消 | 失败任务链接 |
|----------|----------|------|---------|-------------|------|-------------|
| extra-a-test-npu | 259 | 74 | 185 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079)<br>[job link 3](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657)<br>[job link 4](https://github.com/sgl-project/sglang/actions/runs/48802340965/job/150043748248)<br>[job link 5](https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150043668217) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 177 | 131 | 2 | 41 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771964526)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189258) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 175 | 124 | 0 | 43 | 8 | - |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 175 | 130 | 0 | 38 | 7 | - |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 177 | 137 | 2 | 35 | 3 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149626110862)<br>[job link 2](https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149442513052) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 13 | 9 | 0 | 4 | 0 | - |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 13 | 9 | 0 | 4 | 0 | - |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 8 | 7 | 0 | 1 | 0 | - |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 3 | 2 | 0 | 1 | 0 | - |
| multimodal-gen-test-4-npu-a3 (0) | 4 | 3 | 1 | 0 | 0 | [job link 1](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786096) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 1 | 0 | 0 | 1 | 0 | - |

---

## 📋 各用例失败统计

> 注：成功 run 的日志不下载，用例“成功”数仅统计失败 run 中成功 job 的日志提取结果，实际成功率高于此表数值。

| 用例名称 | 执行次数 | 成功 | 失败 | 失败任务链接 |
|----------|----------|------|------|-------------|
| `static-True-False-False-2` | 181 | 0 | 181 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657) |
| `compact-False-False-False-2` | 181 | 0 | 181 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657) |
| `compact-True-False-False-1` | 181 | 0 | 181 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657) |
| `compact-True-False-True-2` | 181 | 0 | 181 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657) |
| `compact-True-True-True-2` | 181 | 0 | 181 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657) |
| `dspark_npu_worker_lifecycle.py` | 182 | 1 | 181 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657) |
| `npu_ascend_backend_unit.py` | 192 | 190 | 2 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968509881)<br>[extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149322807152) |
| `ascend_ops.py` | 193 | 192 | 1 | [extra-a-test-npu](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149853779531) |
| `npu_tp1_bf16.py` | 81 | 80 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771964526) |
| `qwen4_short_conv_npu.py` | 41 | 40 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189258) |
| `vision_backend_selection.py` | 44 | 43 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149626110862) |
| `flux_2_image_t2i_2npu` | 2 | 1 | 1 | [multimodal-gen-test-4-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786069) |
| `minimax_h3_t2va_2npu` | 2 | 1 | 1 | [multimodal-gen-test-4-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786096) |
| `test_attend_packed_segments_batched_matches_per_segment_calls` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)](https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149626110862) |
| `test_ple_grouped_norm` | 1 | 0 | 1 | [extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189258) |

---

### ⚠️ 失败的 CI Run

| Run ID | 分支 | 耗时 | 失败任务数 | 失败的任务 | 结论 | 链接 |
|--------|------|------|-----------|-----------|------|------|
| #48755021122<br>[#55892 [Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | `feat/arch35-packed-c8-sparse-kv` | 97.0min | 1 | multimodal-gen-test-4-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48755021122) |
| #48733035990<br>[#57078 [Perf] [AMD] muse-spark: Run gfx950 decode layers on TLX collectives and tensor-parallel MXFP4 experts](https://github.com/sgl-project/sglang/pull/57078) | `tlx-decode-collectives` | 36.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48733035990) |
| #48750696278<br>[#55892 [Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | `feat/arch35-packed-c8-sparse-kv` | 35.6min | 2 | extra-a-test-npu, extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48750696278) |
| #48756993525<br>[#56417 [Feat] sampling: Support watermarks in sampled speculative verification](https://github.com/sgl-project/sglang/pull/56417) | `watermark-spec-verify` | 35.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756993525) |
| #48692626303<br>[#49271 [Feat] [NPU] dcp: Switch MLA and DSA to token sharding](https://github.com/sgl-project/sglang/pull/49271) | `exp/npu-dsa-token-dcp-pd` | 31.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48692626303) |
| #48780746302<br>[#44321 [Perf] [NPU] DSA: Enable token sharding with DCP KV gathering](https://github.com/sgl-project/sglang/pull/44321) | `npu-dcp-token-shard-kv-gather` | 30.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48780746302) |
| #48600633493<br>[#52107 [Perf] [NPU] qwen3.8-flash-next: Optimize sparse attention and prefill on A3](https://github.com/sgl-project/sglang/pull/52107) | `pr/qwen38-flash-next-a3-20261121` | 25.5min | 2 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48600633493) |
| #48740881622<br>[#56558 [Perf] [AMD] hyperconnection: Run the Qwen4-Exp HC mix and prefill combine on gfx950 Gluon kernels](https://github.com/sgl-project/sglang/pull/56558) | `qwen38-ts-hc-mix` | 24.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48740881622) |
| #48703861246<br>[#51054 [Perf] spec: compute the compact verify support's top-p bound in two split-row launches](https://github.com/sgl-project/sglang/pull/51054) | `split50156/top-p-mass-split` | 24.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48703861246) |
| #48787548402<br>[#50049 [Perf] dspark: Write verify ids in place and fuse spec relay gather](https://github.com/sgl-project/sglang/pull/50049) | `dspark-greedy-verify-tail-glue` | 23.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48787548402) |
| #48787619269<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 22.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48787619269) |
| #48756355314<br>[#51060 [Perf] hicache: park a finished request's tracking slot instead of waiting on its host-only checkpoint copy](https://github.com/sgl-project/sglang/pull/51060) | `split50156/mamba-park-tracking-slot` | 22.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756355314) |
| #48754359690<br>[#55935 [Perf] kv-shard: Free tree-held KV pages by their rotation phase](https://github.com/sgl-project/sglang/pull/55935) | `kvshard/nosync-b3-tree-phases` | 21.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754359690) |
| #48737060352<br>[#56906 [Chore] deps: Bump FlashInfer to 0.7.7](https://github.com/sgl-project/sglang/pull/56906) | `bump-flashinfer-0.7.7` | 20.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48737060352) |
| #48756203628<br>[#57155 [Perf] [CPU] cpu-kernels: Add MXFP4 W4A8 INT8 fast path and optimize CPU MoE/GEMM kernels](https://github.com/sgl-project/sglang/pull/57155) | `opt/mxfp4_w4a8` | 19.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756203628) |
| #48754832724<br>[#51054 [Perf] spec: compute the compact verify support's top-p bound in two split-row launches](https://github.com/sgl-project/sglang/pull/51054) | `split50156/top-p-mass-split` | 19.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754832724) |
| #48703271644<br>[#51055 [Perf] graph: stage graph inputs through a copy plan cached per destination](https://github.com/sgl-project/sglang/pull/51055) | `split50156/graph-input-copy-plan` | 18.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48703271644) |
| #48742040668<br>[#55555 [Perf] mamba: Add an opt-in prompt-end checkpoint at checkpoint level 2](https://github.com/sgl-project/sglang/pull/55555) | `mick/mamba-l2-prompt-end-checkpoint` | 18.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48742040668) |
| #48754845016<br>[#51055 [Perf] graph: stage graph inputs through a copy plan cached per destination](https://github.com/sgl-project/sglang/pull/51055) | `split50156/graph-input-copy-plan` | 18.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754845016) |
| #48749345428<br>[#56559 [Perf] [AMD] gdn: Run GDN chunk prefill on a gfx950 Gluon kernel with packed prefix-cache checkpoints](https://github.com/sgl-project/sglang/pull/56559) | `qwen38-ts-gdn-prefill` | 18.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48749345428) |
| #48692260237<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 17.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48692260237) |
| #48770038088<br>[#54403 [Fix] srt: Honor FlashInfer availability across backends](https://github.com/sgl-project/sglang/pull/54403) | `dev/dlal/flashinfer-availability-guards` | 17.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48770038088) |
| #48732898873<br>[#54633 [Perf] flashinfer-autotune: Keep profile captures off the stream pool and allow decode profile replays](https://github.com/sgl-project/sglang/pull/54633) | `pr-flashinfer-tactic-pins` | 16.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48732898873) |
| #48713865919<br>[#55935 [Perf] kv-shard: Free tree-held KV pages by their rotation phase](https://github.com/sgl-project/sglang/pull/55935) | `kvshard/nosync-b3-tree-phases` | 16.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48713865919) |
| #48698932501<br>[#54633 [Perf] flashinfer-autotune: Keep profile captures off the stream pool and allow decode profile replays](https://github.com/sgl-project/sglang/pull/54633) | `pr-flashinfer-tactic-pins` | 16.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48698932501) |
| #48754162808<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 16.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754162808) |
| #48745823883<br>[#56519 [Perf] dspark: Reduce decode host CPU overhead and inter-graph GPU bubbles](https://github.com/sgl-project/sglang/pull/56519) | `perf/dspark-host-cpu-and-bubbles` | 16.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48745823883) |
| #48788724640<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 16.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48788724640) |
| #48764392441<br>[#54078 [Fix] tool_call: Reject incomplete tool calls on natural stop and forbid Anthropic silent empty-dict fallback](https://github.com/sgl-project/sglang/pull/54078) | `fix/toolcall-natural-stop-and-anthropic-no-empty-fallback` | 16.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48764392441) |
| #48721375911<br>[#55561 [Feat] hicache: Store speculative draft KV under unified L3 keys](https://github.com/sgl-project/sglang/pull/55561) | `feat/unified-l3-keys-draft` | 16.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48721375911) |
| #48750627894<br>[#46323 [Perf] [AMD] deterministic: Faster Triton MoE config above 64 tokens on gfx950](https://github.com/sgl-project/sglang/pull/46323) | `rocm-deterministic-moe-config-gfx950` | 15.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750627894) |
| #48730972215<br>[#54692 [Feat] model: Add core Day-0 support for Amazon Ergo](https://github.com/sgl-project/sglang/pull/54692) | `feat/amazon-ergo-wave1-core` | 15.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48730972215) |
| #48728859236 | `xpu/weekly-simple-model-enablement-2026-12-07` | 15.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48728859236) |
| #48783487184 | `feat/amazon-ergo-wave2b-a2a-none` | 15.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48783487184) |
| #48694491738<br>[#56508 [Fix] weight_cache: Prepare the model config the same way on the daem…](https://github.com/sgl-project/sglang/pull/56508) | `weight-cache/daemon-config-prep` | 15.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694491738) |
| #48729652178<br>[#56657 [Feat] megakernel: Expose KV write slots and the DSA KV row layout, and let a build relayout weights](https://github.com/sgl-project/sglang/pull/56657) | `megakernel-dp-binding` | 15.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48729652178) |
| #48627282814<br>[#51672 [Feat] Hy4: Add model and DFly speculative decoding support](https://github.com/sgl-project/sglang/pull/51672) | `feature/multimodal-spec-support` | 15.7min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48627282814) |
| #48744724868 | `oss-sync-4428e1e23d` | 15.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48744724868) |
| #48721638974<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 15.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48721638974) |
| #48710484185<br>[#50844 [Perf] [AMD] muse-spark: Faster gfx1250 verify, extend and MoE dispatch](https://github.com/sgl-project/sglang/pull/50844) | `pr/muse-gfx1250-next` | 15.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48710484185) |
| #48769861104<br>[#55555 [Perf] mamba: Add an opt-in prompt-end checkpoint at checkpoint level 2](https://github.com/sgl-project/sglang/pull/55555) | `mick/mamba-l2-prompt-end-checkpoint` | 15.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48769861104) |
| #48745006187<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 15.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48745006187) |
| #48714874174<br>[#56508 [Fix] weight_cache: Prepare the model config the same way on the daem…](https://github.com/sgl-project/sglang/pull/56508) | `weight-cache/daemon-config-prep` | 15.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48714874174) |
| #48693078871<br>[#50844 [Perf] [AMD] muse-spark: Faster gfx1250 verify, extend and MoE dispatch](https://github.com/sgl-project/sglang/pull/50844) | `pr/muse-gfx1250-next` | 15.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48693078871) |
| #48802350901<br>[#56560 [Perf] [AMD] qsa: Score QSA decode blocks with a gfx950 Gluon indexer](https://github.com/sgl-project/sglang/pull/56560) | `qwen38-ts-qsa-indexer` | 15.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48802350901) |
| #48800736560 | `feat/amazon-ergo-wave2b-a2a-none` | 15.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48800736560) |
| #48750493113<br>[#56657 [Feat] megakernel: Expose KV write slots and the DSA KV row layout, and let a build relayout weights](https://github.com/sgl-project/sglang/pull/56657) | `megakernel-dp-binding` | 15.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750493113) |
| #48784709649<br>[#51054 [Perf] spec: compute the compact verify support's top-p bound in two split-row launches](https://github.com/sgl-project/sglang/pull/51054) | `split50156/top-p-mass-split` | 15.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48784709649) |
| #48729649767<br>[#55706 [Refactor] vision: Share the Qwen-VL patch layout helpers between SRT and diffusion](https://github.com/sgl-project/sglang/pull/55706) | `vit-tower-helpers` | 15.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48729649767) |
| #48815647090<br>[#55706 [Refactor] vision: Share the Qwen-VL patch layout helpers between SRT and diffusion](https://github.com/sgl-project/sglang/pull/55706) | `vit-tower-helpers` | 15.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48815647090) |
| #48802340888<br>[#56558 [Perf] [AMD] hyperconnection: Run the Qwen4-Exp HC mix and prefill combine on gfx950 Gluon kernels](https://github.com/sgl-project/sglang/pull/56558) | `qwen38-ts-hc-mix` | 15.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48802340888) |
| #48732750833<br>[#55561 [Feat] hicache: Store speculative draft KV under unified L3 keys](https://github.com/sgl-project/sglang/pull/55561) | `feat/unified-l3-keys-draft` | 15.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48732750833) |
| #48726690182<br>[#48578 [Feat] [Intel] glm4: Enable GLM4-series CPU inference](https://github.com/sgl-project/sglang/pull/48578) | `glm4x` | 15.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48726690182) |
| #48786012695<br>[#56657 [Feat] megakernel: Expose KV write slots and the DSA KV row layout, and let a build relayout weights](https://github.com/sgl-project/sglang/pull/56657) | `megakernel-dp-binding` | 14.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48786012695) |
| #48781800657<br>[#54788 [Feat] model/ergo: Add host-backed routed experts for single-node serving](https://github.com/sgl-project/sglang/pull/54788) | `feat/amazon-ergo-wave2a-host-experts` | 14.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48781800657) |
| #48786403610<br>[#51062 [Perf] hicache: run the per-layer HiCache KV load on a configurable CTA quota](https://github.com/sgl-project/sglang/pull/51062) | `split50156/hicache-load-block-quota` | 14.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48786403610) |
| #48753457948<br>[#56178 [Perf] [AMD] dflash: Kimi-K3.1 MI35x runtime master with draft KV and conv fusions](https://github.com/sgl-project/sglang/pull/56178) | `kevin/amd-rocm-runtime-defaults` | 14.7min | 1 | extra-a-test-npu | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48753457948) |
| #48705098540<br>[#51060 [Perf] hicache: park a finished request's tracking slot instead of waiting on its host-only checkpoint copy](https://github.com/sgl-project/sglang/pull/51060) | `split50156/mamba-park-tracking-slot` | 14.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48705098540) |
| #48769837302 | `feat/amazon-ergo-wave2a-host-experts` | 14.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48769837302) |
| #48760509585<br>[#55683 [Feat] openai: Serve Qwen4 thinking kwargs, control-token text and tool-call errors](https://github.com/sgl-project/sglang/pull/55683) | `qiaolin/qwen4-split-serving` | 14.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48760509585) |
| #48756165218<br>[#54950 [Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950) | `opt/glm5.3/silu_and_mul_clamp_cpu` | 14.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756165218) |
| #48743671251<br>[#51303 [Perf] [AMD] kernels: Update gfx950 TLX ops to upstream and add opt-in Muse Spark paths](https://github.com/sgl-project/sglang/pull/51303) | `tlx-ops-gfx950-triton` | 14.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48743671251) |
| #48719154762<br>[#56963 [Feat] super_node_sharing: add SupernodeLinker peer L1/L3 KV sharing backend (5/N)](https://github.com/sgl-project/sglang/pull/56963) | `feat/supernode-l1-kv-sharing-linker` | 14.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48719154762) |
| #48786392466<br>[#51055 [Perf] graph: stage graph inputs through a copy plan cached per destination](https://github.com/sgl-project/sglang/pull/51055) | `split50156/graph-input-copy-plan` | 14.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48786392466) |
| #48734978077<br>[#47436 [Fix] model-loader: Honor explicit target loaders for object-store models](https://github.com/sgl-project/sglang/pull/47436) | `fix/s3-modelexpress-loader` | 14.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48734978077) |
| #48760538072 | `feat/amazon-ergo-wave2a-host-experts` | 14.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48760538072) |
| #48750600342<br>[#50078 [Feat] [AMD] deterministic: Allow the dsa attention backend for GLM-5.3 on gfx950](https://github.com/sgl-project/sglang/pull/50078) | `rocm-deterministic-allow-dsa` | 14.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750600342) |
| #48695017490<br>[#56395 [Feat] spec: Generate a --speculative-token-map list from a profiling run](https://github.com/sgl-project/sglang/pull/56395) | `qfv/spec-token-freq-pgo` | 14.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48695017490) |
| #48594199097<br>[#44321 [Perf] [NPU] DSA: Enable token sharding with DCP KV gathering](https://github.com/sgl-project/sglang/pull/44321) | `npu-dcp-token-shard-kv-gather` | 14.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48594199097) |
| #48750643973<br>[#49814 [Fix] deterministic: Put DSA k-pool prefill chunk ends on the chunked-prefill grid](https://github.com/sgl-project/sglang/pull/49814) | `deterministic-dsa-prefill-chunk-grid` | 14.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750643973) |
| #48721291132<br>[#50049 [Perf] dspark: Write verify ids in place and fuse spec relay gather](https://github.com/sgl-project/sglang/pull/50049) | `dspark-greedy-verify-tail-glue` | 14.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48721291132) |
| #48714936828<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 14.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48714936828) |
| #48744812019<br>[#55935 [Perf] kv-shard: Free tree-held KV pages by their rotation phase](https://github.com/sgl-project/sglang/pull/55935) | `kvshard/nosync-b3-tree-phases` | 14.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48744812019) |
| #48709807659<br>[#56963 [Feat] super_node_sharing: add SupernodeLinker peer L1/L3 KV sharing backend (5/N)](https://github.com/sgl-project/sglang/pull/56963) | `feat/supernode-l1-kv-sharing-linker` | 14.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48709807659) |
| #48780390490<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 14.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48780390490) |
| #48723997669<br>[#40363 [Perf] hicache: Queue and batch write-through backups off the request-finish path](https://github.com/sgl-project/sglang/pull/40363) | `hicache-queued-backups` | 14.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48723997669) |
| #48797430429 | `feat/amazon-ergo-wave4-megamoe` | 13.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48797430429) |
| #48764404860<br>[#51970 [Fix] pd: Fail a prefill room whose KV transfer never ends (default off)](https://github.com/sgl-project/sglang/pull/51970) | `pd-prefill-transfer-timeout` | 13.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48764404860) |
| #48694737017<br>[#54950 [Feat] [Intel] GLM-5.3-Flash: [3/N] Add silu_and_mul_clamp](https://github.com/sgl-project/sglang/pull/54950) | `opt/glm5.3/silu_and_mul_clamp_cpu` | 13.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694737017) |
| #48726160260<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 13.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48726160260) |
| #48709967579<br>[#56952 [Feat] router: Add adaptive TTFT-aware load_based scheduling with L3 telemetry](https://github.com/sgl-project/sglang/pull/56952) | `feat/router-load-based-adaptive` | 13.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48709967579) |
| #48695991087 | `xpu/weekly-simple-model-enablement-2026-12-07` | 13.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48695991087) |
| #48731446218<br>[#55683 [Feat] openai: Serve Qwen4 thinking kwargs, control-token text and tool-call errors](https://github.com/sgl-project/sglang/pull/55683) | `qiaolin/qwen4-split-serving` | 13.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48731446218) |
| #48761136895<br>[#54128 [Perf] [AMD] MiniMax-M3: Run the vision tower's unquantized linear with F.linear](https://github.com/sgl-project/sglang/pull/54128) | `feat/minimax-vit-linear-torch` | 13.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48761136895) |
| #48774195306<br>[#55653 [Fix] mem_cache: Free hybrid window rows that no stored state reads](https://github.com/sgl-project/sglang/pull/55653) | `fix/hybrid-stateless-window-eviction` | 13.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48774195306) |
| #48769317294<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 13.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48769317294) |
| #48715853364<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 13.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48715853364) |
| #48691108347<br>[#56903 [Refactor] logits: Introduce unified LogitsLayout contract and VerifyLogitsExchange hook](https://github.com/sgl-project/sglang/pull/56903) | `refactor/logits-layout-contract` | 13.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48691108347) |
| #48797887456<br>[#55653 [Fix] mem_cache: Free hybrid window rows that no stored state reads](https://github.com/sgl-project/sglang/pull/55653) | `fix/hybrid-stateless-window-eviction` | 13.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48797887456) |
| #48724741410<br>[#35441 [Feat] [Intel] quantization: Support AutoRound MXFP exports and loader for XPU](https://github.com/sgl-project/sglang/pull/35441) | `mxfp_ar` | 13.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48724741410) |
| #48585558812<br>[#56749 [Feat] [MLU] runtime: Support speculative decoding](https://github.com/sgl-project/sglang/pull/56749) | `spec-decode-mlu` | 13.2min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48585558812) |
| #48778421100<br>[#56749 [Feat] [MLU] runtime: Support speculative decoding](https://github.com/sgl-project/sglang/pull/56749) | `spec-decode-mlu` | 13.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48778421100) |
| #48712084733<br>[#51878 [Feat] [NPU] moe: Add eager Paged Experts support on Ascend](https://github.com/sgl-project/sglang/pull/51878) | `feat/npu-paged-experts` | 13.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48712084733) |
| #48770482257<br>[#55706 [Refactor] vision: Share the Qwen-VL patch layout helpers between SRT and diffusion](https://github.com/sgl-project/sglang/pull/55706) | `vit-tower-helpers` | 13.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48770482257) |
| #48722297977<br>[#51486 [Feat] WeightCache: snapshot/loader interface](https://github.com/sgl-project/sglang/pull/51486) | `weight-snapshot/loader-interface` | 13.0min | 2 | extra-a-test-npu, extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48722297977) |
| #48702249858<br>[#40363 [Perf] hicache: Queue and batch write-through backups off the request-finish path](https://github.com/sgl-project/sglang/pull/40363) | `hicache-queued-backups` | 12.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48702249858) |
| #48755759322<br>[#56178 [Perf] [AMD] dflash: Kimi-K3.1 MI35x runtime master with draft KV and conv fusions](https://github.com/sgl-project/sglang/pull/56178) | `kevin/amd-rocm-runtime-defaults` | 12.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48755759322) |
| #48735131957<br>[#55892 [Feat] [NPU] attention: Support FP8 sparse KV offload on arch35](https://github.com/sgl-project/sglang/pull/55892) | `feat/arch35-packed-c8-sparse-kv` | 12.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48735131957) |
| #48692071285<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 12.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48692071285) |
| #48774372305 | `feat/amazon-ergo-wave2b-a2a-none` | 12.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48774372305) |
| #48694318064<br>[#35441 [Feat] [Intel] quantization: Support AutoRound MXFP exports and loader for XPU](https://github.com/sgl-project/sglang/pull/35441) | `mxfp_ar` | 12.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694318064) |
| #48701542093<br>[#56395 [Feat] spec: Generate a --speculative-token-map list from a profiling run](https://github.com/sgl-project/sglang/pull/56395) | `qfv/spec-token-freq-pgo` | 12.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48701542093) |
| #48779252444<br>[#54633 [Perf] flashinfer-autotune: Keep profile captures off the stream pool and allow decode profile replays](https://github.com/sgl-project/sglang/pull/54633) | `pr-flashinfer-tactic-pins` | 12.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48779252444) |
| #48753253331<br>[#44444 [Feat] plugins: Add SGLANG_REQUIRED_PLUGINS for fail-fast loading](https://github.com/sgl-project/sglang/pull/44444) | `feat/43133-required-plugins` | 11.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48753253331) |
| #48703278211<br>[#56906 [Chore] deps: Bump FlashInfer to 0.7.7](https://github.com/sgl-project/sglang/pull/56906) | `bump-flashinfer-0.7.7` | 11.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48703278211) |
| #48719226628<br>[#56952 [Feat] router: Add adaptive TTFT-aware load_based scheduling with L3 telemetry](https://github.com/sgl-project/sglang/pull/56952) | `feat/router-load-based-adaptive` | 10.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48719226628) |
| #48768458094<br>[#54403 [Fix] srt: Honor FlashInfer availability across backends](https://github.com/sgl-project/sglang/pull/54403) | `dev/dlal/flashinfer-availability-guards` | 10.3min | 3 | extra-a-test-npu, extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48768458094) |
| #48752678295<br>[#40363 [Perf] hicache: Queue and batch write-through backups off the request-finish path](https://github.com/sgl-project/sglang/pull/40363) | `hicache-queued-backups` | 10.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48752678295) |
| #48707120429<br>[#55683 [Feat] openai: Serve Qwen4 thinking kwargs, control-token text and tool-call errors](https://github.com/sgl-project/sglang/pull/55683) | `qiaolin/qwen4-split-serving` | 10.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48707120429) |
| #48703935668<br>[#52427 [Feat] [NPU] deepseek-v4.1: Capture low-ratio sources and attention in the prefill graph](https://github.com/sgl-project/sglang/pull/52427) | `dsv41-a5-graph` | 9.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48703935668) |
| #48698246519<br>[#55916 [Refactor] profiling: Unify SRT profiling through platform hooks and remove v1](https://github.com/sgl-project/sglang/pull/55916) | `dev/dlal/platform-profiler` | 9.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48698246519) |
| #48651756986<br>[#56979 [Refactor] scheduler: One admission path for ignore_eos requests, with a decode projection in place of the total check](https://github.com/sgl-project/sglang/pull/56979) | `lsyin/unify-ignore-eos-admission` | 9.3min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48651756986) |
| #48689910984<br>[#56903 [Refactor] logits: Introduce unified LogitsLayout contract and VerifyLogitsExchange hook](https://github.com/sgl-project/sglang/pull/56903) | `refactor/logits-layout-contract` | 9.2min | 2 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48689910984) |
| #48707681656<br>[#56300 [Fix] [XPU] models: Fix MiniMax-M2 qk-norm, Llama-4 vision detection, LTX-2 vocoder and diffusers video task type](https://github.com/sgl-project/sglang/pull/56300) | `xpu-p1-model-fixes` | 8.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48707681656) |
| #48670876090<br>[#31604 [Feat] [AMD] deepseek: Add SGLANG_USE_MLA_ABSORB_BF16 to keep MLA-absorb weights in BF16](https://github.com/sgl-project/sglang/pull/31604) | `rbrugaro/mla-absorb-bf16` | 8.8min | 4 | extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48670876090) |
| #48802340965<br>[#56557 [Perf] [AMD] qsa: Run QSA sparse attention on a gfx950 Gluon kernel](https://github.com/sgl-project/sglang/pull/56557) | `qwen38-ts-qsa-sparse-attention` | 7.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48802340965) |
| #48773803420<br>[#56300 [Fix] [XPU] models: Fix MiniMax-M2 qk-norm, Llama-4 vision detection, LTX-2 vocoder and diffusers video task type](https://github.com/sgl-project/sglang/pull/56300) | `xpu-p1-model-fixes` | 7.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48773803420) |
| #48700515447<br>[#47204 [Chore] deps: Bump transformers to 5.27.0](https://github.com/sgl-project/sglang/pull/47204) | `deps/transformers-5-21` | 7.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48700515447) |
| #48756593246<br>[#35441 [Feat] [Intel] quantization: Support AutoRound MXFP exports and loader for XPU](https://github.com/sgl-project/sglang/pull/35441) | `mxfp_ar` | 7.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756593246) |
| #48751166756<br>[#52197 [Fix] pp: Send async host messages with RecordFunctions off so a profiler stop has nothing to wait (AsyncPP 2/9)](https://github.com/sgl-project/sglang/pull/52197) | `asyncpp-pp-profiler-host-sends` | 7.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48751166756) |
| #48703270424<br>[#51056 [Perf] forward: build a text-only extend batch's mrope rows on the device](https://github.com/sgl-project/sglang/pull/51056) | `split50156/mrope-text-device-positions` | 7.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48703270424) |
| #48679278482<br>[#55671 [Perf] vision: Batch equal short segments in per-segment SDPA](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 7.4min | 1 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48679278482) |
| #48748578030<br>[#55561 [Feat] hicache: Store speculative draft KV under unified L3 keys](https://github.com/sgl-project/sglang/pull/55561) | `feat/unified-l3-keys-draft` | 7.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48748578030) |
| #48694063501<br>[#56250 [Refactor] hicache: Rename the L3 key-scheme flags](https://github.com/sgl-project/sglang/pull/56250) | `page-unified/4a-kv-storage-args` | 6.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694063501) |
| #48641426738<br>[#56348 [Perf] [AMD] quark: Build the W4A16 MoE expert routing in one Triton kernel](https://github.com/sgl-project/sglang/pull/56348) | `amd/quark-w4a16-routing-kernel` | 6.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48641426738) |
| #48786385561<br>[#51053 [Perf] spec: add a tiled GDN ReplaySSM compact commit](https://github.com/sgl-project/sglang/pull/51053) | `split50156/gdn-tiled-commit` | 6.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48786385561) |
| #48729460801<br>[#55671 [Perf] vision: Batch equal short segments in per-segment SDPA](https://github.com/sgl-project/sglang/pull/55671) | `vit-segment-sdpa` | 6.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48729460801) |
| #48689084655<br>[#56903 [Refactor] logits: Introduce unified LogitsLayout contract and VerifyLogitsExchange hook](https://github.com/sgl-project/sglang/pull/56903) | `refactor/logits-layout-contract` | 6.4min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48689084655) |
| #48754826509<br>[#51053 [Perf] spec: add a tiled GDN ReplaySSM compact commit](https://github.com/sgl-project/sglang/pull/51053) | `split50156/gdn-tiled-commit` | 6.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754826509) |
| #48707442488<br>[#56952 [Feat] router: Add adaptive TTFT-aware load_based scheduling with L3 telemetry](https://github.com/sgl-project/sglang/pull/56952) | `feat/router-load-based-adaptive` | 6.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48707442488) |
| #48694903240 | `followup/lora-moe-route-overlap` | 6.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694903240) |
| #48750877175<br>[#57371 [Perf] vision: Pick the fastest attention kernel per shape by timing it](https://github.com/sgl-project/sglang/pull/57371) | `mick/vit-sdpa-equal-segments` | 6.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750877175) |
| #48748188121<br>[#52586 [Test] [NPU] disaggregation: Cover configurable top-logprobs capacity](https://github.com/sgl-project/sglang/pull/52586) | `npu-pd-top-logprobs-tests` | 6.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48748188121) |
| #48724953384<br>[#55344 [Perf] [AMD] minimax: Enable the sparse prefill MFMA configs and SUB_K tiling on gfx942](https://github.com/sgl-project/sglang/pull/55344) | `amd/minimax-sparse-prefill-gfx942` | 6.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48724953384) |
| #48749497926<br>[#54633 [Perf] flashinfer-autotune: Keep profile captures off the stream pool and allow decode profile replays](https://github.com/sgl-project/sglang/pull/54633) | `pr-flashinfer-tactic-pins` | 6.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48749497926) |
| #48700867471<br>[#56379 [Feat] [CPU] Enable: Step-3.5-Flash and Step-3.7-Flash on xeon](https://github.com/sgl-project/sglang/pull/56379) | `upstream/fix/xeon/step35-step37-flash-cpu-11_24` | 6.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48700867471) |
| #48692613545<br>[#57137 [Fix] mem_cache: Price a PD decode server's SWA request cap from the rows its window retirement keeps](https://github.com/sgl-project/sglang/pull/57137) | `oss-sync-eae08c92f3` | 6.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48692613545) |
| #48754295208<br>[#56252 [Feat] hicache: Add GPU page staging for page-unified direct-linker](https://github.com/sgl-project/sglang/pull/56252) | `page-unified/4b-linker-staging` | 6.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754295208) |
| #48694102477<br>[#40720 [Fix] [XPU] weight_sync: stage serialized XPU tensors through host shared memory](https://github.com/sgl-project/sglang/pull/40720) | `fix/xpu-weight-sync-shm-fallback` | 6.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694102477) |
| #48780530795 | `feat/amazon-ergo-wave3b-trtllm-mha-prims-ts` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48780530795) |
| #48756218974<br>[#56354 [Perf] [NVIDIA] minimax_m3: Route and stage the NVFP4 MegaMoE inputs in one launch](https://github.com/sgl-project/sglang/pull/56354) | `up/megamoe-fused-routing` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756218974) |
| #48755804575<br>[#51058 [Perf] hicache: fetch a host-only Mamba state beside its anchor's in-flight load](https://github.com/sgl-project/sglang/pull/51058) | `split50156/mamba-host-only-concurrent-fetch` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48755804575) |
| #48749476493<br>[#56495 [Perf] dsv4: Fuse early-verify and draft-block attention metadata refresh](https://github.com/sgl-project/sglang/pull/56495) | `perf/dsv4-fused-metadata-refresh` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48749476493) |
| #48742043695<br>[#57176 [Fix] diffusion: Stop the head-group pipeline's output waits from holding an SM while later groups attend](https://github.com/sgl-project/sglang/pull/57176) | `mick/h3-pipeline-one-output-wait` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48742043695) |
| #48694670144<br>[#54917 [Feat] [Intel] GLM-5.3-Flash: [2/N] Support sigmoid activation in fused_rmsnorm_gated_cpu](https://github.com/sgl-project/sglang/pull/54917) | `opt/glm5.3/fused_rmsnorm_gated_cpu` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694670144) |
| #48693977670<br>[#50810 [Fix] [Intel] quant: Serve compressed-tensors WNA16 MoE on XPU with sgl-kernel-xpu's INT4 GEMM](https://github.com/sgl-project/sglang/pull/50810) | `fix/xpu-compressed-tensors-wna16-triton-moe` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48693977670) |
| #48691583226<br>[#56252 [Feat] hicache: Add GPU page staging for page-unified direct-linker](https://github.com/sgl-project/sglang/pull/56252) | `page-unified/4b-linker-staging` | 5.9min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48691583226) |
| #48802349313<br>[#56559 [Perf] [AMD] gdn: Run GDN chunk prefill on a gfx950 Gluon kernel with packed prefix-cache checkpoints](https://github.com/sgl-project/sglang/pull/56559) | `qwen38-ts-gdn-prefill` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48802349313) |
| #48785999011<br>[#56818 [Perf] attention: Use constant split-loop bounds in Triton grouped decode when the loop runs once](https://github.com/sgl-project/sglang/pull/56818) | `perf-grouped-decode-constant-split-bounds` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48785999011) |
| #48754856005<br>[#51056 [Perf] forward: build a text-only extend batch's mrope rows on the device](https://github.com/sgl-project/sglang/pull/51056) | `split50156/mrope-text-device-positions` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754856005) |
| #48750610519<br>[#49815 [Fix] deterministic: Deterministic k-pool top-k for the DSA indexer](https://github.com/sgl-project/sglang/pull/49815) | `deterministic-dsa-kpool-topk` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750610519) |
| #48749102375<br>[#57042 [Perf] [NPU] graph: Queue FIA input updates behind the previous replay](https://github.com/sgl-project/sglang/pull/57042) | `codex/npu-fia-update-stream-fence` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48749102375) |
| #48744049400<br>[#55683 [Feat] openai: Serve Qwen4 thinking kwargs, control-token text and tool-call errors](https://github.com/sgl-project/sglang/pull/55683) | `qiaolin/qwen4-split-serving` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48744049400) |
| #48729028506<br>[#56517 [Perf] dspark: Resolve draft sampling parameters by slot in one Triton launch](https://github.com/sgl-project/sglang/pull/56517) | `perf/dspark-draft-slot-resolve` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48729028506) |
| #48695587405<br>[#53493 [Refactor] diffusion: Qwen3-VL text encoders keep only srt's implementation](https://github.com/sgl-project/sglang/pull/53493) | `mick/diffusion-qwen3vl-srt-only` | 5.8min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48695587405) |
| #48702225773<br>[#56310 [Fix] [CPU] kernels: Add 160/192-expert specializations to CPU MoE TopK kernels](https://github.com/sgl-project/sglang/pull/56310) | `fix/xeon/cpu-topk-160-192-experts` | 5.7min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48702225773) |
| #48780898744<br>[#44363 [Refactor] [NPU] quantization: :recycle: Share online/offline W4A8 execution](https://github.com/sgl-project/sglang/pull/44363) | `junlin/pr-w4a8-shared-execution` | 5.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48780898744) |
| #48766606951<br>[#56818 [Perf] attention: Use constant split-loop bounds in Triton grouped decode when the loop runs once](https://github.com/sgl-project/sglang/pull/56818) | `perf-grouped-decode-constant-split-bounds` | 5.6min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48766606951) |
| #48749997288<br>[#55683 [Feat] openai: Serve Qwen4 thinking kwargs, control-token text and tool-call errors](https://github.com/sgl-project/sglang/pull/55683) | `qiaolin/qwen4-split-serving` | 5.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48749997288) |
| #48702267719<br>[#51051 [Perf] spec: sample the EAGLE verify tree over multiple CTAs](https://github.com/sgl-project/sglang/pull/51051) | `split50156/multi-cta-verify-sampling` | 5.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48702267719) |
| #48701523966 | `npu-unit-tests` | 5.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48701523966) |
| #48694208012<br>[#51202 [Feat] [Intel] pp: Support long-context pipeline parallelism on Intel XPU](https://github.com/sgl-project/sglang/pull/51202) | `siju/xpu-pp-long-context` | 5.5min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694208012) |
| #48754384232<br>[#56438 [Feat] flashinfer-autotune: Use the per-rank managed v2 stores with pipeline stages](https://github.com/sgl-project/sglang/pull/56438) | `flashinfer-autotune-v2-pp` | 5.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754384232) |
| #48753755170<br>[#54628 [Feat] [Intel] GLM-5.3-Flash: [1/N] Support KDA decode and target verify on CPU](https://github.com/sgl-project/sglang/pull/54628) | `opt/fused_sigmoid_gating_delta_rule_update` | 5.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48753755170) |
| #48720373818<br>[#56495 [Perf] dsv4: Fuse early-verify and draft-block attention metadata refresh](https://github.com/sgl-project/sglang/pull/56495) | `perf/dsv4-fused-metadata-refresh` | 5.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48720373818) |
| #48718293436<br>[#57176 [Fix] diffusion: Stop the head-group pipeline's output waits from holding an SM while later groups attend](https://github.com/sgl-project/sglang/pull/57176) | `mick/h3-pipeline-one-output-wait` | 5.4min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48718293436) |
| #48684094322<br>[#57135 [Refactor] dense-dwdp: Rename kda-dwdp to dense-dwdp](https://github.com/sgl-project/sglang/pull/57135) | `refactor/rename-kda-dwdp-to-dense-dwdp` | 5.4min | 4 | extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1), extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0), extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | cancelled | [run link](https://github.com/sgl-project/sglang/actions/runs/48684094322) |
| #48787521418<br>[#56495 [Perf] dsv4: Fuse early-verify and draft-block attention metadata refresh](https://github.com/sgl-project/sglang/pull/56495) | `perf/dsv4-fused-metadata-refresh` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48787521418) |
| #48784336543<br>[#54200 [Fix] [AMD] minimax: Stop the qk-norm/RoPE cache kernel from compiling per batch shape](https://github.com/sgl-project/sglang/pull/54200) | `fix/minimax-qknorm-rope-no-specialize` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48784336543) |
| #48750617915<br>[#50080 [Fix] [AMD] deterministic: Run MXFP4 MoE experts through AITER's deterministic fused_moe](https://github.com/sgl-project/sglang/pull/50080) | `rocm-deterministic-aiter-mxfp4-moe` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48750617915) |
| #48732974978<br>[#56438 [Feat] flashinfer-autotune: Use the per-rank managed v2 stores with pipeline stages](https://github.com/sgl-project/sglang/pull/56438) | `flashinfer-autotune-v2-pp` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48732974978) |
| #48711646529<br>[#56005 [Fix] [AMD] moe: Restore int4 W4A16 Triton MoE speed on gfx950 with Triton 3.9 (Kimi-K2.5/K2.6)](https://github.com/sgl-project/sglang/pull/56005) | `rocm-33951-gptq-int4-load-main` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48711646529) |
| #48703560762 | `oss-sync-319b3a0602` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48703560762) |
| #48698373688 | `followup/lora-moe-route-overlap` | 5.3min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48698373688) |
| #48786381375<br>[#51051 [Perf] spec: sample the EAGLE verify tree over multiple CTAs](https://github.com/sgl-project/sglang/pull/51051) | `split50156/multi-cta-verify-sampling` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48786381375) |
| #48783691142<br>[#51752 [Fix] spec: DSpark simulated acceptance draws the stop-row bonus from the rejection residual](https://github.com/sgl-project/sglang/pull/51752) | `dspark-simulated-residual-bonus` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48783691142) |
| #48759121570<br>[#57172 [Fix] one_batch_server: Serialize the /generate payload before the timer starts](https://github.com/sgl-project/sglang/pull/57172) | `oss-sync-319b3a0602` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48759121570) |
| #48756149851<br>[#54917 [Feat] [Intel] GLM-5.3-Flash: [2/N] Support sigmoid activation in fused_rmsnorm_gated_cpu](https://github.com/sgl-project/sglang/pull/54917) | `opt/glm5.3/fused_rmsnorm_gated_cpu` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756149851) |
| #48754816569<br>[#51051 [Perf] spec: sample the EAGLE verify tree over multiple CTAs](https://github.com/sgl-project/sglang/pull/51051) | `split50156/multi-cta-verify-sampling` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48754816569) |
| #48748162665<br>[#43794 [Test] [NPU] dsv4.1: Cover SWA prefix tails](https://github.com/sgl-project/sglang/pull/43794) | `swa-ratio-raw-input` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48748162665) |
| #48729073641<br>[#56413 [Fix] deepseek-v4.1: Bind the mHC Sinkhorn residual for torch.compile](https://github.com/sgl-project/sglang/pull/56413) | `fix/dsv41-mhc-compile-sinkhorn-args` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48729073641) |
| #48705803209<br>[#44363 [Refactor] [NPU] quantization: :recycle: Share online/offline W4A8 execution](https://github.com/sgl-project/sglang/pull/44363) | `junlin/pr-w4a8-shared-execution` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48705803209) |
| #48702271356<br>[#51053 [Perf] spec: add a tiled GDN ReplaySSM compact commit](https://github.com/sgl-project/sglang/pull/51053) | `split50156/gdn-tiled-commit` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48702271356) |
| #48701230703 | `followup/lora-moe-route-overlap` | 5.2min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48701230703) |
| #48789393146<br>[#56169 [Perf] lora: Build MoE LoRA routes beside the base gate/up stage for SM90 and SM100 decode](https://github.com/sgl-project/sglang/pull/56169) | `followup/lora-moe-route-overlap` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48789393146) |
| #48756222587<br>[#56148 [Perf] torch_symm_mem: Per-device all-reduce cutoff and size-based kernel choice](https://github.com/sgl-project/sglang/pull/56148) | `up/symm-mem-ar-cap` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756222587) |
| #48756207367<br>[#56270 [Perf] [NVIDIA] dspark: Optional plain radix search in the one-call top-p accept](https://github.com/sgl-project/sglang/pull/56270) | `up/dspark-topp-plain-radix` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48756207367) |
| #48735129630<br>[#56632 [Perf] [NVIDIA] mhc: Add SM103a early-PDL post-combine-norm decode kernel](https://github.com/sgl-project/sglang/pull/56632) | `perf/sm103-mhc-post-combine-norm` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48735129630) |
| #48694408815<br>[#48308 [Feat] [Intel] Model-enabling: Enable Nemotron-H models on Xeon CPU](https://github.com/sgl-project/sglang/pull/48308) | `nemotron-enable` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694408815) |
| #48694088539<br>[#47941 [Fix] sampler: Avoid a host read in the torch top-k / top-p / min-p sampler](https://github.com/sgl-project/sglang/pull/47941) | `siju/xpu-sampler-masked-fill` | 5.1min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48694088539) |
| #48748253937<br>[#57247 [Fix] [AMD] dflash: Skip the SWA draft verify path for MLA drafts](https://github.com/sgl-project/sglang/pull/57247) | `chengze/dflash-draft-verify-skip-mla` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48748253937) |
| #48748196554<br>[#51203 [Feat] [NPU] dsv4: Support prefill graph context limits](https://github.com/sgl-project/sglang/pull/51203) | `bcg` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48748196554) |
| #48740191474<br>[#56443 [Perf] [AMD] dsa: Prefill indexer top-k without the logits matrix on gfx950](https://github.com/sgl-project/sglang/pull/56443) | `kevin/k31-pr5-prefill-indexer-topk` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48740191474) |
| #48690917062<br>[#52427 [Feat] [NPU] deepseek-v4.1: Capture low-ratio sources and attention in the prefill graph](https://github.com/sgl-project/sglang/pull/52427) | `dsv41-a5-graph` | 5.0min | 1 | extra-a-test-npu | failure | [run link](https://github.com/sgl-project/sglang/actions/runs/48690917062) |

---


## [Run #48815647090](https://github.com/sgl-project/sglang/actions/runs/48815647090)
- **分支**: `vit-tower-helpers`
- **总耗时**: 15.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48815647090

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090795828

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150090823877) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150091343477) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150091343512) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150091343527) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48815647090/job/150091343535) |


## [Run #48802350901](https://github.com/sgl-project/sglang/actions/runs/48802350901)
- **分支**: `qwen38-ts-qsa-indexer`
- **总耗时**: 15.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48802350901

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780079

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150043780199) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150044253281) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150044253284) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150044253336) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802350901/job/150044253462) |


## [Run #48802349313](https://github.com/sgl-project/sglang/actions/runs/48802349313)
- **分支**: `qwen38-ts-gdn-prefill`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48802349313

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束，具体报错需查看该用例的 Traceback。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043781657

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802349313/job/150043783627) |


## [Run #48802340965](https://github.com/sgl-project/sglang/actions/runs/48802340965)
- **分支**: `qwen38-ts-qsa-sparse-attention`
- **总耗时**: 7.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48802340965

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340965/job/150043748248) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48802340965/job/150043748248

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340965/job/150043762269) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340965/job/150044219605) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340965/job/150044219875) |


## [Run #48802340888](https://github.com/sgl-project/sglang/actions/runs/48802340888)
- **分支**: `qwen38-ts-hc-mix`
- **总耗时**: 15.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48802340888

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150043668217) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体原因需查看其 Traceback，可能为 worker 生命周期相关的断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150043668217

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150043694969) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150044203219) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150044203241) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150044203247) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48802340888/job/150044203401) |


## [Run #48800736560](https://github.com/sgl-project/sglang/actions/runs/48800736560)
- **分支**: `feat/amazon-ergo-wave2b-a2a-none`
- **总耗时**: 15.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48800736560

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48800736560/job/150038040473) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48800736560/job/150038040473

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800736560/job/150038043731) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800736560/job/150038545610) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800736560/job/150038545624) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800736560/job/150038545671) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48800736560/job/150038545731) |


## [Run #48797887456](https://github.com/sgl-project/sglang/actions/runs/48797887456)
- **分支**: `fix/hybrid-stateless-window-eviction`
- **总耗时**: 13.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48797887456

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48797887456/job/150028034000) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48797887456/job/150028034000

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797887456/job/150028036346) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797887456/job/150028516200) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797887456/job/150028516281) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797887456/job/150028516303) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797887456/job/150028516335) |


## [Run #48797430429](https://github.com/sgl-project/sglang/actions/runs/48797430429)
- **分支**: `feat/amazon-ergo-wave4-megamoe`
- **总耗时**: 13.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48797430429

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48797430429/job/150026484705) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48797430429/job/150026484705

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797430429/job/150026484687) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797430429/job/150026964277) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797430429/job/150026964312) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797430429/job/150026964358) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48797430429/job/150026964361) |


## [Run #48789393146](https://github.com/sgl-project/sglang/actions/runs/48789393146)
- **分支**: `followup/lora-moe-route-overlap`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48789393146

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48789393146/job/149998355681) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48789393146/job/149998355681

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48789393146/job/149998367316) |


## [Run #48788724640](https://github.com/sgl-project/sglang/actions/runs/48788724640)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 16.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48788724640

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48788724640/job/149996016466) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48788724640/job/149996459898) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48788724640/job/149996459899) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48788724640/job/149996459900) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48788724640/job/149996459935) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因，可能是 worker 生命周期相关的断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48788724640/job/149996016466





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48788724640/job/149996016485) |


## [Run #48787619269](https://github.com/sgl-project/sglang/actions/runs/48787619269)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 22.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48787619269

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48787619269/job/149992226573) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787619269/job/149992653558) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787619269/job/149992653560) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787619269/job/149992653583) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787619269/job/149992653641) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48787619269/job/149992226573





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787619269/job/149992226536) |


## [Run #48787548402](https://github.com/sgl-project/sglang/actions/runs/48787548402)
- **分支**: `dspark-greedy-verify-tail-glue`
- **总耗时**: 23.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48787548402

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48787548402/job/149991968842) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787548402/job/149992394543) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787548402/job/149992394582) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787548402/job/149992394633) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48787548402/job/149992394636) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48787548402/job/149991968842





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787548402/job/149991968865) |


## [Run #48787521418](https://github.com/sgl-project/sglang/actions/runs/48787521418)
- **分支**: `perf/dsv4-fused-metadata-refresh`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48787521418

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48787521418/job/149991873977) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看完整日志确认失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48787521418/job/149991873977

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48787521418/job/149991874021) |


## [Run #48786403610](https://github.com/sgl-project/sglang/actions/runs/48786403610)
- **分支**: `split50156/hicache-load-block-quota`
- **总耗时**: 14.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48786403610

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48786403610/job/149988041719) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48786403610/job/149988041719

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786403610/job/149988060140) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786403610/job/149988448947) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786403610/job/149988449030) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786403610/job/149988449050) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786403610/job/149988449068) |


## [Run #48786392466](https://github.com/sgl-project/sglang/actions/runs/48786392466)
- **分支**: `split50156/graph-input-copy-plan`
- **总耗时**: 14.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48786392466

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48786392466/job/149988001780) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看完整日志确认失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48786392466/job/149988001780

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786392466/job/149988001627) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786392466/job/149988395566) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786392466/job/149988395579) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786392466/job/149988395819) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786392466/job/149988395919) |


## [Run #48786385561](https://github.com/sgl-project/sglang/actions/runs/48786385561)
- **分支**: `split50156/gdn-tiled-commit`
- **总耗时**: 6.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48786385561

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48786385561/job/149988000350) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48786385561/job/149988000350

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786385561/job/149988000369) |


## [Run #48786381375](https://github.com/sgl-project/sglang/actions/runs/48786381375)
- **分支**: `split50156/multi-cta-verify-sampling`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48786381375

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48786381375/job/149987987701) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出确认失败原因（可能为 setUpClass 阶段 server 启动失败或断言错误）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48786381375/job/149987987701

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786381375/job/149987987732) |


## [Run #48786012695](https://github.com/sgl-project/sglang/actions/runs/48786012695)
- **分支**: `megakernel-dp-binding`
- **总耗时**: 14.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48786012695

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48786012695/job/149987317412) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，进程最终以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48786012695/job/149987317412

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786012695/job/149987318459) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786012695/job/149987694546) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786012695/job/149987694569) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786012695/job/149987694574) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48786012695/job/149987694653) |


## [Run #48785999011](https://github.com/sgl-project/sglang/actions/runs/48785999011)
- **分支**: `perf-grouped-decode-constant-split-bounds`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48785999011

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48785999011/job/149987267868) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48785999011/job/149987267868

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48785999011/job/149987277696) |


## [Run #48784709649](https://github.com/sgl-project/sglang/actions/runs/48784709649)
- **分支**: `split50156/top-p-mass-split`
- **总耗时**: 15.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48784709649

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48784709649/job/149982190845) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以确认是 setUpClass 阶段 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48784709649/job/149982190845

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48784709649/job/149982190742) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48784709649/job/149982586910) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48784709649/job/149982586996) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48784709649/job/149982587018) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48784709649/job/149982587088) |


## [Run #48784336543](https://github.com/sgl-project/sglang/actions/runs/48784336543)
- **分支**: `fix/minimax-qknorm-rope-no-specialize`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48784336543

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48784336543/job/150055764543) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48784336543/job/150055764543

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48784336543/job/150055788682) |


## [Run #48783691142](https://github.com/sgl-project/sglang/actions/runs/48783691142)
- **分支**: `dspark-simulated-residual-bonus`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48783691142

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48783691142/job/149978639375) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48783691142/job/149978639375

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48783691142/job/149978650306) |


## [Run #48783487184](https://github.com/sgl-project/sglang/actions/runs/48783487184)
- **分支**: `feat/amazon-ergo-wave2b-a2a-none`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48783487184

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48783487184/job/149977923556) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因，疑似 worker 生命周期相关断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48783487184/job/149977923556

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48783487184/job/149977923511) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48783487184/job/149978373065) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48783487184/job/149978373089) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48783487184/job/149978373130) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48783487184/job/149978373151) |


## [Run #48781800657](https://github.com/sgl-project/sglang/actions/runs/48781800657)
- **分支**: `feat/amazon-ergo-wave2a-host-experts`
- **总耗时**: 14.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48781800657

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48781800657/job/149972109521) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48781800657/job/149972109521

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48781800657/job/149972130396) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48781800657/job/149972542168) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48781800657/job/149972542183) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48781800657/job/149972542197) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48781800657/job/149972542294) |


## [Run #48780898744](https://github.com/sgl-project/sglang/actions/runs/48780898744)
- **分支**: `junlin/pr-w4a8-shared-execution`
- **总耗时**: 5.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48780898744

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48780898744/job/149969088579) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48780898744/job/149969088579

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780898744/job/149969095511) |


## [Run #48780746302](https://github.com/sgl-project/sglang/actions/runs/48780746302)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 30.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48780746302

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.2min | 代码错误 | test_npu_ascend_backend_unit.py 用例执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968509881) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/npu/attention/test_npu_ascend_backend_unit.py 的 passed 为 false（耗时 6 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该文件详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: npu_ascend_backend_unit.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968509881

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968509844) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962494) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962551) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962574) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962576) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962584) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962592) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780746302/job/149968962645) |


## [Run #48780530795](https://github.com/sgl-project/sglang/actions/runs/48780530795)
- **分支**: `feat/amazon-ergo-wave3b-trtllm-mha-prims-ts`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48780530795

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48780530795/job/149967668039) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48780530795/job/149967668039

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780530795/job/149967668032) |


## [Run #48780390490](https://github.com/sgl-project/sglang/actions/runs/48780390490)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 14.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48780390490

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48780390490/job/149967189044) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48780390490/job/149967189044

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780390490/job/149967202762) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780390490/job/149967566087) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780390490/job/149967566160) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780390490/job/149967566173) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48780390490/job/149967566224) |


## [Run #48779252444](https://github.com/sgl-project/sglang/actions/runs/48779252444)
- **分支**: `pr-flashinfer-tactic-pins`
- **总耗时**: 12.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48779252444

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48779252444/job/149963262621) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48779252444/job/149963262621

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48779252444/job/149963267998) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48779252444/job/149963628811) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48779252444/job/149963628840) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48779252444/job/149963629010) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48779252444/job/149963629028) |


## [Run #48778421100](https://github.com/sgl-project/sglang/actions/runs/48778421100)
- **分支**: `spec-decode-mlu`
- **总耗时**: 13.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48778421100

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48778421100/job/149960436283) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48778421100/job/149960436283

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48778421100/job/149960451260) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48778421100/job/149960902000) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48778421100/job/149960902013) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48778421100/job/149960902051) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48778421100/job/149960902080) |


## [Run #48774372305](https://github.com/sgl-project/sglang/actions/runs/48774372305)
- **分支**: `feat/amazon-ergo-wave2b-a2a-none`
- **总耗时**: 12.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48774372305

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48774372305/job/149946587589) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48774372305/job/149946587589

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774372305/job/149946587530) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774372305/job/149947001437) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774372305/job/149947001504) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774372305/job/149947001540) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774372305/job/149947001586) |


## [Run #48774195306](https://github.com/sgl-project/sglang/actions/runs/48774195306)
- **分支**: `fix/hybrid-stateless-window-eviction`
- **总耗时**: 13.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48774195306

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48774195306/job/149945960061) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48774195306/job/149945960061

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774195306/job/149945959994) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774195306/job/149946333843) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774195306/job/149946333878) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774195306/job/149946333887) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48774195306/job/149946333916) |


## [Run #48773803420](https://github.com/sgl-project/sglang/actions/runs/48773803420)
- **分支**: `xpu-p1-model-fixes`
- **总耗时**: 7.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48773803420

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48773803420/job/149944613778) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48773803420/job/149944613778

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48773803420/job/149944613973) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48773803420/job/149944994247) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48773803420/job/149944994301) |


## [Run #48770482257](https://github.com/sgl-project/sglang/actions/runs/48770482257)
- **分支**: `vit-tower-helpers`
- **总耗时**: 13.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48770482257

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48770482257/job/149933258147) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束，具体报错需查看该用例的 Traceback。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48770482257/job/149933258147

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770482257/job/149933258370) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770482257/job/149933687347) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770482257/job/149933687506) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770482257/job/149933687520) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770482257/job/149933687566) |


## [Run #48770038088](https://github.com/sgl-project/sglang/actions/runs/48770038088)
- **分支**: `dev/dlal/flashinfer-availability-guards`
- **总耗时**: 17.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48770038088

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48770038088/job/149931986361) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，进程最终以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48770038088/job/149931986361

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770038088/job/149931986408) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770038088/job/149932529043) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770038088/job/149932529048) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770038088/job/149932529063) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48770038088/job/149932529116) |


## [Run #48769861104](https://github.com/sgl-project/sglang/actions/runs/48769861104)
- **分支**: `mick/mamba-l2-prompt-end-checkpoint`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48769861104

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48769861104/job/149931288259) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48769861104/job/149931288259

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769861104/job/149931288028) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769861104/job/149931746305) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769861104/job/149931746418) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769861104/job/149931746447) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769861104/job/149931746463) |


## [Run #48769837302](https://github.com/sgl-project/sglang/actions/runs/48769837302)
- **分支**: `feat/amazon-ergo-wave2a-host-experts`
- **总耗时**: 14.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48769837302

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48769837302/job/149931098146) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48769837302/job/149931098146

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769837302/job/149931098090) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769837302/job/149931546380) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769837302/job/149931546396) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769837302/job/149931546407) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769837302/job/149931546455) |


## [Run #48769317294](https://github.com/sgl-project/sglang/actions/runs/48769317294)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 13.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48769317294

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48769317294/job/149929309746) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 3 秒），其余用例均通过，进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48769317294/job/149929309746

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769317294/job/149929309832) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769317294/job/149929744965) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769317294/job/149929745025) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769317294/job/149929745031) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48769317294/job/149929745100) |


## [Run #48768458094](https://github.com/sgl-project/sglang/actions/runs/48768458094)
- **分支**: `dev/dlal/flashinfer-availability-guards`
- **总耗时**: 10.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48768458094

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926357048) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.1min | 环境问题 | 日志中未见明确错误，但作业以退出码5失败，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882130) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882146) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926357048

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志省略了关键错误段，仅显示artifact上传和清理正常。退出码5表示unittest有errors，最可能是setUpClass中sglang server启动失败（host OOM/SIGKILL），需查看完整日志中的Traceback确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882130

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 可见日志仅为 runner 初始化、action 下载、artifact 上传和清理阶段，均正常完成；中间省略部分才包含测试执行与真实报错（如 setUpClass 中 server 启动失败），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882146

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926357020) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882142) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48768458094/job/149926882249) |


## [Run #48766606951](https://github.com/sgl-project/sglang/actions/runs/48766606951)
- **分支**: `perf-grouped-decode-constant-split-bounds`
- **总耗时**: 5.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48766606951

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48766606951/job/149920697152) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以确认是 setUpClass 阶段 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48766606951/job/149920697152

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48766606951/job/149920697222) |


## [Run #48764404860](https://github.com/sgl-project/sglang/actions/runs/48764404860)
- **分支**: `pd-prefill-transfer-timeout`
- **总耗时**: 13.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48764404860

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48764404860/job/149912547607) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48764404860/job/149912547607

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764404860/job/149912547648) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764404860/job/149912980790) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764404860/job/149912980823) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764404860/job/149912980865) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764404860/job/149912980901) |


## [Run #48764392441](https://github.com/sgl-project/sglang/actions/runs/48764392441)
- **分支**: `fix/toolcall-natural-stop-and-anthropic-no-empty-fallback`
- **总耗时**: 16.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48764392441

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912484839) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。该用例失败原因需查看其 Traceback，可能为 worker 生命周期相关断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912484839

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912484946) |
| sgl-router-build-aarch64 / Build sgl-router | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912595327) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912938014) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912938022) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912938085) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48764392441/job/149912938285) |


## [Run #48761136895](https://github.com/sgl-project/sglang/actions/runs/48761136895)
- **分支**: `feat/minimax-vit-linear-torch`
- **总耗时**: 13.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48761136895

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48761136895/job/150056151115) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48761136895/job/150056151115

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48761136895/job/150056151076) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48761136895/job/150056655288) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48761136895/job/150056655320) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48761136895/job/150056655415) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48761136895/job/150056655508) |


## [Run #48760538072](https://github.com/sgl-project/sglang/actions/runs/48760538072)
- **分支**: `feat/amazon-ergo-wave2a-host-experts`
- **总耗时**: 14.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48760538072

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48760538072/job/149900183792) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760538072/job/149900607908) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760538072/job/149900607975) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760538072/job/149900608068) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760538072/job/149900608101) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48760538072/job/149900183792





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48760538072/job/149900183859) |


## [Run #48760509585](https://github.com/sgl-project/sglang/actions/runs/48760509585)
- **分支**: `qiaolin/qwen4-split-serving`
- **总耗时**: 14.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48760509585

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48760509585/job/149900106750) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760509585/job/149900552502) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760509585/job/149900552527) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760509585/job/149900552541) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48760509585/job/149900552615) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48760509585/job/149900106750





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48760509585/job/149900118925) |


## [Run #48759121570](https://github.com/sgl-project/sglang/actions/runs/48759121570)
- **分支**: `oss-sync-319b3a0602`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48759121570

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48759121570/job/149901666468) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48759121570/job/149901666468

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48759121570/job/149901666521) |


## [Run #48756993525](https://github.com/sgl-project/sglang/actions/runs/48756993525)
- **分支**: `watermark-spec-verify`
- **总耗时**: 35.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756993525

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149887255715) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149888194048) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149888194052) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149888194090) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149888194098) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149888194128) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149888194254) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束，需查看该用例的 Traceback 定位具体错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149887255715







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756993525/job/149887255790) |


## [Run #48756593246](https://github.com/sgl-project/sglang/actions/runs/48756593246)
- **分支**: `mxfp_ar`
- **总耗时**: 7.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756593246

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756593246/job/149885789390) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756593246/job/149886224242) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756593246/job/149886224265) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756593246/job/149886224313) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756593246/job/149886224371) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756593246/job/149885789390





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756593246/job/149885802197) |


## [Run #48756355314](https://github.com/sgl-project/sglang/actions/runs/48756355314)
- **分支**: `split50156/mamba-park-tracking-slot`
- **总耗时**: 22.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756355314

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756355314/job/149884964066) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756355314/job/149885352332) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756355314/job/149885352336) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 2.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756355314/job/149885352493) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756355314/job/149885352535) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出，以确认是 setUpClass 阶段 server 启动失败还是断言失败。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756355314/job/149884964066





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756355314/job/149884964172) |


## [Run #48756222587](https://github.com/sgl-project/sglang/actions/runs/48756222587)
- **分支**: `up/symm-mem-ar-cap`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756222587

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756222587/job/149884529696) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false，其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756222587/job/149884529696

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756222587/job/149884529749) |


## [Run #48756218974](https://github.com/sgl-project/sglang/actions/runs/48756218974)
- **分支**: `up/megamoe-fused-routing`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756218974

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756218974/job/149884485657) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756218974/job/149884485657

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756218974/job/149884485772) |


## [Run #48756207367](https://github.com/sgl-project/sglang/actions/runs/48756207367)
- **分支**: `up/dspark-topp-plain-radix`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756207367

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756207367/job/149884434654) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756207367/job/149884434654

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756207367/job/149884440109) |


## [Run #48756203628](https://github.com/sgl-project/sglang/actions/runs/48756203628)
- **分支**: `opt/mxfp4_w4a8`
- **总耗时**: 19.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756203628

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756203628/job/149884414130) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756203628/job/149884836067) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756203628/job/149884836085) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756203628/job/149884836090) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756203628/job/149884836145) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例在 worker 生命周期相关逻辑上失败，需查看该用例的 Traceback 定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756203628/job/149884414130





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756203628/job/149884414312) |


## [Run #48756165218](https://github.com/sgl-project/sglang/actions/runs/48756165218)
- **分支**: `opt/glm5.3/silu_and_mul_clamp_cpu`
- **总耗时**: 14.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756165218

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.0min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756165218/job/149884279801) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756165218/job/149884763007) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756165218/job/149884763058) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756165218/job/149884763092) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48756165218/job/149884763225) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以确认是 setUpClass 中 server 启动失败还是断言失败。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756165218/job/149884279801





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756165218/job/149884294518) |


## [Run #48756149851](https://github.com/sgl-project/sglang/actions/runs/48756149851)
- **分支**: `opt/glm5.3/fused_rmsnorm_gated_cpu`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48756149851

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48756149851/job/149884244200) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48756149851/job/149884244200

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48756149851/job/149884244212) |


## [Run #48755804575](https://github.com/sgl-project/sglang/actions/runs/48755804575)
- **分支**: `split50156/mamba-host-only-concurrent-fetch`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48755804575

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755804575/job/149883063690) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因，可能是 worker 生命周期相关的断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48755804575/job/149883063690

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755804575/job/149883063630) |


## [Run #48755759322](https://github.com/sgl-project/sglang/actions/runs/48755759322)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 12.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48755759322

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755759322/job/149901339679) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755759322/job/149901340790) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755759322/job/149901340800) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755759322/job/149901340856) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755759322/job/149901340871) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48755759322/job/149901339679





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755759322/job/149901342115) |


## [Run #48755021122](https://github.com/sgl-project/sglang/actions/runs/48755021122)
- **分支**: `feat/arch35-packed-c8-sparse-kv`
- **总耗时**: 97.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48755021122

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293561) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293612) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293621) |
| multimodal-gen-test-4-npu-a3 (0) | 65.2min | 环境问题 | 日志片段未显示具体错误，但作业以退出码5失败，疑似setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786096) |
| extra-c-acc-test-2-npu-a3 / extra-c-acc-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786967) |




- **multimodal-gen-test-4-npu-a3 (0)**: 日志仅含runner初始化、artifact上传与清理，无Traceback/RuntimeError等真实错误信息；按背景知识退出码5多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看省略的中间日志确认。
  - 失败用例: minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu, minimax_h3_t2va_2npu
  链接: https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786096


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149887318182) |
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149887318273) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293466) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293499) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293515) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293559) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 24.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149888293595) |
| multimodal-gen-test-1-npu-a3 (1) | 18.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786050) |
| multimodal-gen-test-4-npu-a3 (1) | 28.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786069) |
| multimodal-gen-test-1-npu-a3 (0) | 16.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786139) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (0) | 15.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786673) |
| extra-c-perf-test-2-npu-a3 / extra-c-perf-test-2-npu-a3 (0) | 27.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786705) |
| extra-c-acc-test-16-npu-a3 / extra-c-acc-test-16-npu-a3 (1) | 21.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786721) |
| extra-c-perf-test-16-npu-a3 / extra-c-perf-test-16-npu-a3 (0) | 18.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48755021122/job/149889786795) |


## [Run #48754856005](https://github.com/sgl-project/sglang/actions/runs/48754856005)
- **分支**: `split50156/mrope-text-device-positions`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754856005

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754856005/job/149879790652) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754856005/job/149879790652

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754856005/job/149879790672) |


## [Run #48754845016](https://github.com/sgl-project/sglang/actions/runs/48754845016)
- **分支**: `split50156/graph-input-copy-plan`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754845016

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754845016/job/149879751014) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754845016/job/149880125592) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754845016/job/149880125699) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754845016/job/149880125734) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754845016/job/149880125763) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754845016/job/149879751014





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754845016/job/149879751343) |


## [Run #48754832724](https://github.com/sgl-project/sglang/actions/runs/48754832724)
- **分支**: `split50156/top-p-mass-split`
- **总耗时**: 19.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754832724

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754832724/job/149879709288) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754832724/job/149880115846) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754832724/job/149880115860) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754832724/job/149880115893) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754832724/job/149880116037) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754832724/job/149879709288





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754832724/job/149879723672) |


## [Run #48754826509](https://github.com/sgl-project/sglang/actions/runs/48754826509)
- **分支**: `split50156/gdn-tiled-commit`
- **总耗时**: 6.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754826509

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754826509/job/149879686280) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看该用例的详细输出以定位具体异常（如 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754826509/job/149879686280

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754826509/job/149879692038) |


## [Run #48754816569](https://github.com/sgl-project/sglang/actions/runs/48754816569)
- **分支**: `split50156/multi-cta-verify-sampling`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754816569

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754816569/job/149879677552) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754816569/job/149879677552

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754816569/job/149879677441) |


## [Run #48754384232](https://github.com/sgl-project/sglang/actions/runs/48754384232)
- **分支**: `flashinfer-autotune-v2-pp`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754384232

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754384232/job/149878193666) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754384232/job/149878193666

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754384232/job/149878195429) |


## [Run #48754359690](https://github.com/sgl-project/sglang/actions/runs/48754359690)
- **分支**: `kvshard/nosync-b3-tree-phases`
- **总耗时**: 21.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754359690

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754359690/job/149878125395) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754359690/job/149878509304) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754359690/job/149878509469) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754359690/job/149878509510) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48754359690/job/149878509585) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754359690/job/149878125395





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754359690/job/149878125347) |


## [Run #48754295208](https://github.com/sgl-project/sglang/actions/runs/48754295208)
- **分支**: `page-unified/4b-linker-staging`
- **总耗时**: 6.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754295208

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754295208/job/149877880720) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754295208/job/149877880720

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754295208/job/149877880631) |


## [Run #48754162808](https://github.com/sgl-project/sglang/actions/runs/48754162808)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 16.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48754162808

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48754162808/job/149877425823) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48754162808/job/149877425823

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754162808/job/149877426148) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754162808/job/149877822533) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754162808/job/149877822559) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754162808/job/149877822746) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48754162808/job/149877822888) |


## [Run #48753755170](https://github.com/sgl-project/sglang/actions/runs/48753755170)
- **分支**: `opt/fused_sigmoid_gating_delta_rule_update`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48753755170

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48753755170/job/149876048507) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48753755170/job/149876048507

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753755170/job/149876048431) |


## [Run #48753457948](https://github.com/sgl-project/sglang/actions/runs/48753457948)
- **分支**: `kevin/amd-rocm-runtime-defaults`
- **总耗时**: 14.7min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48753457948

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48753457948/job/149875026788) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48753457948/job/149875497842) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48753457948/job/149875026788


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753457948/job/149875053848) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753457948/job/149875497770) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753457948/job/149875497866) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753457948/job/149875497882) |


## [Run #48753253331](https://github.com/sgl-project/sglang/actions/runs/48753253331)
- **分支**: `feat/43133-required-plugins`
- **总耗时**: 11.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48753253331

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48753253331/job/149874370758) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48753253331/job/149874772721) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48753253331/job/149874772763) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48753253331/job/149874370758



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753253331/job/149874370803) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753253331/job/149874772692) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48753253331/job/149874772736) |


## [Run #48752678295](https://github.com/sgl-project/sglang/actions/runs/48752678295)
- **分支**: `hicache-queued-backups`
- **总耗时**: 10.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48752678295

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48752678295/job/149872344171) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48752678295/job/149872750337) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48752678295/job/149872750370) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48752678295/job/149872750372) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位是 setUpClass 中 server 启动失败还是断言失败。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48752678295/job/149872344171




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48752678295/job/149872347520) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48752678295/job/149872750286) |


## [Run #48751166756](https://github.com/sgl-project/sglang/actions/runs/48751166756)
- **分支**: `asyncpp-pp-profiler-host-sends`
- **总耗时**: 7.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48751166756

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48751166756/job/149867233019) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48751166756/job/149867233019

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48751166756/job/149867233071) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48751166756/job/149867597090) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48751166756/job/149867597140) |


## [Run #48750877175](https://github.com/sgl-project/sglang/actions/runs/48750877175)
- **分支**: `mick/vit-sdpa-equal-segments`
- **总耗时**: 6.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750877175

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750877175/job/150093146059) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750877175/job/150093146059

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750877175/job/150093180817) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750877175/job/150093652101) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750877175/job/150093652209) |


## [Run #48750696278](https://github.com/sgl-project/sglang/actions/runs/48750696278)
- **分支**: `feat/arch35-packed-c8-sparse-kv`
- **总耗时**: 35.6min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750696278

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868201409) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 33.6min | 其他 | 日志片段未包含实际测试失败的错误信息，仅显示产物上传与清理成功。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671570) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868201409

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志为作业准备、artifact 上传和 post-job 清理阶段，均正常完成，未出现 Traceback/RuntimeError 或退出码 5 的上下文，无法定位具体失败原因，需查看省略的中间测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671570

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868201354) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 18.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671490) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671509) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671581) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 15.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671634) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671637) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 23.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868671662) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 16.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750696278/job/149868672024) |


## [Run #48750643973](https://github.com/sgl-project/sglang/actions/runs/48750643973)
- **分支**: `deterministic-dsa-prefill-chunk-grid`
- **总耗时**: 14.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750643973

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750643973/job/149969839221) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750643973/job/149969839221

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750643973/job/149969839145) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750643973/job/149970254565) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750643973/job/149970254588) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750643973/job/149970254624) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750643973/job/149970254666) |


## [Run #48750627894](https://github.com/sgl-project/sglang/actions/runs/48750627894)
- **分支**: `rocm-deterministic-moe-config-gfx950`
- **总耗时**: 15.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750627894

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750627894/job/149956413729) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750627894/job/149956413729

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750627894/job/149956413677) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750627894/job/149956778349) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750627894/job/149956778384) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750627894/job/149956778436) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750627894/job/149956778471) |


## [Run #48750617915](https://github.com/sgl-project/sglang/actions/runs/48750617915)
- **分支**: `rocm-deterministic-aiter-mxfp4-moe`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750617915

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750617915/job/149956282838) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750617915/job/149956282838

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750617915/job/149956282854) |


## [Run #48750610519](https://github.com/sgl-project/sglang/actions/runs/48750610519)
- **分支**: `deterministic-dsa-kpool-topk`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750610519

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750610519/job/149956139945) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750610519/job/149956139945

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750610519/job/149956139913) |


## [Run #48750600342](https://github.com/sgl-project/sglang/actions/runs/48750600342)
- **分支**: `rocm-deterministic-allow-dsa`
- **总耗时**: 14.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750600342

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750600342/job/149955947831) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 3 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体 Traceback 被省略，需查看该用例日志确认是 setUpClass 阶段 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750600342/job/149955947831

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750600342/job/149955962320) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750600342/job/149956366221) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750600342/job/149956366256) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750600342/job/149956366282) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750600342/job/149956366322) |


## [Run #48750493113](https://github.com/sgl-project/sglang/actions/runs/48750493113)
- **分支**: `megakernel-dp-binding`
- **总耗时**: 15.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48750493113

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48750493113/job/149867778894) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48750493113/job/149867778894

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750493113/job/149867778994) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750493113/job/149868187661) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750493113/job/149868187779) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750493113/job/149868187787) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48750493113/job/149868187892) |


## [Run #48749997288](https://github.com/sgl-project/sglang/actions/runs/48749997288)
- **分支**: `qiaolin/qwen4-split-serving`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48749997288

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749997288/job/149863326716) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749997288/job/149863702290) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749997288/job/149863702314) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.7min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749997288/job/149863702389) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749997288/job/149863702448) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败原因需查看其 Traceback，可能为 worker 生命周期相关断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48749997288/job/149863326716





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749997288/job/149863332526) |


## [Run #48749497926](https://github.com/sgl-project/sglang/actions/runs/48749497926)
- **分支**: `pr-flashinfer-tactic-pins`
- **总耗时**: 6.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48749497926

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749497926/job/149861623940) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749497926/job/149861933702) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749497926/job/149861933720) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749497926/job/149861933836) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749497926/job/149861933843) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48749497926/job/149861623940





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749497926/job/149861623953) |


## [Run #48749476493](https://github.com/sgl-project/sglang/actions/runs/48749476493)
- **分支**: `perf/dsv4-fused-metadata-refresh`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48749476493

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749476493/job/149861558577) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48749476493/job/149861558577

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749476493/job/149861569516) |


## [Run #48749345428](https://github.com/sgl-project/sglang/actions/runs/48749345428)
- **分支**: `qwen38-ts-gdn-prefill`
- **总耗时**: 18.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48749345428

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 6.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861093079) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看该文件的具体报错（可能是 worker 生命周期相关断言或异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861093079

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861102941) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861484854) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861484870) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861484894) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749345428/job/149861484910) |


## [Run #48749102375](https://github.com/sgl-project/sglang/actions/runs/48749102375)
- **分支**: `codex/npu-fia-update-stream-fence`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48749102375

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48749102375/job/149863641713) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749102375/job/149864010386) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48749102375/job/149864010505) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48749102375/job/149863641713



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48749102375/job/149863646596) |


## [Run #48748578030](https://github.com/sgl-project/sglang/actions/runs/48748578030)
- **分支**: `feat/unified-l3-keys-draft`
- **总耗时**: 7.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48748578030

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48748578030/job/149858541135) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48748578030/job/149858973314) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48748578030/job/149858973324) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48748578030/job/149858973326) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48748578030/job/149858973384) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48748578030/job/149858541135





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48748578030/job/149858541107) |


## [Run #48748253937](https://github.com/sgl-project/sglang/actions/runs/48748253937)
- **分支**: `chengze/dflash-draft-verify-skip-mla`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48748253937

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48748253937/job/149857470569) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束，需查看该用例的 Traceback 以定位具体错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48748253937/job/149857470569

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48748253937/job/149857470565) |


## [Run #48748196554](https://github.com/sgl-project/sglang/actions/runs/48748196554)
- **分支**: `bcg`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48748196554

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48748196554/job/149861424419) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 3 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48748196554/job/149861424419

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48748196554/job/149861430159) |


## [Run #48748188121](https://github.com/sgl-project/sglang/actions/runs/48748188121)
- **分支**: `npu-pd-top-logprobs-tests`
- **总耗时**: 6.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48748188121

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 测试失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48748188121/job/149861462992) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48748188121/job/149861836837) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48748188121/job/149861836840) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该文件失败详情确认根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48748188121/job/149861462992



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48748188121/job/149861464967) |


## [Run #48748162665](https://github.com/sgl-project/sglang/actions/runs/48748162665)
- **分支**: `swa-ratio-raw-input`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48748162665

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48748162665/job/149861414983) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48748162665/job/149861414983

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48748162665/job/149861417971) |


## [Run #48745823883](https://github.com/sgl-project/sglang/actions/runs/48745823883)
- **分支**: `perf/dspark-host-cpu-and-bubbles`
- **总耗时**: 16.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48745823883

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48745823883/job/149849242795) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48745823883/job/149849242795

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745823883/job/149849242777) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745823883/job/149849686333) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745823883/job/149849686373) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745823883/job/149849686385) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745823883/job/149849686449) |


## [Run #48745006187](https://github.com/sgl-project/sglang/actions/runs/48745006187)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48745006187

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48745006187/job/149846536206) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48745006187/job/149846536206

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745006187/job/149846536123) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745006187/job/149846898186) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745006187/job/149846898195) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745006187/job/149846898210) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48745006187/job/149846898359) |


## [Run #48744812019](https://github.com/sgl-project/sglang/actions/runs/48744812019)
- **分支**: `kvshard/nosync-b3-tree-phases`
- **总耗时**: 14.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48744812019

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48744812019/job/149845902878) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48744812019/job/149845902878

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744812019/job/149845903006) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744812019/job/149846304469) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744812019/job/149846304507) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744812019/job/149846304564) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744812019/job/149846304574) |


## [Run #48744724868](https://github.com/sgl-project/sglang/actions/runs/48744724868)
- **分支**: `oss-sync-4428e1e23d`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48744724868

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48744724868/job/149845588384) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 5s），其余用例均通过，最终进程以 exit code 255 结束。日志省略段未给出具体 Traceback，需查看该用例的 setUpClass/server 启动错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48744724868/job/149845588384

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744724868/job/149845592324) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744724868/job/149845958156) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744724868/job/149845958218) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744724868/job/149845958266) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744724868/job/149845958347) |


## [Run #48744049400](https://github.com/sgl-project/sglang/actions/runs/48744049400)
- **分支**: `qiaolin/qwen4-split-serving`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48744049400

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48744049400/job/149843319213) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48744049400/job/149843737426) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48744049400/job/149843737449) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48744049400/job/149843737497) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48744049400/job/149843737621) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体 Traceback 被省略，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48744049400/job/149843319213





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48744049400/job/149843319239) |


## [Run #48743671251](https://github.com/sgl-project/sglang/actions/runs/48743671251)
- **分支**: `tlx-ops-gfx950-triton`
- **总耗时**: 14.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48743671251

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48743671251/job/149845069787) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48743671251/job/149845069787

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48743671251/job/149845069820) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48743671251/job/149845487634) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48743671251/job/149845487707) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48743671251/job/149845487749) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48743671251/job/149845487752) |


## [Run #48742043695](https://github.com/sgl-project/sglang/actions/runs/48742043695)
- **分支**: `mick/h3-pipeline-one-output-wait`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48742043695

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48742043695/job/149836628281) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48742043695/job/149836628281

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48742043695/job/149836628222) |


## [Run #48742040668](https://github.com/sgl-project/sglang/actions/runs/48742040668)
- **分支**: `mick/mamba-l2-prompt-end-checkpoint`
- **总耗时**: 18.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48742040668

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48742040668/job/149836580860) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48742040668/job/149836923840) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48742040668/job/149836923867) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48742040668/job/149836923879) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48742040668/job/149836923889) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48742040668/job/149836580860





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48742040668/job/149836580736) |


## [Run #48740881622](https://github.com/sgl-project/sglang/actions/runs/48740881622)
- **分支**: `qwen38-ts-hc-mix`
- **总耗时**: 24.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48740881622

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48740881622/job/149832782904) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48740881622/job/149833141228) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48740881622/job/149833141252) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48740881622/job/149833141278) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48740881622/job/149833141291) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48740881622/job/149832782904





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48740881622/job/149832787459) |


## [Run #48740191474](https://github.com/sgl-project/sglang/actions/runs/48740191474)
- **分支**: `kevin/k31-pr5-prefill-indexer-topk`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48740191474

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48740191474/job/149901334782) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48740191474/job/149901334782

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48740191474/job/149901335723) |


## [Run #48737060352](https://github.com/sgl-project/sglang/actions/runs/48737060352)
- **分支**: `bump-flashinfer-0.7.7`
- **总耗时**: 20.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48737060352

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48737060352/job/149820162006) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48737060352/job/149820459821) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48737060352/job/149820459883) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48737060352/job/149820459904) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48737060352/job/149820459905) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48737060352/job/149820162006





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48737060352/job/149820162129) |


## [Run #48735131957](https://github.com/sgl-project/sglang/actions/runs/48735131957)
- **分支**: `feat/arch35-packed-c8-sparse-kv`
- **总耗时**: 12.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48735131957

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859378788) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835366) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835380) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835477) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835491) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835508) |
| extra-b-test-16-npu-a3 / extra-b-test-16-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835543) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835567) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859835590) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败原因需查看其 Traceback，可能为 worker 生命周期相关断言或异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859378788









### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48735131957/job/149859378707) |


## [Run #48735129630](https://github.com/sgl-project/sglang/actions/runs/48735129630)
- **分支**: `perf/sm103-mhc-post-combine-norm`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48735129630

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48735129630/job/149813768168) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出确认失败原因（如 worker 生命周期断言失败或异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48735129630/job/149813768168

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48735129630/job/149813772624) |


## [Run #48734978077](https://github.com/sgl-project/sglang/actions/runs/48734978077)
- **分支**: `fix/s3-modelexpress-loader`
- **总耗时**: 14.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48734978077

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48734978077/job/150024906171) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看该用例的详细输出以定位具体异常（可能是 worker 生命周期或 server 启动相关断言失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48734978077/job/150024906171

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48734978077/job/150024906471) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48734978077/job/150025346984) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48734978077/job/150025347010) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48734978077/job/150025347042) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48734978077/job/150025347285) |


## [Run #48733035990](https://github.com/sgl-project/sglang/actions/runs/48733035990)
- **分支**: `tlx-decode-collectives`
- **总耗时**: 36.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48733035990

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48733035990/job/149809184066) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48733035990/job/149809539768) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48733035990/job/149809539816) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48733035990/job/149809184066



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48733035990/job/149809190199) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48733035990/job/149809539724) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48733035990/job/149809539756) |


## [Run #48732974978](https://github.com/sgl-project/sglang/actions/runs/48732974978)
- **分支**: `flashinfer-autotune-v2-pp`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48732974978

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48732974978/job/149806681595) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48732974978/job/149806681595

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732974978/job/149806681580) |
| sgl-router-build-aarch64 / Build sgl-router | 3.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732974978/job/149806784394) |


## [Run #48732898873](https://github.com/sgl-project/sglang/actions/runs/48732898873)
- **分支**: `pr-flashinfer-tactic-pins`
- **总耗时**: 16.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48732898873

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806408612) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806777889) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806777903) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 3 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806408612



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806410281) |
| sgl-router-build-aarch64 / Build sgl-router | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806507887) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806777861) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732898873/job/149806777948) |


## [Run #48732750833](https://github.com/sgl-project/sglang/actions/runs/48732750833)
- **分支**: `feat/unified-l3-keys-draft`
- **总耗时**: 15.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48732750833

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149805994749) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149805994749

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149805994585) |
| sgl-router-build-aarch64 / Build sgl-router | 4.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149806074890) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149806328395) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149806328415) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149806328426) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48732750833/job/149806328731) |


## [Run #48731446218](https://github.com/sgl-project/sglang/actions/runs/48731446218)
- **分支**: `qiaolin/qwen4-split-serving`
- **总耗时**: 13.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48731446218

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48731446218/job/149801705023) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48731446218/job/149801705023

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48731446218/job/149801704979) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48731446218/job/149802027728) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48731446218/job/149802027787) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48731446218/job/149802027789) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48731446218/job/149802027824) |


## [Run #48730972215](https://github.com/sgl-project/sglang/actions/runs/48730972215)
- **分支**: `feat/amazon-ergo-wave1-core`
- **总耗时**: 15.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48730972215

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48730972215/job/149800141918) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48730972215/job/149800531866) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48730972215/job/149800141918


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48730972215/job/149800141850) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48730972215/job/149800531794) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48730972215/job/149800531826) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48730972215/job/149800531829) |


## [Run #48729652178](https://github.com/sgl-project/sglang/actions/runs/48729652178)
- **分支**: `megakernel-dp-binding`
- **总耗时**: 15.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48729652178

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，进程退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48729652178/job/149796491688) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位 worker 生命周期相关错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48729652178/job/149796491688

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729652178/job/149796491687) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729652178/job/149796843156) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729652178/job/149796843175) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729652178/job/149796843182) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729652178/job/149796843200) |


## [Run #48729649767](https://github.com/sgl-project/sglang/actions/runs/48729649767)
- **分支**: `vit-tower-helpers`
- **总耗时**: 15.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48729649767

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48729649767/job/149795742619) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48729649767/job/149795742619

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729649767/job/149795752983) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729649767/job/149796085588) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729649767/job/149796085654) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729649767/job/149796085687) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729649767/job/149796085858) |


## [Run #48729460801](https://github.com/sgl-project/sglang/actions/runs/48729460801)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 6.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48729460801

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48729460801/job/149795158158) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错（可能为 worker 生命周期或 setUpClass 阶段异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48729460801/job/149795158158

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729460801/job/149795158002) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729460801/job/149795485502) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729460801/job/149795485566) |


## [Run #48729073641](https://github.com/sgl-project/sglang/actions/runs/48729073641)
- **分支**: `fix/dsv41-mhc-compile-sinkhorn-args`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48729073641

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48729073641/job/149794537680) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48729073641/job/149794537680

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729073641/job/149794537616) |


## [Run #48729028506](https://github.com/sgl-project/sglang/actions/runs/48729028506)
- **分支**: `perf/dspark-draft-slot-resolve`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48729028506

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48729028506/job/149793727360) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48729028506/job/149793727360

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48729028506/job/149793738904) |


## [Run #48728859236](https://github.com/sgl-project/sglang/actions/runs/48728859236)
- **分支**: `xpu/weekly-simple-model-enablement-2026-12-07`
- **总耗时**: 15.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48728859236

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48728859236/job/149793200665) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48728859236/job/149793200665

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48728859236/job/149793200561) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48728859236/job/149793627596) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48728859236/job/149793627615) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48728859236/job/149793627649) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48728859236/job/149793627724) |


## [Run #48726690182](https://github.com/sgl-project/sglang/actions/runs/48726690182)
- **分支**: `glm4x`
- **总耗时**: 15.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48726690182

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.0min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48726690182/job/149787130884) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false，其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48726690182/job/149787130884

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726690182/job/149787153634) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726690182/job/149787495294) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726690182/job/149787495299) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726690182/job/149787495354) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726690182/job/149787495399) |


## [Run #48726160260](https://github.com/sgl-project/sglang/actions/runs/48726160260)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 13.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48726160260

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48726160260/job/149784242941) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48726160260/job/149784242941

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726160260/job/149784248618) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726160260/job/149784579448) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726160260/job/149784579514) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726160260/job/149784579610) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48726160260/job/149784579618) |


## [Run #48724953384](https://github.com/sgl-project/sglang/actions/runs/48724953384)
- **分支**: `amd/minimax-sparse-prefill-gfx942`
- **总耗时**: 6.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48724953384

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48724953384/job/149813384878) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，进程最终以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48724953384/job/149813384878

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48724953384/job/149813384864) |


## [Run #48724741410](https://github.com/sgl-project/sglang/actions/runs/48724741410)
- **分支**: `mxfp_ar`
- **总耗时**: 13.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48724741410

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48724741410/job/149780172634) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48724741410/job/149780172634

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48724741410/job/149780172457) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48724741410/job/149780526312) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48724741410/job/149780526333) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48724741410/job/149780526356) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48724741410/job/149780526367) |


## [Run #48723997669](https://github.com/sgl-project/sglang/actions/runs/48723997669)
- **分支**: `hicache-queued-backups`
- **总耗时**: 14.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48723997669

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48723997669/job/149777172696) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48723997669/job/149777172696

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48723997669/job/149777172654) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48723997669/job/149777498948) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48723997669/job/149777498979) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48723997669/job/149777499009) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48723997669/job/149777499100) |


## [Run #48722297977](https://github.com/sgl-project/sglang/actions/runs/48722297977)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 13.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48722297977

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771619345) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | 环境问题 | 宿主机内存不足，host 内存分配失败，server 崩溃/被杀 | [job link](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771964526) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771619345

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志命中 host 内存分配失败（'Malloc pin memory failed' 或 'rtsMallocHost ... out of memory'）：server 各 TP/EP 调度器因 host OOM 同时异常退出，随后被 SIGKILL（exit -9/137）。常见于同一作业内多个用例连跑、前一用例资源未完全释放，需检查 runner 内存水位与用例间清理
  - 失败用例: npu_tp1_bf16.py, npu_tp1_bf16.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771964526

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771631711) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771964498) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771964507) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48722297977/job/149771964569) |


## [Run #48721638974](https://github.com/sgl-project/sglang/actions/runs/48721638974)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48721638974

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48721638974/job/149769404389) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48721638974/job/149769404389

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721638974/job/149769416396) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721638974/job/149769747918) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721638974/job/149769748015) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721638974/job/149769748019) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721638974/job/149769748044) |


## [Run #48721375911](https://github.com/sgl-project/sglang/actions/runs/48721375911)
- **分支**: `feat/unified-l3-keys-draft`
- **总耗时**: 16.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48721375911

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48721375911/job/149768493371) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48721375911/job/149768493371

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721375911/job/149768501514) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721375911/job/149768802618) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721375911/job/149768802707) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721375911/job/149768802716) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721375911/job/149768802744) |


## [Run #48721291132](https://github.com/sgl-project/sglang/actions/runs/48721291132)
- **分支**: `dspark-greedy-verify-tail-glue`
- **总耗时**: 14.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48721291132

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48721291132/job/149768260938) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48721291132/job/149768260938

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721291132/job/149768269422) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721291132/job/149768599702) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721291132/job/149768599739) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721291132/job/149768599765) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48721291132/job/149768599798) |


## [Run #48720373818](https://github.com/sgl-project/sglang/actions/runs/48720373818)
- **分支**: `perf/dsv4-fused-metadata-refresh`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48720373818

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48720373818/job/149765228082) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48720373818/job/149765228082

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48720373818/job/149765228114) |


## [Run #48719226628](https://github.com/sgl-project/sglang/actions/runs/48719226628)
- **分支**: `feat/router-load-based-adaptive`
- **总耗时**: 10.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48719226628

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48719226628/job/149761462221) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48719226628/job/149761834235) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48719226628/job/149761834341) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48719226628/job/149761834580) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48719226628/job/149761462221




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48719226628/job/149761462281) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48719226628/job/149761834448) |


## [Run #48719154762](https://github.com/sgl-project/sglang/actions/runs/48719154762)
- **分支**: `feat/supernode-l1-kv-sharing-linker`
- **总耗时**: 14.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48719154762

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48719154762/job/149761179884) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48719154762/job/149761179884

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48719154762/job/149761199046) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48719154762/job/149761561074) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48719154762/job/149761561099) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48719154762/job/149761561187) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48719154762/job/149761561211) |


## [Run #48718293436](https://github.com/sgl-project/sglang/actions/runs/48718293436)
- **分支**: `mick/h3-pipeline-one-output-wait`
- **总耗时**: 5.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48718293436

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48718293436/job/149758363602) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48718293436/job/149758363602

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48718293436/job/149758363679) |


## [Run #48715853364](https://github.com/sgl-project/sglang/actions/runs/48715853364)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 13.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48715853364

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48715853364/job/149750232810) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错（可能是 worker 生命周期或 server 启动异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48715853364/job/149750232810

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48715853364/job/149750232733) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48715853364/job/149750552725) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48715853364/job/149750552728) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48715853364/job/149750552755) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48715853364/job/149750552776) |


## [Run #48714936828](https://github.com/sgl-project/sglang/actions/runs/48714936828)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 14.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48714936828

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48714936828/job/149747209282) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 3 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因（可能是 worker 生命周期相关的断言或异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48714936828/job/149747209282

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714936828/job/149747225402) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714936828/job/149747586303) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714936828/job/149747586305) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714936828/job/149747586311) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714936828/job/149747586345) |


## [Run #48714874174](https://github.com/sgl-project/sglang/actions/runs/48714874174)
- **分支**: `weight-cache/daemon-config-prep`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48714874174

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48714874174/job/149747002809) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48714874174/job/149747002809

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714874174/job/149747002722) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714874174/job/149747284616) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714874174/job/149747284667) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714874174/job/149747284677) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48714874174/job/149747284681) |


## [Run #48713865919](https://github.com/sgl-project/sglang/actions/runs/48713865919)
- **分支**: `kvshard/nosync-b3-tree-phases`
- **总耗时**: 16.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48713865919

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48713865919/job/149743682557) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48713865919/job/149743682557

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48713865919/job/149743682553) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48713865919/job/149743970390) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48713865919/job/149743970413) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48713865919/job/149743970465) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48713865919/job/149743970495) |


## [Run #48712084733](https://github.com/sgl-project/sglang/actions/runs/48712084733)
- **分支**: `feat/npu-paged-experts`
- **总耗时**: 13.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48712084733

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48712084733/job/149786111061) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48712084733/job/149786111061

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48712084733/job/149786111076) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48712084733/job/149786399817) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48712084733/job/149786399825) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48712084733/job/149786399863) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48712084733/job/149786400077) |


## [Run #48711646529](https://github.com/sgl-project/sglang/actions/runs/48711646529)
- **分支**: `rocm-33951-gptq-int4-load-main`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48711646529

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48711646529/job/149778274475) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48711646529/job/149778274475

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48711646529/job/149778276562) |


## [Run #48710484185](https://github.com/sgl-project/sglang/actions/runs/48710484185)
- **分支**: `pr/muse-gfx1250-next`
- **总耗时**: 15.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48710484185

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48710484185/job/149732422901) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48710484185/job/149732803428) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48710484185/job/149732422901


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48710484185/job/149732430357) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48710484185/job/149732803105) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48710484185/job/149732803127) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48710484185/job/149732803150) |


## [Run #48709967579](https://github.com/sgl-project/sglang/actions/runs/48709967579)
- **分支**: `feat/router-load-based-adaptive`
- **总耗时**: 13.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48709967579

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48709967579/job/149730702852) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以确认是 setUpClass 阶段 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48709967579/job/149730702852

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709967579/job/149730702935) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709967579/job/149731034092) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709967579/job/149731034097) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709967579/job/149731034101) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709967579/job/149731034112) |


## [Run #48709807659](https://github.com/sgl-project/sglang/actions/runs/48709807659)
- **分支**: `feat/supernode-l1-kv-sharing-linker`
- **总耗时**: 14.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48709807659

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48709807659/job/149730152307) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false，其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48709807659/job/149730152307

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709807659/job/149730152403) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709807659/job/149730486104) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709807659/job/149730486178) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709807659/job/149730486189) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48709807659/job/149730486294) |


## [Run #48707681656](https://github.com/sgl-project/sglang/actions/runs/48707681656)
- **分支**: `xpu-p1-model-fixes`
- **总耗时**: 8.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48707681656

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48707681656/job/149723146998) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48707681656/job/149723146998

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48707681656/job/149723146819) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48707681656/job/149723439946) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48707681656/job/149723439958) |


## [Run #48707442488](https://github.com/sgl-project/sglang/actions/runs/48707442488)
- **分支**: `feat/router-load-based-adaptive`
- **总耗时**: 6.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48707442488

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722261993) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722561044) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722561079) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722561124) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722561133) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以确认是 setUpClass 阶段 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722261993





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722264060) |
| sgl-router-build-aarch64 / Build sgl-router | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48707442488/job/149722347477) |


## [Run #48707120429](https://github.com/sgl-project/sglang/actions/runs/48707120429)
- **分支**: `qiaolin/qwen4-split-serving`
- **总耗时**: 10.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48707120429

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48707120429/job/149721173173) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707120429/job/149721506258) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707120429/job/149721506293) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707120429/job/149721506306) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48707120429/job/149721506355) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48707120429/job/149721173173





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48707120429/job/149721173249) |


## [Run #48705803209](https://github.com/sgl-project/sglang/actions/runs/48705803209)
- **分支**: `junlin/pr-w4a8-shared-execution`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48705803209

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48705803209/job/149716765501) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48705803209/job/149716765501

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48705803209/job/149716783051) |


## [Run #48705098540](https://github.com/sgl-project/sglang/actions/runs/48705098540)
- **分支**: `split50156/mamba-park-tracking-slot`
- **总耗时**: 14.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48705098540

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48705098540/job/149714338112) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48705098540/job/149714653982) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48705098540/job/149714653986) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48705098540/job/149714654042) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48705098540/job/149714654048) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48705098540/job/149714338112





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48705098540/job/149714338237) |


## [Run #48703935668](https://github.com/sgl-project/sglang/actions/runs/48703935668)
- **分支**: `dsv41-a5-graph`
- **总耗时**: 9.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48703935668

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48703935668/job/149796320719) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 6 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体 Traceback 在省略的日志中，需查看该用例输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48703935668/job/149796320719

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703935668/job/149796320736) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703935668/job/149796644257) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703935668/job/149796644259) |


## [Run #48703861246](https://github.com/sgl-project/sglang/actions/runs/48703861246)
- **分支**: `split50156/top-p-mass-split`
- **总耗时**: 24.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48703861246

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48703861246/job/149710099891) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48703861246/job/149710395174) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48703861246/job/149710395206) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48703861246/job/149710395226) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48703861246/job/149710395307) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48703861246/job/149710099891





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703861246/job/149710112772) |


## [Run #48703560762](https://github.com/sgl-project/sglang/actions/runs/48703560762)
- **分支**: `oss-sync-319b3a0602`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48703560762

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48703560762/job/149709104517) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48703560762/job/149709104517

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703560762/job/149709119680) |


## [Run #48703278211](https://github.com/sgl-project/sglang/actions/runs/48703278211)
- **分支**: `bump-flashinfer-0.7.7`
- **总耗时**: 11.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48703278211

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48703278211/job/149708135019) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48703278211/job/149708921498) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48703278211/job/149708921527) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48703278211/job/149708135019



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703278211/job/149708134982) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703278211/job/149708921522) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703278211/job/149708921607) |


## [Run #48703271644](https://github.com/sgl-project/sglang/actions/runs/48703271644)
- **分支**: `split50156/graph-input-copy-plan`
- **总耗时**: 18.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48703271644

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 6.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48703271644/job/149708131594) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48703271644/job/149708131594

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703271644/job/149708131596) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703271644/job/149708937172) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703271644/job/149708937237) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703271644/job/149708937258) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703271644/job/149708937274) |


## [Run #48703270424](https://github.com/sgl-project/sglang/actions/runs/48703270424)
- **分支**: `split50156/mrope-text-device-positions`
- **总耗时**: 7.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48703270424

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 6.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48703270424/job/149708080340) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因（可能是 worker 生命周期或 setUpClass 阶段异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48703270424/job/149708080340

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 1.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48703270424/job/149708080375) |


## [Run #48702271356](https://github.com/sgl-project/sglang/actions/runs/48702271356)
- **分支**: `split50156/gdn-tiled-commit`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48702271356

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48702271356/job/149704747046) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48702271356/job/149704747046

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702271356/job/149704747101) |


## [Run #48702267719](https://github.com/sgl-project/sglang/actions/runs/48702267719)
- **分支**: `split50156/multi-cta-verify-sampling`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48702267719

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48702267719/job/149704722076) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48702267719/job/149704722076

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702267719/job/149704727370) |


## [Run #48702249858](https://github.com/sgl-project/sglang/actions/runs/48702249858)
- **分支**: `hicache-queued-backups`
- **总耗时**: 12.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48702249858

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48702249858/job/149704663099) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（如 setUpClass 中 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48702249858/job/149704663099

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702249858/job/149704678627) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702249858/job/149705002516) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702249858/job/149705002611) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702249858/job/149705002620) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702249858/job/149705002684) |


## [Run #48702225773](https://github.com/sgl-project/sglang/actions/runs/48702225773)
- **分支**: `fix/xeon/cpu-topk-160-192-experts`
- **总耗时**: 5.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48702225773

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48702225773/job/149705134262) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48702225773/job/149705134262

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48702225773/job/149705139713) |


## [Run #48701542093](https://github.com/sgl-project/sglang/actions/runs/48701542093)
- **分支**: `qfv/spec-token-freq-pgo`
- **总耗时**: 12.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48701542093

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48701542093/job/149702291512) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48701542093/job/149702291512

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48701542093/job/149702291518) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48701542093/job/149702602819) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48701542093/job/149702602840) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48701542093/job/149702602866) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48701542093/job/149702602869) |


## [Run #48701523966](https://github.com/sgl-project/sglang/actions/runs/48701523966)
- **分支**: `npu-unit-tests`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48701523966

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48701523966/job/149709759565) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48701523966/job/149709759565

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48701523966/job/149709771141) |


## [Run #48701230703](https://github.com/sgl-project/sglang/actions/runs/48701230703)
- **分支**: `followup/lora-moe-route-overlap`
- **总耗时**: 5.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48701230703

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48701230703/job/149701278151) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例的详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48701230703/job/149701278151

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48701230703/job/149701285539) |


## [Run #48700867471](https://github.com/sgl-project/sglang/actions/runs/48700867471)
- **分支**: `upstream/fix/xeon/step35-step37-flash-cpu-11_24`
- **总耗时**: 6.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48700867471

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48700867471/job/149704904322) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过；该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48700867471/job/149704904322

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48700867471/job/149704904356) |


## [Run #48700515447](https://github.com/sgl-project/sglang/actions/runs/48700515447)
- **分支**: `deps/transformers-5-21`
- **总耗时**: 7.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48700515447

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149698844515) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149699257790) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149699257797) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149699257946) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149699257964) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149699257970) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149699257989) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位是 setUpClass 中 server 启动失败还是断言失败。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149698844515







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48700515447/job/149698844574) |


## [Run #48698932501](https://github.com/sgl-project/sglang/actions/runs/48698932501)
- **分支**: `pr-flashinfer-tactic-pins`
- **总耗时**: 16.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48698932501

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48698932501/job/149693465985) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48698932501/job/149693465985

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48698932501/job/149693466064) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 9.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48698932501/job/149693739361) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48698932501/job/149693739381) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 9.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48698932501/job/149693739414) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 14.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48698932501/job/149693739448) |


## [Run #48698373688](https://github.com/sgl-project/sglang/actions/runs/48698373688)
- **分支**: `followup/lora-moe-route-overlap`
- **总耗时**: 5.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48698373688

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48698373688/job/149691559944) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位 worker 生命周期相关错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48698373688/job/149691559944

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48698373688/job/149691560042) |


## [Run #48698246519](https://github.com/sgl-project/sglang/actions/runs/48698246519)
- **分支**: `dev/dlal/platform-profiler`
- **总耗时**: 9.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48698246519

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.9min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48698246519/job/149691135368) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.5min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48698246519/job/149691497529) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48698246519/job/149691497552) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48698246519/job/149691497560) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48698246519/job/149691497576) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过；该用例失败使进程以退出码 255 结束，需查看该用例的 Traceback 定位具体错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48698246519/job/149691135368





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48698246519/job/149691135288) |


## [Run #48695991087](https://github.com/sgl-project/sglang/actions/runs/48695991087)
- **分支**: `xpu/weekly-simple-model-enablement-2026-12-07`
- **总耗时**: 13.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48695991087

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48695991087/job/149683366302) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体原因需查看其 Traceback，日志省略部分未显示。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48695991087/job/149683366302

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695991087/job/149683366273) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695991087/job/149683820518) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695991087/job/149683820533) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695991087/job/149683820634) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695991087/job/149683820806) |


## [Run #48695587405](https://github.com/sgl-project/sglang/actions/runs/48695587405)
- **分支**: `mick/diffusion-qwen3vl-srt-only`
- **总耗时**: 5.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48695587405

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48695587405/job/149681980530) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 5s），其余用例均通过；该用例失败使进程以退出码 255 结束。日志未给出具体 Traceback，需查看该用例详细输出定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48695587405/job/149681980530

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695587405/job/149681980569) |


## [Run #48695017490](https://github.com/sgl-project/sglang/actions/runs/48695017490)
- **分支**: `qfv/spec-token-freq-pgo`
- **总耗时**: 14.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48695017490

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48695017490/job/149680033553) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48695017490/job/149680033553

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695017490/job/149680033581) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695017490/job/149680416770) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695017490/job/149680416797) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695017490/job/149680416858) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48695017490/job/149680417172) |


## [Run #48694903240](https://github.com/sgl-project/sglang/actions/runs/48694903240)
- **分支**: `followup/lora-moe-route-overlap`
- **总耗时**: 6.3min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694903240

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694903240/job/149679624082) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694903240/job/149679624082

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694903240/job/149679628278) |


## [Run #48694737017](https://github.com/sgl-project/sglang/actions/runs/48694737017)
- **分支**: `opt/glm5.3/silu_and_mul_clamp_cpu`
- **总耗时**: 13.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694737017

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.1min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，进程退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694737017/job/149679080087) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常（可能是 worker 生命周期相关断言或 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694737017/job/149679080087

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694737017/job/149679080160) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694737017/job/149679425497) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694737017/job/149679425527) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 12.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694737017/job/149679425555) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694737017/job/149679425645) |


## [Run #48694670144](https://github.com/sgl-project/sglang/actions/runs/48694670144)
- **分支**: `opt/glm5.3/fused_rmsnorm_gated_cpu`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694670144

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694670144/job/149678872032) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看完整日志确认具体异常（可能是 worker 生命周期或 server 启动相关错误）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694670144/job/149678872032

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694670144/job/149678871895) |


## [Run #48694491738](https://github.com/sgl-project/sglang/actions/runs/48694491738)
- **分支**: `weight-cache/daemon-config-prep`
- **总耗时**: 15.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694491738

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.3min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694491738/job/149678393739) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694491738/job/149678393739

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694491738/job/149678393730) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694491738/job/149678767506) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694491738/job/149678767535) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694491738/job/149678767576) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694491738/job/149678767582) |


## [Run #48694408815](https://github.com/sgl-project/sglang/actions/runs/48694408815)
- **分支**: `nemotron-enable`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694408815

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.4min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694408815/job/149678004157) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看该文件的具体报错（可能为 worker 生命周期相关断言或异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694408815/job/149678004157

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694408815/job/149678004205) |


## [Run #48694318064](https://github.com/sgl-project/sglang/actions/runs/48694318064)
- **分支**: `mxfp_ar`
- **总耗时**: 12.6min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694318064

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694318064/job/149677715113) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694318064/job/149678089015) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694318064/job/149678089032) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694318064/job/149678089079) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例输出以确认是 setUpClass 阶段 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694318064/job/149677715113




### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694318064/job/149677715197) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694318064/job/149678089022) |


## [Run #48694208012](https://github.com/sgl-project/sglang/actions/runs/48694208012)
- **分支**: `siju/xpu-pp-long-context`
- **总耗时**: 5.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694208012

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 3.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694208012/job/149677306216) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694208012/job/149677658170) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694208012/job/149677658174) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.3min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694208012/job/149677658215) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694208012/job/149677658456) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看其详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694208012/job/149677306216





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694208012/job/149677312924) |


## [Run #48694102477](https://github.com/sgl-project/sglang/actions/runs/48694102477)
- **分支**: `fix/xpu-weight-sync-shm-fallback`
- **总耗时**: 6.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694102477

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694102477/job/149676974896) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694102477/job/149677320483) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694102477/job/149677320506) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的 Traceback，需查看该用例的详细输出以定位具体异常（可能是 worker 生命周期相关的断言或异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694102477/job/149676974896



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694102477/job/149676998709) |


## [Run #48694088539](https://github.com/sgl-project/sglang/actions/runs/48694088539)
- **分支**: `siju/xpu-sampler-masked-fill`
- **总耗时**: 5.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694088539

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694088539/job/149676968261) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false，其余用例均通过，该用例失败使进程以退出码 255 结束。日志省略了具体 Traceback，需查看该用例的详细报错（可能为 setUpClass 阶段 server 启动失败）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694088539/job/149676968261

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694088539/job/149676968152) |


## [Run #48694063501](https://github.com/sgl-project/sglang/actions/runs/48694063501)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 6.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48694063501

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48694063501/job/149676749616) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694063501/job/149677087483) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694063501/job/149677087561) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.4min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694063501/job/149677087584) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.1min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48694063501/job/149677087615) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 5 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因（可能是 worker 生命周期相关断言或异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48694063501/job/149676749616





### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48694063501/job/149676749594) |


## [Run #48693977670](https://github.com/sgl-project/sglang/actions/runs/48693977670)
- **分支**: `fix/xpu-compressed-tensors-wna16-triton-moe`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48693977670

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.8min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48693977670/job/149676959471) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48693977670/job/149677287771) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48693977670/job/149677287775) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48693977670/job/149676959471



### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48693977670/job/149676959381) |


## [Run #48693078871](https://github.com/sgl-project/sglang/actions/runs/48693078871)
- **分支**: `pr/muse-gfx1250-next`
- **总耗时**: 15.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48693078871

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48693078871/job/149673394364) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48693078871/job/149673394364

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48693078871/job/149673394263) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48693078871/job/149673720996) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48693078871/job/149673721021) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48693078871/job/149673721026) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 9.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48693078871/job/149673721072) |


## [Run #48692626303](https://github.com/sgl-project/sglang/actions/runs/48692626303)
- **分支**: `exp/npu-dsa-token-dcp-pd`
- **总耗时**: 31.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48692626303

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678370384) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位根因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678370384

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678378903) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804332) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804372) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 5.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804422) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 13.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804429) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 25.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804461) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 12.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804486) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 28.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692626303/job/149678804545) |


## [Run #48692613545](https://github.com/sgl-project/sglang/actions/runs/48692613545)
- **分支**: `oss-sync-eae08c92f3`
- **总耗时**: 6.1min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48692613545

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.2min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48692613545/job/149671824746) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。该用例失败的具体 Traceback 未在日志片段中给出，需查看该用例的详细输出以定位原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48692613545/job/149671824746

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692613545/job/149671847194) |


## [Run #48692260237](https://github.com/sgl-project/sglang/actions/runs/48692260237)
- **分支**: `weight-snapshot/loader-interface`
- **总耗时**: 17.2min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48692260237

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.0min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48692260237/job/149670601715) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48692260237/job/149670601715

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692260237/job/149670601664) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 15.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692260237/job/149670937912) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692260237/job/149670937914) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692260237/job/149670937940) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692260237/job/149670937955) |


## [Run #48692071285](https://github.com/sgl-project/sglang/actions/runs/48692071285)
- **分支**: `page-unified/4a-kv-storage-args`
- **总耗时**: 12.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48692071285

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.7min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48692071285/job/149669952559) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位是 setUpClass 中 server 启动失败还是断言错误。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48692071285/job/149669952559

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692071285/job/149669952509) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692071285/job/149670288284) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692071285/job/149670288304) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 10.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692071285/job/149670288348) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48692071285/job/149670288447) |


## [Run #48691583226](https://github.com/sgl-project/sglang/actions/runs/48691583226)
- **分支**: `page-unified/4b-linker-staging`
- **总耗时**: 5.9min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48691583226

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 5.0min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48691583226/job/149668287364) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志未给出该用例的 Traceback，需查看该用例详细输出以定位具体异常。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48691583226/job/149668287364

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48691583226/job/149668290210) |


## [Run #48691108347](https://github.com/sgl-project/sglang/actions/runs/48691108347)
- **分支**: `refactor/logits-layout-contract`
- **总耗时**: 13.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48691108347

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.5min | 代码错误 | 单元测试 test_dspark_npu_worker_lifecycle.py 失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48691108347/job/149666786450) |

- **extra-a-test-npu**: TIMINGS 显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以退出码 255 结束。日志省略了该用例的 Traceback，需查看该文件的具体报错（可能是 worker 生命周期断言失败或 setUpClass 异常）。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48691108347/job/149666786450

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48691108347/job/149666795401) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 5.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48691108347/job/149667194164) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48691108347/job/149667194180) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48691108347/job/149667194228) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48691108347/job/149667194238) |


## [Run #48690917062](https://github.com/sgl-project/sglang/actions/runs/48690917062)
- **分支**: `dsv41-a5-graph`
- **总耗时**: 5.0min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48690917062

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 4.6min | 代码错误 | test_dspark_npu_worker_lifecycle.py 用例失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48690917062/job/149703903294) |

- **extra-a-test-npu**: TIMINGS 汇总显示 test/registered/unit/spec/test_dspark_npu_worker_lifecycle.py 的 passed 为 false（耗时 4 秒），其余用例均通过，最终进程以 exit code 255 结束。日志省略了该用例的具体 Traceback，需查看该用例的详细输出以定位失败原因。
  - 失败用例: static-True-False-False-2, compact-False-False-False-2, compact-True-False-False-1, compact-True-False-True-2, compact-True-True-True-2
  链接: https://github.com/sgl-project/sglang/actions/runs/48690917062/job/149703903294

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48690917062/job/149703905675) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 9.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48690917062/job/149703905765) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 5.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48690917062/job/149703906445) |


## [Run #48689910984](https://github.com/sgl-project/sglang/actions/runs/48689910984)
- **分支**: `refactor/logits-layout-contract`
- **总耗时**: 9.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48689910984

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.8min | 环境问题 | 日志末尾仅显示清理与 Node 弃用警告，未包含实际测试失败的错误信息，无法定位具体原因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149663082732) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.8min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149663082740) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志被截断，仅见 artifact 上传成功和 post job cleanup，缺少 unittest 报错或 Traceback。退出码 5 提示 unittest 存在 errors，常见于 setUpClass 阶段 sglang server 启动失败（如 host OOM、进程被 SIGKILL），但需查看完整日志中的真实错误确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149663082732

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时server启动失败（OOM/SIGKILL），需查看被省略的测试日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149663082740

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149662655380) |
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149662665730) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149663082902) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48689910984/job/149663082930) |


## [Run #48689084655](https://github.com/sgl-project/sglang/actions/runs/48689084655)
- **分支**: `refactor/logits-layout-contract`
- **总耗时**: 6.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48689084655

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败（如host OOM或进程被SIGKILL）。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083616) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 4.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083656) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 4.6min | 环境问题 | 日志被截断，未包含实际测试失败的错误信息，仅见 artifact 上传与清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083657) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.4min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083661) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志仅显示artifact上传与清理，缺少测试执行段。退出码5对应unittest errors，常见于setUpClass中server启动失败（OOM/SIGKILL）。需查看被省略的Traceback确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083616

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认具体异常。
  链接: https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083656

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志只有 runner 初始化、下载 action、上传测试日志 artifact 和 post job cleanup，均正常结束；中间省略部分才含真实失败原因。按退出码 5 推测可能是 setUpClass 阶段 sglang server 启动失败（如 host OOM/SIGKILL），但日志中无 Traceback 可证实，需查看完整日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083657

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149660083661

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149659701080) |
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48689084655/job/149659701108) |


## [Run #48684094322](https://github.com/sgl-project/sglang/actions/runs/48684094322)
- **分支**: `refactor/rename-kda-dwdp-to-dense-dwdp`
- **总耗时**: 5.4min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48684094322

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 3.7min | 环境问题 | 日志被截断，无法看到真实错误，但作业以退出码5结束，提示unittest存在errors，常见于setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796082) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 3.7min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796183) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 3.7min | 环境问题 | 日志中未见测试执行错误，作业在 artifact 上传后正常清理，失败原因需结合省略的中间日志确认 | [job link](https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796314) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 3.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示unittest存在errors，常见为setUpClass阶段sglang server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796352) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest errors，多为setUpClass时server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796082

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见 artifact 上传与清理，无 Traceback。退出码5表示 unittest 存在 errors，最常见为 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796183

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志仅显示 checkout、下载 action、上传 selected-test-logs artifact（423 字节）及 post job cleanup，无 Traceback/RuntimeError。退出码 5 对应 unittest errors，通常为 setUpClass 中 sglang server 启动失败（host OOM 或 SIGKILL），但具体错误在被省略的中间日志中，需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796314

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5表示unittest有errors，最可能是setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642796352

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.2min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642449059) |
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48684094322/job/149642461079) |


## [Run #48679278482](https://github.com/sgl-project/sglang/actions/runs/48679278482)
- **分支**: `vit-segment-sdpa`
- **总耗时**: 7.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48679278482

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 4.8min | 其他 | 日志被截断，缺少实际测试失败的错误信息，无法定位根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149626110862) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志仅为 runner 初始化、下载 action、上传 artifact 和清理阶段，均正常；中间省略部分才含测试执行与真实报错（如 setUpClass 中 server 启动失败），需查看完整日志确认。
  - 失败用例: test_attend_packed_segments_batched_matches_per_segment_calls, vision_backend_selection.py, vision_backend_selection.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149626110862

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149625737137) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149625739074) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48679278482/job/149626110874) |


## [Run #48670876090](https://github.com/sgl-project/sglang/actions/runs/48670876090)
- **分支**: `rbrugaro/mla-absorb-bf16`
- **总耗时**: 8.8min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48670876090

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 6.8min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，提示unittest存在errors，最可能是setUpClass阶段sglang server启动失败。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597148576) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 6.8min | 环境问题 | 日志片段未显示具体错误，仅见产物上传与清理，无法定位失败根因 | [job link](https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597148643) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 6.8min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功，无法定位失败原因。 | [job link](https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597148787) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.6min | 环境问题 | 日志被截断，未见真实错误，但退出码5提示setUpClass阶段server启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597150049) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志中段被省略，仅见artifact上传与清理，无Traceback。退出码5表示unittest有errors，常见于setUpClass时server启动失败（host OOM或进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597148576

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志省略了中间关键部分，末尾仅有 artifact 上传成功和 post job cleanup，无 Traceback/RuntimeError。若退出码为5，需查看被省略的 setUpClass 阶段 server 启动日志（如 OOM/SIGKILL）确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597148643

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 可见日志均为 runner 初始化、下载 action、上传 selected-test-logs 产物及 post job 清理，均成功；中间省略部分才可能含退出码 5 的 unittest errors（如 setUpClass 中 server 启动失败），需查看省略段 Traceback 才能确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597148787

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 日志中间省略，仅见artifact上传与清理，无Traceback。按背景知识，退出码5多为setUpClass时sglang server启动失败（如host OOM、进程被SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149597150049

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149596702022) |
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48670876090/job/149596707257) |


## [Run #48657672293](https://github.com/sgl-project/sglang/actions/runs/48657672293)
- **分支**: `tlx-decode-collectives`
- **总耗时**: 5.5min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48657672293

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| pr-gate / pr-gate | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48657672293/job/149806720056) |
| pr-gate-extra / pr-gate | 5.0min | 排队取消 | job 未执行任何步骤（steps=0），排队/等待后随 run 取消 | [job link](https://github.com/sgl-project/sglang/actions/runs/48657672293/job/149806720576) |




## [Run #48651756986](https://github.com/sgl-project/sglang/actions/runs/48651756986)
- **分支**: `lsyin/unify-ignore-eos-admission`
- **总耗时**: 9.3min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48651756986

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 7.4min | 环境问题 | 下载 GitHub Action 时遇到 429 限流，但作业最终完成，失败原因需看省略的中间日志 | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610460) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 7.3min | 其他 | 日志片段未包含实际测试失败信息，仅显示 artifact 上传成功和清理过程 | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610470) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 日志开头显示下载 actions/download-artifact 时返回 429 Too Many Requests 并退避重试，属网络/限流环境问题；但后续 artifact 上传成功、作业正常收尾，真正的失败点在被省略的中间测试日志中，需结合退出码 5 与 Traceback 判断（可能为 setUpClass 阶段 server 启动失败）。
  链接: https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610460

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 提供的日志为作业开始和结束阶段，中间省略部分才含真实错误。退出码5提示 unittest 存在 errors，常见于 setUpClass 阶段 sglang server 启动失败（如 OOM/SIGKILL），需查看省略的 Traceback 确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610470

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529074433) |
| extra-a-test-npu | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529074460) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610251) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 5.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48651756986/job/149529610495) |


## [Run #48641426738](https://github.com/sgl-project/sglang/actions/runs/48641426738)
- **分支**: `amd/quark-w4a16-routing-kernel`
- **总耗时**: 6.8min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48641426738

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 0.6min | 代码错误 | 测试文件缺少 __main__ 入口，导致 CI 收集用例时抛出 ValueError | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726241215) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726521828) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726521856) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.0min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726521882) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 0.8min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726521886) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 0.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726521937) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 1.9min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726521960) |

- **extra-a-test-npu**: run_suite.py 调用 collect_tests 时，检测到 test_w4a16_expert_routing.py 缺少 `if __name__ == "__main__":` 入口，抛出 ValueError 后退出码为 1。需为该文件补充 unittest.main() 或 pytest.main 入口。
  链接: https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726241215







### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48641426738/job/149726249034) |


## [Run #48627282814](https://github.com/sgl-project/sglang/actions/runs/48627282814)
- **分支**: `feature/multimodal-spec-support`
- **总耗时**: 15.7min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48627282814

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 1.8min | 环境问题 | GitHub Actions 下载 action 时遭遇 429 限流，重试 3 次仍失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149442513052) |

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0)**: 下载 actions/download-artifact@v4 时 codeload.github.com 返回 429 Too Many Requests，退避重试 3 次后仍失败，作业在准备阶段即中止，未进入测试执行。
  链接: https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149442513052

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 4.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149441698955) |
| Recommend tests from coverage | 1.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149441698997) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 8.5min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149442512837) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 13.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149442512855) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 7.1min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48627282814/job/149442513062) |


## [Run #48600633493](https://github.com/sgl-project/sglang/actions/runs/48600633493)
- **分支**: `pr/qwen38-flash-next-a3-20261121`
- **总耗时**: 25.5min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48600633493

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.0min | 代码错误 | NPU MoE 单元测试 test_ascend_ops.py 执行失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149853779531) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 6.0min | 环境问题 | 日志中未见明确错误，作业在 artifact 上传后正常清理，失败原因需查看省略的测试执行段 | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189258) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.2min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189406) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/moe/test_ascend_ops.py 的 passed 为 false（耗时 5 秒），其余 NPU 用例均通过，最终进程以 exit code 255 结束。失败集中在该 MoE Ascend 算子测试，需查看其具体 Traceback 定位原因。
  - 失败用例: ascend_ops.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149853779531

- **extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1)**: 可见日志仅显示 artifact 上传成功与 post job cleanup，无 Traceback/RuntimeError。中间省略部分应含真实失败信息，建议查看 selected-test-logs artifact 或完整日志确认是否为 setUpClass 阶段 server 启动失败（退出码 5）。
  - 失败用例: test_ple_grouped_norm, qwen4_short_conv_npu.py, qwen4_short_conv_npu.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189258


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149853779459) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189255) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 10.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189262) |
| extra-b-test-8-npu-a3 / extra-b-test-8-npu-a3 (0) | 9.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189289) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 8.3min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189415) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 23.4min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48600633493/job/149854189428) |


## [Run #48594199097](https://github.com/sgl-project/sglang/actions/runs/48594199097)
- **分支**: `npu-dcp-token-shard-kv-gather`
- **总耗时**: 14.4min | **结论**: failure
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48594199097

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-a-test-npu | 2.4min | 代码错误 | test_npu_ascend_backend_unit.py 单元测试失败，导致作业退出码 255 | [job link](https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149322807152) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 1.6min | 健康检查失败 | check-pr-test-health 步骤失败（fast-fail 级联） | [job link](https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149323419104) |

- **extra-a-test-npu**: 日志显示 test/registered/unit/npu/attention/test_npu_ascend_backend_unit.py 的 passed 为 false（elapsed 4s），其余用例均通过，最终进程以 exit code 255 结束。该用例失败原因需查看其 Traceback，可能为 setUpClass 阶段 server 启动失败或断言错误。
  - 失败用例: npu_ascend_backend_unit.py
  链接: https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149322807152


### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| Recommend tests from coverage | 0.7min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149322842691) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (1) | 4.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149323418991) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 11.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149323419024) |
| extra-b-test-4-npu-a3 / extra-b-test-4-npu-a3 (0) | 11.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48594199097/job/149323419032) |


## [Run #48585558812](https://github.com/sgl-project/sglang/actions/runs/48585558812)
- **分支**: `spec-decode-mlu`
- **总耗时**: 13.2min | **结论**: cancelled
- **workflow 链接**: https://github.com/sgl-project/sglang/actions/runs/48585558812

### ⚠️ 失败/超时任务

| 任务 | 耗时 | 分类 | AI 分析 | 链接 |
|------|------|------|---------|------|
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1) | 10.8min | 环境问题 | 日志被截断，未见真实错误，但作业以退出码5结束，疑似 setUpClass 阶段 sglang server 启动失败 | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292085781) |
| extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0) | 11.1min | 其他 | 日志片段未包含实际测试失败信息，仅显示产物上传与清理成功 | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292086264) |

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (1)**: 日志中段被省略，仅见 artifact 上传与清理成功，无 Traceback/RuntimeError。按背景知识，退出码5多为 unittest errors，常见于 setUpClass 时 server 启动失败（host OOM 或进程被 SIGKILL），需查看完整日志确认。
  链接: https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292085781

- **extra-b-test-2-npu-a3 / extra-b-test-2-npu-a3 (0)**: 可见日志均为 runner 初始化、下载 action、上传 artifact 和 post job 清理，未出现 Traceback/RuntimeError 或退出码 5 的报错内容，无法定位具体失败原因，需查看被省略的中间测试日志。
  链接: https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292086264

### 正常任务

| 任务 | 耗时 | 结果 | 链接 |
|------|------|------|------|
| extra-a-test-npu | 3.6min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149291266632) |
| Recommend tests from coverage | 0.9min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149291301961) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (1) | 8.0min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292085753) |
| extra-b-test-1-npu-a3 / extra-b-test-1-npu-a3 (0) | 7.8min | success | [job link](https://github.com/sgl-project/sglang/actions/runs/48585558812/job/149292086097) |


---
*Auto-generated by ci_monitor.py*