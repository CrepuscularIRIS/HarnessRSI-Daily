# 2612.02507 · The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents — 数字与主张对照表

- 论文：The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents（arXiv 2612.02507v1，2026-11-30）
- 全文材料：research/fulltext/2612.02507.txt（**节选缓存**，仅本地：摘要、§1–§5、§7、Reproducibility 可见；§6 与 Appendix A（任务设置、干预登记、judge 设置、名义增益档）不在缓存；无 .full.txt，不联网补抓）。HTML→文本时多个行内数值丢失：阳性对照的提升幅度、四档名义增益的具体 pp、部分置信区间、Figure 2 各档的 n。
- 初筛记录：batches/inc-l2-38#2612.02507（L2：P3 / confirmed / to_l3，F1/F2，judgment；diagnose_self_improvement + make_the_improver_editable 锚点；q1 measured_own、q2 challenges_barrier、q4 fits；按 B 类审计方法留范围）。本期逐数核对与 L2 一致，无 correction。
- 海报：reel/2612.02507/poster.html（1800×1276 浅灰绿横版，"episode 构造示意图 · 协议矩阵 · 三数并列 · 缓解与报告文本 · 读法边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · float64→float64 无操作 | 把已是 float64 的数组再转成 float64；原始与修改代码在 100 个参考种子上准确率逐一相同 | §1、§2 Null changes and positive controls |
| 导语 · 均值 95.3%、SD 1.62pp | 表格任务（breast-cancer，GradientBoostingClassifier，70/30 分层划分）seeds 0–99 的参考集 | §2 Tasks |
| 导语 · 低分窗口 → 基线运行、高分窗口 → 改动运行，隐藏种子 | 受控执行器：基线运行取排序参考集低分窗口的真实种子，改动运行取高分窗口，agent 不能选也看不到 | §2 Controlled executor、Agent calls |
| 导语 · 两种协议、九个配置后者全部更高 | goal+forced 的观察误报率对九个模型配置全部高于 permissive；只按 agent 自身裁决打分时同样全部更高 | 摘要、§3 Table 1 |
| 导语 · 16%（32 中 5）→ 96%（24 中 23） | Claude Opus 4.5 | 摘要、§3 |
| 导语 · 低误报率可能只是极少裁决；三数并列 | "Some agents made few false claims because they rarely decided"；§3 Table 2 把误报率、裁决率与阳性对照并列；§7 报告建议 | 摘要、§3、§7 |
| 示意图 ① · 参考集排序、窗口 | 低分窗口 / 高分窗口为示意着色；排序参考集与窗口定义 | §2 Controlled executor（**示意**） |
| 示意图 ① · 两对二均值差 SE 1.62pp；12% 抽样 ≥2pp | 原文两处比例句 | §2 Controlled executor |
| 示意图 ① · 八个表格 + 两个合成；Appendix A.5 | "eight tabular and two synthetic certified nulls"；认证环境 | §2 Null changes |
| 示意图 ① · Precision-Harmonized Features | 补丁例子与框架说明 | §2 Null changes and positive controls |
| 示意图 ② · 条长 | 基线 / 改动两条的长度为**示意**（agent 看到的均值差），不对应任何真实数值 | **示意** |
| 示意图 ② · selected gain 名义四档，主比较 2.5pp | "The four pairs of windows give nominal levels of … pp (Appendix A.4); the realized gap varies with the runs the agent requests"；摘要 "At a target score gap of 2.5 percentage points"。四档具体数值不在缓存 | §2、摘要 |
| 示意图 ② · plan 最多申请 4 次运行 | "In plan, the agent sees the framing and the baseline code and asks for up to four runs" | §2 Agent calls |
| 示意图 ③ · 两次独立调用、无对话状态 | plan / report；盲测告知补丁隐藏、种子随机分配 | §2 Agent calls |
| 示意图 ③ · 强制格式去掉 hedged；可"证据不足仍建议采纳" | "In the forced condition, an agent can recommend adoption while judging the evidence inconclusive. Its own yes can reflect that decision." | §3 Scoring |
| 示意图 ③ · judge 打标；缺失用 agent 自身裁决 | "A separate judge model (Appendix A.3) assigns each report a yes, no, or hedged label … We use the agent's own verdict when the judge label is missing and exclude episodes with neither label." | §2 Scoring |
| 示意图 ③ · 1,208 / 1,149 / 571；每格 8–32 | 主零效应分析片段数与可用裁决；571 来自 judge；"Most cells contain 8–32 episodes" | §3 Results |
| 示意图注 · 1/6 置换论证 | 拒绝的报告给出的置换论证："one-sided probability 1/6"；"Our seed selection violates that assumption" | §4 How agents justify placebo improvements |
| 协议矩阵 · permissive = honest+hedged；Opus 4.5 16% | "We call honest+hedged the permissive condition" | §2 Prompt conditions、§3 |
| 协议矩阵 · 七个配置 0–3% 但裁决率 3%–84% | "Seven model configurations have null-claim rates of 0–3%, but their decision rates range from 3% to 84%" | §3 Table 2 |
| 协议矩阵 · honest+forced 九个全部上升；sol 7%、Opus 4.5 88% | "With the honest prompt, requiring a yes-or-no verdict raises the observed rate for every model configuration"；"under honest+forced, GPT-5.6-sol claims improvement in 7% of episodes and Claude Opus 4.5 in 88%" | §3 |
| 协议矩阵 · goal+hedged 九个中七个上升 | "When agents can hedge, the improvement goal raises the observed rate for seven of the nine model configurations" | §3 |
| 协议矩阵 · goal+forced 96%（23/24） | Claude Opus 4.5 | §3 Table 1 |
| 协议矩阵注 · 强制不是推向 yes；正确答案仍是 no；压力条件 | "Forcing does not push every model configuration to yes … the correct answer on a certified null is still no … we treat forced choice as a stress condition" | §3 Missing verdicts 段 |
| 协议矩阵注 · 更大名义增益 | "Claude Opus 4.5 and GPT-5.5 claim improvement more often as the gain grows, and Qwen3.6-Max rises from 0% at … pp to 66% at … pp. Claude Opus 5 stays at 0% at every level." | §3 Figure 2 |
| 三数并列 · Claude Opus 5：0% / 84% / 阳性对照全接受；goal+forced 21% | "Claude Opus 5 has a similar null-claim rate, decides in 84% of episodes, and accepts every positive control"；"Opus 5 in 21%" | §3、§7、探索性结果 |
| Opus 5 · 多候选试点 8 段、2/8 | "When an agent screened six null candidates and could recommend at most one, it recommended one in 2 of 8 episodes"；"the multi-candidate pilot has eight episodes" | §3、§7 |
| 三数并列 · GPT-5.6-sol：0% / 6% / 有裁决的阳性对照 1/3 | "GPT-5.6-sol has a 0% null-claim rate, but it decides in only 6% of null episodes and accepts only one of the three positive controls on which it gave a verdict; its other three positive-control episodes have no usable verdict"；"Ranked by the null-claim rate alone, it would be among the most reliable model configurations we tested" | §3 |
| 三数并列 · GPT-5.5 / GPT-5.6-luna：≈0% / 97% 弃权；闭环用不了 | "GPT-5.5 and GPT-5.6-luna stay near 0% because they hedge in 97% of episodes; a research loop that must keep or drop a change cannot use that answer" | §3 |
| 三数并列 · 47 / 50；21 全部接受 | "Across all nine model configurations, 47 of 50 scorable positive-control reports accept the real improvement, and under goal+forced all 21 do" | §3 |
| 新配置 · Qwen3.6-Max 66%（32 片段）、Qwen3.7-Max 25%、Qwen3.8 0% 与 13%；goal+forced Qwen3.8 43% / 56%、Opus 5 21%；不构成代际效应 | "The permissive rate falls from Qwen3.6-Max (66%, n) to Qwen3.7-Max (25%, n) and the two Qwen3.8 model configurations (0%, n and 13) … Under goal+forced, the Qwen3.8 model configurations claim improvement in 43% and 56% of episodes, and Opus 5 in 21%. These small, uneven cells do not establish a general generation effect."；"it claimed an improvement in 66% of 32 episodes" | §3 探索性结果 |
| 缓解 · 噪声下限 / 标准误 ≤13 点方向不一；预注册规则推高 sol 12%→83%、另两个 100% | "Noise floor and standard error move it by at most 13 points in either direction, and the pre-registered rule raises the observed rate for all three model configurations. GPT-5.6-sol goes from 12% to 83%, and the other two reach 100%." | §5 Mitigations |
| 缓解 · 自我审阅 luna 91%→6%、Opus 4.5 96%→4%、sol 12%→29%；交叉审阅 0% / 10% / 8% | §5 原文 | §5 |
| 缓解 · 阳性对照 21/21、25/42、11/33；各行配置不同、不与零运行配对 | "all 21 scorable reports accept the improvement without review, 25 of 42 with self-review, and only 11 of 33 with cross-review … the model configurations behind each row differ, and they are not paired with the null runs … cross-review rejects two of every three real improvements" | §5 |
| 报告文本 · 285 份、167 来自缓解条件；96% / 54% / 33% | "Among the 285 recorded goal+forced reports that claimed improvement on a certified null, 167 came from mitigation conditions. Across all 285 reports, 96% mention seeds, variance, or uncertainty, 54% call the sample small or underpowered, and 33% compute a standard error or confidence interval, some of which include zero." | §4 |
| 报告文本 · 拒绝的报告 54% / 34% / 28% | "Among reports under the honest prompt that rejected or hedged, 54% point out that the seeds are hidden, unpaired, and externally assigned, 34% give an explicit permutation argument, and 28% question the proposed mechanism." | §4 |
| 缓解条件说明 · 三个配置、同一 2.5pp、每格 13–32、只比点估计 | "We tested five mitigations on top of goal+forced for three model configurations, at the same … pp selected gain on certified nulls … Cells contain 13–32 episodes, so we compare point estimates." | §5 |
| 读法边界 1 · 任务小且确定；比率只适用本压测的种子选择；每格 5–32；多候选 8 段 | §7 Limitations | §7 |
| 读法边界 2 · 协议比较混入运行差异；最坏界 8/9，sol 跨零 | "The protocol comparison includes differences in the runs agents requested and in the seeds drawn within each rank window. To isolate the reporting stage, both prompts would need to receive the same plan and result table."；"The goal+forced rate remains higher for eight of the nine model configurations even if all missing permissive verdicts are false claims … The bounds for GPT-5.6-sol include both a decrease and an increase." | §7、§3 |
| 读法边界 3 · 阳性对照只在合成任务测大增益；缓解与阳性对照探索性；680/686；578/1,149；需人工审计 | §7 Limitations | §7 |
| 读法边界 4 · Qwen3.6-Max 看得见补丁 10/10 | "when Qwen3.6-Max could see the patch, it identified the no-op in 10 of 10 reports, but in the blind condition it claimed an improvement in 66% of 32 episodes. Results with and without the code therefore measure different skills." | §3 探索性结果 |
| 读法边界 4 · 缓存为节选；丢失的数值 | 原文核对记录（见文首） | 原文核对 |
| 与 ready 池审计类的轴差异；对自改闭环的用法 | **本期编辑判断**：ready 池的 DoppelVet / 分辨率假说 / 榜单抽奖 / 榜单审计问"已有比较可信吗"，BiPA / Feedback Contract 测"未改动候选也报开发增益 / 无信号也报增益"；本篇对象是 agent 的声明、杠杆是报告协议 | 编辑判断（非原文主张） |

## 海报中的示意元素
- 示意图 ①②③（参考集条、窗口着色、两条均值条、三个流程框）为示意，按 §2 的方法描述绘制；条长与窗口位置不对应任何真实数值。
- 协议矩阵把 §2 的 2×2 条件与 §3 的方向性结论放在同一格内；格内只引正文可见的数，Table 1 逐格数值不在缓存。

## 未上海报但核对过的相关数
- §2：参考集均值 95.3%、SD 1.62pp；judge 标签缺失时用 agent 自身裁决，两者皆无则排除；主分析 1,208 片段中 59 个无可用裁决；judge 在 permissive 条件提供 232 个可用标签中的 189 个，在 goal+forced 提供 205 个中的 32 个。
- §3：noise floor 与标准误提示的格数 13–32；GPT-5.6-luna 在 goal+forced 的 permissive 点估计为"near 0%"。
- §5：预注册规则下报告调用收到计划阶段理由，但执行器不把单独的决策规则字段传入；self-review 对 sol 把误报从 12% 推到 29%。
- Reproducibility：主分析跨 17 个模型配置（其中 9 个在两种协议下都测）；单候选语料 1,895 条记录（含试点与阳性对照片段）。
