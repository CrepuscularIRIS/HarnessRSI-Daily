# 2612.06167 · Waiting for Gödel: Do Self-Improving Agents Improve at Improving? — 数字与主张对照表

- 论文：Waiting for Gödel: Do Self-Improving Agents Improve at Improving?（arXiv 2612.06167v1，2026-12-03）
- 全文材料：research/fulltext/2612.06167.txt（**节选缓存**，仅本地：摘要、§1、§2、§3.1–§3.3 前半、§4.1–§4.4、§6 大部可见；§3.3 后半、§3.4（多目标编辑者交换的目标选取与数量）、§5 与 Appendix A.7（切分）/ A.8（提示）不在缓存；无 .full.txt，不联网补抓）。Figure 3–6 的逐格数值在转文本时丢失，本张只写正文可见的定性结论与原句。
- 初筛记录：batches/inc-l2-39#2612.06167（L2：P3 / confirmed / to_l3，F1，judgment；diagnose_self_improvement + make_the_improver_editable 锚点；q1 measured_own、q2 challenges_barrier、q4 fits；子卡适用 12 项——6 成立 / 5 部分 / 1 未知）。本期逐句核对与 L2 一致，无 correction。
- 海报：reel/2612.06167/poster.html（1800×1366 冷白灰蓝横版，"谱系分叉 → 编辑者交换交叉图 · 三结果卡 · 消融三联 · 边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 每次自编辑同时换掉编辑者与目标 | "The central measurement problem is that each self-edit changes both the agent making the next edit and the target it will edit. Changes in successive self-edit gains therefore reflect both changes in the agent's ability to improve a target and changes in the opportunities for improvement which that target permits." | §1 |
| 导语 · "基准分加速"既非必要也非充分 | "Accelerating benchmark performance may appear to indicate this feedback, but it is neither necessary nor sufficient evidence of it." | §1 |
| 导语 · 初始 vs 演化编辑器在同一目标、同预算、同评估历史上编辑，差值 = editor advantage | "The editor advantage of editor … over … on target … Both editors receive the same target code, editing budget and the evaluation history" | §3.2 |
| 导语 · 五个模型 × 三个基准、权重固定 | "a study of harness-based self-improvement across five models and three benchmarks, keeping model weights fixed" | §1 末 |
| 导语 · 所有模型验证分更高、演化编辑者不一致异于零、token 更少 | "self-modification improves validation task performance across all models, but evolved editors do not consistently produce better edits than their initial counterparts, even with explicit selection for editor advantage. They do, however, generate fewer tokens per edit." | 摘要 |
| 导语 · Hyperagents 消融加一句即大幅缩小 | "a simple prompt change substantially narrows the reported advantage of evolved editors"（摘要）；§4.4 "substantially narrows the gap in median performance (Figure 6 b)" | 摘要、§4.4 |
| 示意图 ① · 谱系 A0→A1→A2→A3，每箭头标编辑者与目标 | "a lineage in which each agent edits itself … where each arrow is labelled with the editor that produces the next agent" | §2（图示为**示意**） |
| 示意图 ① · g_i = R(A_i+1) − R(A_i) | "the gain of each self-edit is … the discrete counterpart of …, with the generation in place of time" | §2 |
| 示意图 ① · 余量收缩可掩盖更好的编辑者 | "With benchmark reward headroom shrinking along a lineage of rising reward, gains can decelerate despite every agent in it becoming a better improver than its predecessor." | §2 |
| 示意图 ① · 机会变化 / 量纲重标产生加速 | "gains can increase because successive targets offer more accessible improvements, even if later editors are no more effective than earlier ones on the same target"；"A concave transformation that compresses gains at higher rewards can turn acceleration into deceleration." | §2 |
| 示意图 ① · 计算机类比 | "the invention of computers improved our general ability to build things, which helped us improve both older technologies, such as bridges, and newer technologies, such as autonomous vehicles" | §2 |
| 示意图 ② · g(e→t) = R(e→t) − R(t)；Δ(t) | "we define the edit gain as … The editor advantage of editor … over … on target …"（公式符号在转文本时丢失，按 §3.2 文字定义重写） | §3.2 |
| 示意图 ② · 同目标代码 / 编辑预算 / 评估历史 | "Both editors receive the same target code, editing budget and the evaluation history (Section A.5)." | §3.2 |
| 示意图 ② · 不引入外部因素 | "Both the editors and the targets we pick are products of self-referential edits from a single starting point, so we do not introduce any additional external factors." | §1 |
| 示意图 ② · 实现优势而非确定排序 | "As both editing and evaluation can be stochastic, individual comparisons measure realised advantage rather than establish a definitive ranking of editing ability." | §3.2 |
| 示意图 ② · 必要首步 / ignition | "This local improvement in improving ability is similar to the notion of ignition in Srikanth et al. (2026) and is a necessary first step for sustained recursive self-improvement." | §2 末 |
| 示意图 ③ · 选平均后代奖励最高的演化 agent、每目标 3 次独立编辑 | "From each run, we select the evolved agent with the highest mean descendant reward and compare it with the initial editor using the multi-target editor swap (Section 3.4). Both editors edit the same targets from the run's archive, with each editor making three independent attempts to edit each target." | §4.3 |
| 示意图 ③ · 目标取自不同奖励水平 | "we therefore compare editors on the same targets spanning different reward levels, drawn from those produced during agent generation" | §2 |
| 示意图 ③ · 优势须随目标变化仍有用 | "For improved editing ability to support continued self-improvement, it must remain useful as the target changes, as it inevitably does with further self-rewrites." | §2 |
| 示意图 ③ · 测量既引导生成也用于最终比较 | "We then use this measurement to guide agent generation … Finally, we compare a selected evolved editor with the initial editor across shared targets"；§4.3 "although agent generation explicitly incentivises improvements in both task performance and editing ability" | §3、§4.3（§3.3 正文不在缓存） |
| 示意图注 · 圆点 = 每目标 3 次；箭头 / 方框 / 列数为示意 | 本席绘制 | **示意** |
| 三结果卡 · 设置（三基准、train / validation、编辑者对 validation 只见每代平均奖励） | "Each benchmark is split into train and validation set (Section A.7). Editors have access to the full trajectories and per-task rewards of the train set. For validation set, editors can only access each generation's mean reward, not per-task results or trajectories." | §4.1 |
| 三结果卡 · 五个编辑器；Claude 只当 meta agent，任务 agent 固定 GLM-5.3-Flash | "We compare five models as editors: the open-weight Kimi-K3, Kimi-K3.1-Pro and GLM-5.3-Flash, and Claude Sonnet 5.5 and Claude Opus 5.5 … Each open-weight model plays both roles in its own runs. Claude Sonnet 5.5 and Opus 5.5 act only as the meta agent, while GLM-5.3-Flash backs the task agent for every agent Claude produces." | §4.1 |
| 三结果卡 ① · 全部模型验证分更高 | "We find that all models are capable of producing agents with higher held-out validation reward compared to their initial agent (Figure 3)." | §4.2 |
| 三结果卡 ① · Opus > Sonnet > GLM（同任务 agent） | "With GLM-5.3-Flash fixed as the task agent and only the editor differing, Opus 5.5 achieves the highest final reward, followed by Sonnet 5.5 and then GLM-5.3-Flash." | §4.2 |
| 三结果卡 ② · 优势多为正但不一致异于零 | "Estimated editor advantages are positive in most configurations, but vary across models and benchmarks and are not uniformly distinguishable from zero." | §4.3（Figure 4） |
| 三结果卡 ② · 都倾向改进低奖励目标、可能拉低强目标 | "Both editors tend to improve lower-reward targets, but can degrade the reward of already strong targets." | §4.3 |
| 三结果卡 ③ · 每次编辑 token 更少（多数配置） | "They do, however, mostly generate fewer tokens per edit (Figure 5), suggesting that harness evolution can reduce token use without consistently increasing the reward gains achieved by an edit." | §4.3 |
| 消融三联 · 重跑 paper review 与 robotics reward design、同基座只改起始提示 | "we rerun the ablation on paper review and robotics reward design, with the same base models, varying only the starting editor prompt (Section A.8)" | §4.4 |
| 消融三联 a · 复现大差距 | "With the original prompt, we reproduce a large gap in favour of full Hyperagents (Figure 6 a)." | §4.4 |
| 消融三联 b · 路径句 | "adding the following sentence to the prompt 'The path to previously generated agents and their evaluation results is {eval_path}.' substantially narrows the gap in median performance (Figure 6 b)" | §4.4 |
| 消融三联 c · 中位分数相近 | "With a longer prompt that also explicitly states the self-improvement objective, the two methods reach similar median scores (Figure 6 c; prompt in Section A.8)." | §4.4 |
| 消融条形图 · 长短 | 本席绘制，只表示"差距大 → 小 → 相近"的方向 | **示意** |
| 消融注 · 原差距被解读为自改进能力证据 | "Hyperagents' full method substantially outperforms an ablation that keeps the editor fixed at its initial implementation (DGM-H w/o self-improve), a gap interpreted as evidence of improved self-improvement ability (Zhang et al., 2026c, Section 5.1)." | §4.4 |
| 消融注 · 起始 harness 决定哪些能力已具备；优势相对起点 | "a prompt change that elicits useful behaviour could be supplied at initialisation or discovered through self-editing … editor advantage is relative to a starting point: the initial harness determines which editing capabilities are already available" | §6 |
| 演化编辑器改了什么 · 七项定性改动 | "machinery for analysing evaluation logs, maintaining editing guidelines, reconstructing repository lineage, identifying regressions across generations, validating code patches, spawning separate reviewers and context management" | §4.3 |
| 机制读法 · 强模型改选择、演化精简执行 | "stronger base models improve which interventions an editor chooses, whereas evolved harnesses mainly streamline how those interventions are executed … harness evolution mostly codifies routines that a capable initial agent can already discover and perform on its own (such as log analysis, patch validation, and regression checks)" | §6 |
| 为什么训练任务专属经验帮不上 | "the targets are already accompanied with evaluation history and themselves include reusable editing tools, such as log analysers, that both editors can inspect and use. Evaluation on the validation set further limits the benefit of training-task-specific hints or memorised solutions, so accumulated experience must transfer beyond those tasks to improve measured edit quality." | §4.3 |
| 省 token 也可能加速 | "If these savings translate into faster or cheaper iterations, self-modification could accelerate progress by enabling more improvement attempts within a fixed budget, even without increasing the gain from any single edit." | §6 |
| 边界 · 验证集同时用于父代选择与报告 | "We use this mean validation reward for parent selection and report it throughout." | §4.1 |
| 边界 · 可见文本未报告重复演化运行 | 缓存中无重复种子 / 多次运行的报告；L2 子卡 H19-4 记为"每配置单次运行、无重复演化种子"（partial） | L2 核对；§4.1 |
| 边界 · 每目标 3 次尝试 | "each editor making three independent attempts to edit each target" | §4.3 |
| 边界 · 偏差方向有利于演化编辑者，零结果稳健 | L2 biggest_gap："这些偏差方向有利于演化编辑者，因此'演化编辑者不持续更好'的零结果稳健，但 Figure 3 的正向结论带选择偏差"（本席沿用 L2 判断） | L2 核对 |
| 边界 · 父代选择与评测任务固定；"do not rule out…" | "Parts of our control loop, including parent selection and evaluation tasks, are fixed. The small editor advantages observed here therefore do not rule out…"（缓存此处截断；L2 读为不排除其他约束条件下的 RSI） | §6（截断） |
| 边界 · 不证明递归反馈会无限持续 | "This provides evidence that self-modification improves the ability to produce further improvements, a prerequisite of sustained RSI, but does not establish that this recursive feedback will persist indefinitely." | §1 |
| 边界 · 与 ready 池的关系 | 2603.19461 Hyperagents 在池内（"可编辑 meta agent 对比固定 meta agent"）；2611.39968 Measure Then Revise（演化学到算力路由）、2612.02442 Freehand（模型主导）为池内同向结论 | 本期编辑判断 |
| 边界 · improver 级证据标准 | docs/EVIDENCE.md 证据等级 improver："改动对象包括改进机制本身，并且在可比预算的对照实验中，改进后的机制产生了更有效的后续改动" | 仓库规范 |

## 核对结论

- L2 两条 facts（editor advantage 定义与 train / validation 设置；演化编辑者不一致更好 + Hyperagents 消融一句缩小差距）逐句定位，无实质错误。
- 海报未使用任何 Figure 3–6 的数值（不在缓存）；"多数配置 token 更少"按原文 "mostly" 写，未写成"全部"。
- 与 028 做法一致：缓存为节选、缺 §3.3 后半 / §3.4 / §5 / Appendix A.7–A.8 的限制已在海报"读法边界"与本文头部如实记录。
