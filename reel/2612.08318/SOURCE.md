# 2612.08318 · Do Agents Need Optimized Skills? — 数字与主张对照表

- 论文：Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents（arXiv 2612.08318v1，2026-12-04；作者 Akhil Kasturi、Sahil Sen、Elias Lumer、Vamse Kumar Subbiah，取自 research/corpus.jsonl；cs.CL；comment 为空；未访问外部页面、未运行论文代码、未联系作者）
- 全文材料：research/fulltext/2612.08318.txt（**节选缓存**，18,958 字符，仅本地：摘要、§1、§3、§4、§5、§6、§7、Limitations 可见；§6.3 在 "We recommend four practices for practitioners deploying a skill optimizer under these constraint [...]" 处截断，Limitations 末句在 "On powerlifting and offer letter, whose skills have no scripts, […]" 处截断；§2 与附录 A–G 不在缓存；无 .full.txt，不联网补抓）。缓存由 HTML 转文本，表格与数学被剥离：Table 1–12、图 1 与 p 值不可见（如 "a two-sided Fisher's exact test gives ."）。
- 初筛记录：L1 batches/inc-l1-32#2612.08318（主卡 evidence_gated_retention + make_the_improver_editable，F1 / F5，judgment）→ L2 batches/inc-l2-44#2612.08318（P3 / confirmed / to_l3，high；F1、F5；judgment；主卡 evidence_gated_retention + make_the_improver_editable + diagnose_self_improvement；子卡 H32、H31（提交统计一题 fails）；q1 measured_own、q2 challenges_barrier、q4 fits）。本期程序化复核：海报与 L2 所引 66 个英文字符串全部在缓存定位，SOURCE.md 表内英文引文按句拆分后全部在缓存定位；未发现改变 q1 / q3 / q4 / 档位的实质错误，correction 0 条（见 run/selection-033.md）。
- 引文转写说明：下表英文引文按缓存抄写（缓存用弯引号；引文标记 "( Li et al., 2026 )" 式从略）；被剥离的数值以 […] 标出；中文为本席转述。
- 海报：reel/2612.08318/poster.html（1500×1760 浅冷灰底竖版"门看不见模型已盖过去的缺陷（六节点横向链 + 底部回环）｜ 留出通过数五竖条 + 无技能地板虚线 · 错误规则移除三行分段条 + 分钟横条 ｜ 四假设表 · 为什么搜索不划算 ｜ 四条做法 ｜ 读法边界 · 缓存限制 ｜ 对本仓读者"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 刊头 · F1/F5 · judgment · 审计 + 受控隔离 | 问题族与 q3；类型标注 | L2 记录；本期编辑判断 |
| 标题 · 简单重写赢过 agentic 技能优化器：四个假设全不支持，强结果是无技能基线 | "No agentic optimizer passes more often than PromptChain on any task"；"None of the four hypotheses is supported."；"The strong result here is the baseline" | §1；§5 结论 |
| 标题 · 留出通过 93% 与 83% 对 53%，地板却在上面：无技能 97% | "Final skills from the two simple rewriters pass 93% (28/30) and 83% (25/30) of held-out tests, while final skills from each agentic optimizer pass 53% (16/30). The agent with no skill passes 97% (29/30)"；"more than any final skill" | §1；§5 |
| 标题 · 严格改进门对模型已盖过去的缺陷是盲的 | "A pass-rate gate rewards only defects that change the verifier's result." | §6.1 |
| 导语 · 精选技能 +16.6 点、自写技能平均无益 | "On SkillsBench, curated skills raise agent pass rates by 16.6 points on average, while skills the agent writes for itself bring no average benefit" | §1 |
| 导语 · 此前没有受控检验；通过率分不清是编辑还是起点的功劳 | "Yet it remains unclear whether this edge holds, since, to our knowledge, no controlled test of it exists, and skill optimizers are usually evaluated by final accuracy from a reasonable initial skill. That measure cannot tell whether the optimizer's edit or the initial skill produced a pass" | §1 |
| 导语 · 起点已知、train / gate / 留出划分、无技能下限 | "starting from known initial skills, with held-out items and the agent with no skill as a floor"；"Runs start either from an empty skill (hill climbing) or from a skill with an inserted defect (reverse engineering), and a held-out split scores each final skill on items the optimizer never saw." | §1；§1 贡献 |
| 导语 · 四个任务、375 次、三个任务带留出项 | "In 375 runs on four SkillsBench tasks, three with held-out items, optimizers start from an empty skill or one with an inserted wrong rule or instruction." | 摘要 |
| 导语 · 93% / 83% / 53% / 97% | 同标题行 | §5 |
| 导语 · 原因两条（与结果一致、未被确立为原因） | "Three observations are consistent with the results, although our runs do not establish them as causes."；"Little room to improve."；"When the defect binds, the gap is in proposals." | §6.1 |
| 导语 · 新的失败模式：只在严格提高门通过率时保留编辑 | "Every optimizer keeps an edit only if it strictly improves its gate's pass rate" | §3 |
| 图 ① · 起点：植入"答错"指令 / 空技能 | "In the original runs, citation, powerlifting, and offer letter carry an inserted instruction to answer wrongly, and citation also moves a title helper into a new script, while PDF diff routes two of the skill's scripts through an added indirection layer."；"Hill climbing starts from an empty initial skill holding only its header and a note that no procedure exists." | §3.2 |
| 图 ① · 模型读到，仍答对；有日志的 45 次评估全部如此 | "In the original broken starts, GPT-5.5 read the instruction to answer wrongly and passed anyway in all 45 evaluations whose transcripts were logged (SkillOpt-arm transcripts)." | §6.1 |
| 图 ① · 起点已过门 73 / 75、提案里 40 / 74、门一条没留、终态 = 起点 75 / 75 | "Across arms, 40 of 74 proposed candidates removed the inserted instruction, yet the gate kept none, because the initial skill already passes in 73 of these 75 runs. All 75 final skills are thus the initial skill and still carry it (Appendix D)." | §6.1 |
| 图 ① · 终点注：200 次原始运行只接受 1 次编辑 | "Only 1 of 200 runs accepts an edit, and 193 end with the same verifier result they started with." | §5 实验二 |
| 图 ① 回环标签 | "Every optimizer keeps an edit only if it strictly improves its gate's pass rate, and the gates differ in detail (Appendix A)." | §3 |
| 图 ① 注 · 读法：三个植入指令的任务共 75 次 | "citation, powerlifting, and offer letter carry an inserted instruction to answer wrongly"（三个任务）；75 = 3 任务 × 5 优化器 × 5 次重复（本席算术合并；原始优化器运行 200 = 2 种起点 × 4 任务 × 5 优化器 × 5 次重复）；"193 end with the same verifier result they started with"；"Little room to improve."；"When the defect binds, the gap is in proposals." | §3.2；§5；§6.1 |
| 图 ① 注 · 45 次出自 SkillOpt 臂 | "(SkillOpt-arm transcripts)" | §6.1 |
| 图 ②a · 五根条 28 / 30、25 / 30、16 / 30 ×3 | "Final skills from PromptChain pass 93% (28/30) of held-out tests and those from SkillOpt 83% (25/30), while those from each agentic optimizer pass 53% (16/30)." | §5 实验一 |
| 图 ②a · 30 次测试 / 臂 | "three with held-out items"（三个任务）× "held-out pass on the two held-out items"（每运行 2 次）× 每配置 5 次重复；"Our Fisher tests treat the 30 held-out tests per arm as independent" | 摘要；§4.3；Limitations |
| 图 ②a · 地板线 29 / 30（97%）、1.9 分钟 / 次 | "On the split runs, the GPT-5.5 agent with no skill passes 97% (29/30) of held-out tests at 1.9 minutes per run, more than any final skill." | §5 |
| 图 ②a 注 · 两个差距均显著；三个 agentic 总数相同、两两无差 | "Both gaps are significant, with Fisher compared with PromptChain and compared with SkillOpt (Table 12 in Appendix F)."；"The three agentic optimizers reach the same total along different paths" | §5 |
| 图 ②a 轴注 · 简单重写 / 无引导搜索 / 教师引导搜索 / 学习式编辑选择 | "We call pi search, OPSD, and causal-Q the agentic optimizers, since each searches over edits rather than rewriting once."；"In unguided search (pi search), a coding agent (pi 0.73.1, Zechner, 2026) refines a copy of the skill inside one session and may measure its edit once."；"OPSD, the teacher-guided optimizer, first runs a teacher session whose touched files and score changes reach the student session as a short clue without file contents."；"In causal-Q, one-file trial rewrites are scored and their gains recorded in a Q-value table, and the file with the highest expected gain is then rewritten."；"SkillOpt is the published trainer, run for one epoch, and refines only SKILL.md."；"PromptChain asks one prompt per text file whether to keep, modify, or delete it, which lets it refine scripts too." | §3.3 |
| 图 ②b · 两个简单重写器移除 19 / 20；pi search + OPSD 10 / 20；causal-Q 2 移除 / 4 改述 / 4 保留 | "On the two tasks where the rule binds, the simple rewriters remove it in 95% (19/20) of runs, compared with 50% (10/20) for pi search and OPSD (…). On the same tasks, causal-Q removes it in 2 of 10, restates or softens it in 4, and keeps it in 4 (Table 9 in Appendix D)."；"每组合计 20 次"= 2 任务 × 2 臂 × 5 次重复（本席算术） | §5 实验一 |
| 图 ②b 注 · 接受的每条编辑都移除规则并过两条留出项 | "Repairs by the agentic optimizers are genuine when they occur, since every edit pi search and OPSD accepted on these tasks removed the rule and passed both held-out items." | §5 实验一 |
| 图 ②b 注 · SkillOpt 全配方 5 / 5、10 / 10、24.5 对 5.7 分钟 | "To check the matched budget, we ran SkillOpt's full recipe of four epochs with slow update and meta skill on powerlifting split runs."；"Running SkillOpt's full recipe on powerlifting leaves the outcome unchanged and raises cost, with 5 of 5 repairs and 10 of 10 held-out passes at 24.5 minutes per run, compared with 5.7 (Table 10 in Appendix D)." | §4.2；§5 实验一 |
| 图 ②b · 分钟 / 次：OPSD 28.1、pi search 11.1、SkillOpt 5.7、全配方 24.5、无技能 1.9 | "The teacher-guided optimizer takes 28.1 minutes per run, compared with 11.1 for unguided search, and takes more on all eight task and start pairs without a single extra pass."；"single OPSD runs reach 66.8 minutes"；"Time budgets are not equalized across arms, and we therefore report cost as wall time, in minutes per run, alongside pass counts." | §5 实验二；§4.2 |
| 图 ③ 表 · 四个假设的成立条件 | "H1 holds if an agentic optimizer passes more often than both simple rewriters, and H2 if OPSD passes more often than pi search. H3 holds if causal-Q passes more often than pi search, and H4 if some optimized skill passes more often than the agent with no skill." | §3.1 |
| 图 ③ 表 · 显著 = 双侧 Fisher | "We treat a difference as significant only if a two-sided Fisher's exact test gives […]." | §3.1 |
| 图 ③ 表 · H2 / H3 行"同为 16 / 30，两两无差" | "while those from each agentic optimizer pass 53% (16/30)"；"reach the same total along different paths" | §5 |
| 图 ③ Verdict | "Verdict. Table 4 summarizes the four tests. No hypothesis is supported, and H1 is reversed on held-out tests. On powerlifting and offer letter, H3 compares pi search with a causal-Q selector that had a single file to choose (see Limitations)." | §5 |
| ④ · 没余地：76%（152 / 200）、各臂 29–32 / 40、三模型 5 / 5、PDF diff、GPT-5.1 15% | "The initial skill passes in 76% (152/200) of original runs, and the agent with no skill passes 97% (29/30) of held-out tests. A search over edits can then add little, yet each accepted edit can still hurt."；"Every arm ends with 29 to 32 final passes of 40, with no pairwise difference (Fisher, Table 12 in Appendix F; per-cell counts in Table 8 in Appendix D)."；"With no skill, GPT-5.5, GPT-6 Sol, and GPT-6 Astra each pass citation, powerlifting, and offer letter in 5 of 5 runs (Table 3). No model passes PDF diff without a skill, and no optimizer passes it more than 2 […]"；"while GPT-5.1 passes 15% of runs" | §6.1；§5 实验二 / 三；摘要 |
| ④ · 缺陷起作用时，差距在提案 | "When the defect binds, the gap is in proposals. On the split tasks where the inserted wrong rule makes the agent fail, the gate kept every pi search and OPSD candidate that removed the rule, and rejected no candidate that passed both train and validation items. The one-file rewrites from causal-Q more often reword or soften the rule than delete it." | §6.1 |
| ④ · 两个案例 | "On offer letter, a causal-Q run deleted the inserted ISO 8601 date rule from the skill's instructions but wrote it back into a code example in the same file. That example's docstring says "date-like fields should be ISO 8601", and its code converts every date to that format."；"A final skill from SkillOpt replaces it with "Standard DOTS does not use age … do not include Age as an input column", which removes the rule and passes both held-out items." | §6.2 |
| ⑤ · 四条做法 | "Optimizer authors should report a no-skill baseline and the initial skill's pass rate next to final accuracy, so that a pass can be attributed to the edit. They should also report cost in minutes per run next to pass rate, since added search can cost more without passing more. Benchmark authors should include tasks the agent fails without a skill, because only those leave room for a skill to help. Practitioners should try the agent without a skill, then a simple rewriter, before agentic search." | §5 结论；§7 |
| ⑤ · 留有余地之处 | "Agentic optimizers may still pay off on tasks that strong models fail without a skill. Testing that claim requires such tasks, and we will release our runs and harness to support it." | §5 结论 |
| 读法边界 | "We use four SkillsBench tasks with deterministic verifiers"；三个任务强模型无技能即解（"solve three of the four original tasks without any skill"）；"Time budgets are not equalized across arms"；"We implemented the three agentic optimizers, pi search, OPSD, and causal-Q, with one session or one round of probes per run"；"Our Fisher tests treat the 30 held-out tests per arm as independent, yet the two held-out tests within a run share a final skill, which makes the reported […] -values optimistic."；"The inserted instruction does not change GPT-5.5's answers, and it therefore tests whether a gate notices a repair rather than whether an optimizer can recover a failing skill."；"we report no production outcomes such as pass rates on live tasks" | §4.1；§1；§4.2；Limitations |
| 缓存限制 | 见本文件"全文材料"；海报只用正文可见的数字 | 本期核对 |
| 对本仓读者 | 与 2610.37201（BiPA）、2612.04773 / 04951 / 06167 的对比与可搬做法 | 本期编辑判断 |

## 自绘与示意

- 图 ① 的六节点链与底部回环为示意排版（非原文图）：按 §3 的接受规则与 §6.1 的三个数字画成因果次序；回环表示"编辑被拒 → 终态回到起点"。
- 图 ②a / ②b 的条形为本席按正文数字绘制（原文图 1 不在缓存）：②a 条高 = 10 px × 通过数，地板虚线 = 29 / 30；②b 分段条宽 ∝ 次数、分钟条长 = 10 px × 分钟。分钟条的读数出处不一（原始任务 / powerlifting split / split 留出），图下已逐行注明。
- 颜色（钴蓝 = 简单重写器、珊瑚红 = agentic、青 = 无技能地板）为本席的语义着色，非原文。

## 范围与证据等级

- L2：P3 / confirmed / to_l3 / high（q1 measured_own；q2 challenges_barrier；q3 judgment；q4 fits；子卡 H31"提交统计"一题 fails——pass-rate 门只奖励改变验证器结果的缺陷）。
- 证据范围：四个公开任务、优化器与任务模型同为 GPT-5.5、每配置 5 次重复；三个任务对强模型饱和，结论对"强模型无技能即解的任务"成立，对"无技能会失败的任务"是开放问题（作者明说）。
- 未复核项：§2、§6.3 后半、附录 A–G、Table 1–12、图 1 不在缓存；三个 agentic 优化器为作者再实现，其实现忠实度无法从缓存核对。

## 核对结论

- 海报全部数字与英文引文均在节选缓存定位（海报 66 / 66；本表英文引文按句拆分后全部命中）；"75 次缺陷起点运行"的任务构成与"20 次 / 10 次"分组为算术合并，已在表中注明。
- 未发现 L2 记录与原文的实质出入；correction 0 条。