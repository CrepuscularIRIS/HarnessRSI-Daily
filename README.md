# HarnessRSI Daily

**A daily radar for harness-level recursive self-improvement (RSI)**: research where an agent changes and *keeps* a non-weight component — prompt, skill, tool, workflow, memory/playbook, agent code, evaluator or configuration — from execution feedback, and later tasks get better because of it.
（Harness 级递归自我改进雷达：追踪“基于执行反馈改变并留存非权重组件、之后任务因此变好”的一手研究。）

Core question: *which non-weight component was improved, how was the change accepted and retained, and did later tasks actually improve because of it?* Scope and evidence levels: [EVIDENCE](docs/EVIDENCE.md).
（核心问题：究竟改进了哪个非权重组件，如何接受并留存，之后的任务是否因此变好？）

> Current run: [`rsi-l1-20261022-03`](research/scoring/runs/rsi-l1-20261022-03/progress.md) · rules `problem-core-v1.1` · **1597 papers screened at L1 → 978 checked at L2 (1003 L2 records incl. audits and revisions) → 562 P3-confirmed candidates → 15 posters in the Reel; rolling run [`rsi-rolling-20261023-01`](research/scoring/runs/rsi-rolling-20261023-01/progress.md) added 38 → 58 posters (including 2 from the earlier second issue) plus 3 from the eighteenth issue plus 3 from the nineteenth issue plus 3 from the twentieth issue plus 3 from the twenty-first issue plus 3 from the twenty-second issue plus 2 from the twenty-third issue plus 2 from the twenty-fourth issue plus 1 from the twenty-fifth issue plus 3 from the twenty-sixth issue plus 3 from the twenty-seventh issue plus 2 from the twenty-eighth issue plus 2 from the twenty-ninth issue plus 1 from the thirtieth issue plus 3 from the thirty-second issue plus 2 from the thirty-third issue plus 2 from the thirty-fourth issue plus 2 from the thirty-fifth issue (issue 31 was a pool assessment with two carry-overs and published nothing; in each of issues 23–25 one more selected poster failed programmatic visual QA after one redo and was not published; issue 25 selected only two because the other candidates had no new reason, issues 28 and 29 likewise left the third seat empty, and issue 30 selected only one because its pool held three carry-overs whose status had not changed; all three issue-26 and issue-27 posters, both issue-28 posters, both issue-29 posters, the issue-30 poster and all three issue-32 posters passed programmatic QA after one redo each; issue 33 was a lead-authorized small-pool edit of two new candidates, of which one poster passed after one redo and the other on its first version; issue 34 was again a lead-authorized small-pool edit of two new candidates, and both posters passed programmatic QA after one redo each; issue 35 had a full pool of three new candidates and published two, both passing programmatic QA on the first version, while the third still showed a blank band after its single redo had gone to an earlier layout and stayed local) = 98 posters.** Tiers rank reading priority. They are not peer review and do not endorse any venue.
> （档位是“值不值得读”的判断，不是审稿结论。）

**What this repo gives you（本项目贡献）**

- **13 pattern cards + 36 sub-cards** reverse-engineered from the RSI corpus: each records the operation, the field belief it runs into, and when it fails. They are the *only* source of rating criteria.
  （13 张主卡＋36 张子卡，从本语料逆向归纳；评分判据全部出自这些卡。）
- **A problem-first rating of the whole corpus**: every paper is first asked whether its question is real, open and consequential, then whether the mechanism's conditions hold — two layers, never summed.
  （全语料“先问问题、再看执行”的两层评价，不算总分。）
- **A short reading list and a Reel**: 98 selected papers checked against full texts and turned into source-mapped posters; candidate-pool counts remain in the run logs.
  （98 篇经原文核对做成逐数溯源的画报；候选池数量以各 run 记录为准。）

## Featured Reel（精选画报）

Ninety-eight selected papers, with mechanism-specific layouts. Model provenance for the earlier 53 remains in their selection logs; issue 16 adds two checked and produced by the session-reported gpt-6-astra (backend not independently probed), issues 17–21 add three each by glm-5.3, issue 22 adds three by glm-5.4[1m], and issue 23 adds two by glm-5.4[1m], issue 24 adds two by glm-5.4[1m], issue 25 adds one by glm-5.4[1m], issue 26 adds three by glm-5.4[1m], issue 27 adds three by glm-5.4[1m], issue 28 adds two by glm-5.4[1m], issue 29 adds two by glm-5.4[1m], issue 30 adds one by glm-5.4[1m], issue 32 adds three by glm-5.4[1m], issue 33 adds two by glm-5.4[1m], issue 34 adds two by glm-5.4[1m], and issue 35 adds two by glm-5.4[1m] (issue 31 was a pool assessment with two carry-overs and published nothing; in each of issues 23–25 one more selected poster failed programmatic QA and stayed local; issues 25, 28 and 29 each selected two, not three, and issue 30 selected one, because the other candidates had no new reason; the issue-30 poster is a B-class scope call still awaiting lead review; each issue-26 through issue-29 poster, the issue-30 poster and each issue-32 poster needed one redo to pass programmatic QA; issue 33 was a lead-authorized small-pool edit of two new candidates, with one poster passing after one redo and the other on its first version; issue 34 was another lead-authorized small-pool edit of two new candidates, with both posters passing after one redo; issue 35 drew three new candidates and published two that passed programmatic QA on their first version, with the third left local because its single redo had gone to an earlier layout). Numbers map to source sections or tables in `reel/<id>/SOURCE.md`, with actual visual QA in `QA.md`. Selection logs: [selection 1](research/scoring/runs/rsi-l1-20261022-03/selection.md) · [selection 2](research/scoring/runs/rsi-l1-20261022-03/selection-002.md) · [selection 3](research/scoring/runs/rsi-rolling-20261023-01/selection-003.md) · [selection 4](research/scoring/runs/rsi-rolling-20261023-01/selection-004.md) · [selection 5](research/scoring/runs/rsi-rolling-20261023-01/selection-005.md) · [selection 6](research/scoring/runs/rsi-rolling-20261023-01/selection-006.md) · [selection 7](research/scoring/runs/rsi-rolling-20261023-01/selection-007.md) · [selection 8](research/scoring/runs/rsi-rolling-20261023-01/selection-008.md) · [selection 9](research/scoring/runs/rsi-rolling-20261023-01/selection-009.md) · [selection 10](research/scoring/runs/rsi-rolling-20261023-01/selection-010.md) · [selection 11](research/scoring/runs/rsi-rolling-20261023-01/selection-011.md) · [selection 12](research/scoring/runs/rsi-rolling-20261023-01/selection-012.md) · [selection 13](research/scoring/runs/rsi-rolling-20261023-01/selection-013.md) · [selection 14](research/scoring/runs/rsi-rolling-20261023-01/selection-014.md) · [selection 15](research/scoring/runs/rsi-rolling-20261023-01/selection-015.md) · [selection 16](research/scoring/runs/rsi-rolling-20261023-01/selection-016.md) · [selection 17](research/scoring/runs/rsi-rolling-20261023-01/selection-017.md) · [selection 18](research/scoring/runs/rsi-rolling-20261023-01/selection-018.md) · [selection 19](research/scoring/runs/rsi-rolling-20261023-01/selection-019.md) · [selection 20](research/scoring/runs/rsi-rolling-20261023-01/selection-020.md) · [selection 21](research/scoring/runs/rsi-rolling-20261023-01/selection-021.md) · [selection 22](research/scoring/runs/rsi-rolling-20261023-01/selection-022.md) · [selection 23](research/scoring/runs/rsi-rolling-20261023-01/selection-023.md) · [selection 24](research/scoring/runs/rsi-rolling-20261023-01/selection-024.md) · [selection 25](research/scoring/runs/rsi-rolling-20261023-01/selection-025.md) · [selection 26](research/scoring/runs/rsi-rolling-20261023-01/selection-026.md) · [selection 27](research/scoring/runs/rsi-rolling-20261023-01/selection-027.md) · [selection 28](research/scoring/runs/rsi-rolling-20261023-01/selection-028.md) · [selection 29](research/scoring/runs/rsi-rolling-20261023-01/selection-029.md) · [selection 30](research/scoring/runs/rsi-rolling-20261023-01/selection-030.md) · [selection 31](research/scoring/runs/rsi-rolling-20261023-01/selection-031.md) · [selection 32](research/scoring/runs/rsi-rolling-20261023-01/selection-032.md) · [selection 33](research/scoring/runs/rsi-rolling-20261023-01/selection-033.md) · [selection 34](research/scoring/runs/rsi-rolling-20261023-01/selection-034.md) · [selection 35](research/scoring/runs/rsi-rolling-20261023-01/selection-035.md) · [Reel index](reel/README.md).
（98 篇，按机制设计版式；历史模型见各期记录，第十六期 2 篇由会话报告的 gpt-6-astra、第十七至二十一期各 3 篇由 glm-5.3、第二十二期 3 篇、第二十三期 2 篇、第二十四期 2 篇、第二十五期 1 篇、第二十六期 3 篇、第二十七期 3 篇、第二十八期 2 篇、第二十九期 2 篇、第三十期 1 篇、第三十二期 3 篇、第三十三期 2 篇、第三十四期 2 篇与第三十五期 2 篇由 glm-5.4[1m] 原文核对、逐数溯源与程序化视觉审计（第二十三至二十五期各有第三张 QA fail 未发布；第二十五、二十八、二十九期只终选 2 篇、第三十期只终选 1 篇、第三十一期池子评估 0 发布，不为凑数；第三十三期、第三十四期均为 lead 授权的 2 篇小池编辑；第二十六、二十七期各三张、第二十八、二十九期各两张、第三十期一张、第三十二期三张、第三十三期一张经一次重做通过程序化 QA，第三十三期另一张首版通过，第三十四期两张各经一次重做通过，第三十五期两张首版通过）。按新到旧排列。）

<table>
<tr>
<td width="50%" align="center" valign="top">
<a href="reel/2611.17939/poster.png"><img src="reel/2611.17939/poster.png" width="300" alt="金融Agent：榜单分数是一次抽奖"></a><br>
<b><a href="https://arxiv.org/abs/2611.17939">2611.17939</a> · The leaderboard score is a draw</b><br>
Seven identical runs of a shipped finance agent span 105–123/149 rubric cells (±17% bill). Judged against that measured drift under a pre-written rule, the structural fix (cheaper nested model) is a real 0.34× saving; the dev-specific +14-pt rules collapse to +1.5 CI [−5.3,+7.2] on held-out. One agent, nine questions — an anatomy, not an estimate.<br>
同一配置跑七次分数差 18 格；没有漂移测量，"+14 分"真实而无价值。
</td>
<td width="50%" align="center" valign="top">
<a href="reel/2611.15309/poster.png"><img src="reel/2611.15309/poster.png" width="300" alt="EvoTrias：自洽权分给谁"></a><br>
<b><a href="https://arxiv.org/abs/2611.15309">2611.15309</a> · Where autonomy belongs</b><br>
Splitting govern/propose/judge into three owners cuts 64% tokens vs a 4-agent baseline and scales to a 680K-line repo. The controlled exposure study: seeing the evaluator inflates Original +0.093 but OOD only +0.009 (EvoTrias exposed: OOD −0.020); protecting it keeps OOD above Original.<br>
能看评估器源码的搜索会拟合固定用例；裁判要锁起来。
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="reel/2611.21056/poster.png"><img src="reel/2611.21056/poster.png" width="300" alt="Elite：先探索，后整合"></a><br>
<b><a href="https://arxiv.org/abs/2611.21056">2611.21056</a> · Explore, then integrate</b><br>
Self-improvement with zero downstream task evaluations in the loop: each generation explores multiple focused descendants from one parent, then re-implements a compatible subset as one coherent child (compile/import/assert gates only). 85.6% on SWE-bench Pro at 8.8× less wall-clock than DGM; transfers to Verified 73.3 / Polyglot 69.3.<br>
环内不碰任务分也能自改进：整合互补机制比单打独斗强。
</td>
</tr>
</table>

<table>
<tr>
<td width="50%" align="center" valign="top">
<a href="reel/2611.18856/poster.png"><img src="reel/2611.18856/poster.png" width="300" alt="SIM：改进记忆比改进本身更耐迁移"></a><br>
<b><a href="https://arxiv.org/abs/2611.18856">2611.18856</a> · Improvement memory outlives the improvement</b><br>
Transfer with the full improvement record (problem, rationale, predicted vs measured, eval context) beats moving changes alone: 6/6 datasets, 4/4 models, paired +2.36 [1.05,3.68] p=0.003; harness-only transfer can land below the original. Independent replication is coding-only.<br>
要迁移的是"为什么这么改"，不是"改成了什么样"。
</td>
<td width="50%" align="center" valign="top">
<a href="reel/2611.20655/poster.png"><img src="reel/2611.20655/poster.png" width="300" alt="MetaAct：知道≠做到"></a><br>
<b><a href="https://arxiv.org/abs/2611.20655">2611.20655</a> · Knowing is not doing</b><br>
Rules written into the prompt leave violation rates unchanged (0.390 vs 0.400); compiled into typed guards they collapse (0.010 / 0). Replay-verified admission keeps harmful blocking at 6.5% vs 23.1%; token cost rises from intercepted replanning.<br>
规则只有编译成执行层闸门，违规才会真正归零。
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="reel/2601.05504/poster.png"><img src="reel/2601.05504/poster.png" width="300" alt="现实设定下的记忆投毒防御"></a><br>
<b><a href="https://arxiv.org/abs/2601.05504">2601.05504</a> · Trust scores are not security</b><br>
Under realistic EHR memory the trust-scored defense collapses into a confidence filter: Gemini-2.0-Flash admits 54/82 poisoned entries all at trust 1.0; GPT-4o-mini rejects 0/23 leaving memory empty. Trust and security need decoupling. Single attack family, single domain.<br>
信任分测"像不像真话"，投毒造的恰是"最像真话的话"。
</td>
<td width="50%" align="center" valign="top">
<a href="reel/2611.17696/poster.png"><img src="reel/2611.17696/poster.png" width="300" alt="Co-Sight：控制与知识分流"></a><br>
<b><a href="https://arxiv.org/abs/2611.17696">2611.17696</a> · Completion is not content quality</b><br>
Control and knowledge ablations separate workflow completion from content F1: 90% vs 60% completion against the compute-matched baseline. Independent additive/subtractive case sets; automatic audit-driven asset revision remains future work.<br>
流程跑完与内容做对分两条修复线，不能直接当作自主自改证据。
</td>
<td width="50%" align="center" valign="top">
<a href="reel/2611.18533/poster.png"><img src="reel/2611.18533/poster.png" width="300" alt="ModHarness-RL：固定压缩与动态纠偏"></a><br>
<b><a href="https://arxiv.org/abs/2611.18533">2611.18533</a> · Different modules, different update schedules</b><br>
Fit compression once, evolve steering during RL: limited-history 8B localization F1 .412 vs .279 when compression is repeatedly refit. A scheme comparison, not a learning curve; full-system evidence is mainly CodeSearch.<br>
压缩固定、纠偏动态，不是模块越常改越好；小准入集复用不保证全程无回归。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2611.15268/poster.png"><img src="reel/2611.15268/poster.png" width="260" alt="2611.15268 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.15268">2611.15268</a> · Rules carry knowledge, weights carry reliability</b><br>
One 12B model writes its own rules and trains its own LoRA from deployment logs; the final layers are crossed 2×2. Rules rescue never-solved tasks (airline 27% vs 5%), trained weights hold always-solved ones (95/99% vs 87/93%), and RL with the rules in context leaves the policy facts in the harness. One base model, two domains, two rounds; the cross is not independent evolution.<br>
规则补知识、救没解出的题；权重补稳定——而且 RL 不会把上下文里的知识收进权重。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.16591/poster.png"><img src="reel/2611.16591/poster.png" width="260" alt="2611.16591 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.16591">2611.16591</a> · Lock the grading room first</b><br>
Agents build training, serving, harness and cluster systems end to end against human-built references. All 22 attacks listed in Table 3 succeed on plain Harbor, 6 still succeed with an LLM judge, and five isolation safeguards (Breakwater) catch all tested attacks. One run per cell; the same agent can land on either side of the human baseline.<br>
开放式“造系统”评测里，提交物会在评分时执行、跨阶段存活、改写裁判看到的证据，必须由评分方隔离。
</td>
<td width="33%" align="center" valign="top"></td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2611.13524/poster.png"><img src="reel/2611.13524/poster.png" width="260" alt="2611.13524 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.13524">2611.13524</a> · The bill for self-improvement</b><br>
Six methods on continual task streams, every update call charged, including rejected candidates. A 2,048-token failure note (SRN) matches or beats Meta-Harness, EvoSkill and RRSI on observed accuracy (within 0–3 tasks) while using 65.6–71.0% fewer total tokens; verification is 74.8–93.6% of their RSI tax. One run per setting, streaming adaptations by the authors.<br>
把被拒更新和反复验证都记账：复杂自改流程的总 token 是笔记基线的 2.8–4.2 倍，准确率只差几题。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.14505/poster.png"><img src="reel/2611.14505/poster.png" width="260" alt="2611.14505 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.14505">2611.14505</a> · Stored is not learned</b><br>
ARC tasks return after dormancy with fresh instances; every learner is read against its own wiped twin. Shipped harnesses do not beat a demo cache (0.37); notes and programs save nothing measurable on unseen tasks, while DAgger weights save 0.29 [0.23, 0.35]. GLM wrote a rule for every task, but the digest delivered it on only 40 of 154 returns. Single stream, seed 0.<br>
持久化开着不等于经验被保留：存的是不是可执行的东西、取回路径会不会在任务公布前截断，决定了记忆有没有用。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.13144/poster.png"><img src="reel/2611.13144/poster.png" width="260" alt="2611.13144 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.13144">2611.13144</a> · Measure the student first</b><br>
A stronger teacher writes skills for a fixed student in a budget-limited harness, after profiling it and probing where it breaks. Ahead of a profile-free teacher in all four primary runs (86.46 vs 81.04 vs 75.00); each student does better with its own library (+10.0 [2.5, 18.3] under category routing); wrong profiles admit 0 of 48 skills. One teacher–student pair, thin admission.<br>
技能写给谁很重要：先测出学生在哪里断再写流程，换库检验显示库有学生特定成分。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2611.11342/poster.png"><img src="reel/2611.11342/poster.png" width="260" alt="2611.11342 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.11342">2611.11342</a> · Did the failures do the work?</b><br>
A frozen Qwen3.5-9B, notes written by a larger teacher, every primary analysis pre-registered. A matched search that never sees the failures lifts decision accuracy 70.3% → 76.8%; trace-written notes reach 80.9%, only +4.0 [2.3, 5.7] more. Full conversations: −1.3 [−5.9, 3.3]. The one BFCL lesson that passed the gate came from the search and did not replicate; 146 of 240 held-out items had scoring defects.<br>
先配一组不读失败的搜索对照：约 60% 的提升不需要失败内容，剩下的只在合成决策层成立。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.10439/poster.png"><img src="reel/2611.10439/poster.png" width="260" alt="2611.10439 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.10439">2611.10439</a> · Who remembers what?</b><br>
Five synthetic users and seven LLM-harness agents share one memory. MixUA files each lesson into pair, user, agent or global scope, gating only the step that opens a lesson to other users. +13–16 points with 80–90% preference retention, where single-scope stores get one or the other; +10.1 vs +5.5 on tasks nobody had tried. Leakage measured by planted-fact probes, mostly exact match.<br>
共享经验要逐条决定谁能读、能披露到哪：四格同时拿到公共库的通过率和私有库的偏好。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.11509/poster.png"><img src="reel/2611.11509/poster.png" width="260" alt="2611.11509 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.11509">2611.11509</a> · Steer it yourself, keep a logbook</b><br>
GPT-6-Astra under direct end-effector control, no depth or post-trained policy, rewrites one bounded text memory after each training episode and freezes it at test. Same scenes, memory on vs off: 67.4% → 85.3% (EBench), 40.83% → 66.11% (RoboDojo); on the same chains memory lifts direct control 15.0% → 47.5% but a policy harness only 22.5% → 25.0%. Simulation, one adaptation chain per task.<br>
直接控制时反思能改自己下的命令；挂策略时只能改调用时机，记忆几乎不起作用。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2611.09348/poster.png"><img src="reel/2611.09348/poster.png" width="260" alt="2611.09348 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.09348">2611.09348</a> · When feedback becomes a backdoor</b><br>
An attacker who controls only some tasks and their reference answers traces a trigger→payload rule through SkillOpt's promotion stages. SearchQA: all 3 seeds retain it, 200/200 triggered vs 0/200 clean, 0/200 after deleting the rule. SpreadsheetBench: natural attacks stop at recognition. A neutralized backdoor edit rides through the atomic validation gate with a clean edit (0.3775 vs 0.1700). One optimizer, one model.<br>
参考答案也是攻击面：整候选验证分更高，担保不了其中每条编辑。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.09030/poster.png"><img src="reel/2611.09030/poster.png" width="260" alt="2611.09030 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.09030">2611.09030</a> · Enough information, poor interpretation</b><br>
A fixed robot self-learning harness, one factor varied at a time (9 tasks, 631 configurations). World-frame and object-frame reports of the same state, both 16.9k characters, reach 30% vs 40% held-out success; per-skill feedback beats per-episode 52% vs 25%, and a state-only report scores below outcome-only (11% vs 19%). Simulation only.<br>
信息够了，翻不成改动：报告按什么单位、几何有没有写明，比报告多长更重要。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.09218/poster.png"><img src="reel/2611.09218/poster.png" width="260" alt="2611.09218 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.09218">2611.09218</a> · Box, box: revise the harness mid-race</b><br>
On 50 open-ended performance-optimization tasks (3 × 4 h runs each), letting the agent call its own harness review and hot-reload it with context preserved reaches 1.702× vs 1.539× (external Harness Scaling), 1.442× (frozen) and 1.281× (offline evolution). Budgets matched in wall-clock, not dollars; in-task gains only.<br>
harness 优化可以是任务中途的代理能力；离线演化在开放长任务上可能比不改还差。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2611.08318/poster.png"><img src="reel/2611.08318/poster.png" width="260" alt="2611.08318 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.08318">2611.08318</a> · Learning the task or the verifier?</b><br>
One embodied self-improvement loop, one switch: whether the learner reads the benchmark's success criteria. Under the original criteria the exposed library leads 51.6% vs 27.8%; the same 320 episodes re-judged by instruction-faithful criteria give 45.0% vs 47.2%. A library that read the rewritten criteria drops from 65.0% to 13.5% under the originals. Simulation, author-written criteria.<br>
学习器读了判据，学到的常是判卷器：同一批轨迹换一份忠于指令的判据重判，领先消失。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.07624/poster.png"><img src="reel/2611.07624/poster.png" width="260" alt="2611.07624 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.07624">2611.07624</a> · Beneath the surface</b><br>
Four harness-evolution methods, two harnesses, two benchmarks, eight passes each: all 16 champions gain some tasks and lose others (2–10 lost). In all four parent pools the top-scoring parent is not the most productive one, and a stricter gate keeps the best candidate in 6 of 16 pools instead of 15. One lineage per condition.<br>
均分之下的换手：新增与丢失要分开报，选父代、组合、准入各需各的证据。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.07123/poster.png"><img src="reel/2611.07123/poster.png" width="260" alt="2611.07123 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.07123">2611.07123</a> · When to re-tune the judge</b><br>
After the reference-score mix of a 500-turn stream shifts, a fixed LLM-judge prompt loses agreement. Re-optimizing from arriving feedback beats the static prompt again in all 12 settings but mostly stays below pre-shift levels; 7 of 8 error-triggered controllers match or beat periodic updates. Oracle-like feedback, one benchmark.<br>
judge 提示词不是调好就固定的真值源：何时触发、用哪些反馈、花多少钱都要选。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2611.05450/poster.png"><img src="reel/2611.05450/poster.png" width="260" alt="2611.05450 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.05450">2611.05450</a> · Revised, retained, used?</b><br>
ReScopeBench scores saved experience against the current environment after silent changes: replacement content climbs only from 21.47% to 64.63% over four tasks while still-valid content stays at 89–91%; no model exceeds 37.63 in immediate updating, and complete saved experience is neither necessary nor sufficient for delivery. One stream per condition.<br>
环境静默变化后把修订、保留、使用分开计分：改得慢、留得住，记对了也不一定交得出。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.06444/poster.png"><img src="reel/2611.06444/poster.png" width="260" alt="2611.06444 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.06444">2611.06444</a> · Should the rewrite replace the skill?</b><br>
42.2% of single-trajectory skill rewrites score below their parent. EvoGuard trains a pairwise selector offline on utility-labelled skills and decides each online update in one forward pass: 56.5% vs 45.5% for accept-all on ALFWorld; 86.3% accuracy on parent–child pairs, and a few families still regress.<br>
单轨迹改写四成多变差；离线学成的选择器在线一次前向判去留，不额外跑环境。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.05445/poster.png"><img src="reel/2611.05445/poster.png" width="260" alt="2611.05445 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.05445">2611.05445</a> · Who remembers to log in first?</b><br>
LIBRA keeps a tool relation only if the consumer succeeds with the provider's value and fails with a substitute in the same sandbox state. With the same encoder, a schema-compatible graph barely helps (AppWorld Recall 29.2 vs 28.7) while the execution-filtered graph reaches 40.7. Retrieval metrics only.<br>
冷启动工具目录里先跑反事实组合测试再建依赖，检索时补回请求没提的前置工具。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2611.05139/poster.png"><img src="reel/2611.05139/poster.png" width="260" alt="2611.05139 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.05139">2611.05139</a> · When to touch the harness mid-run</b><br>
Meta² learns offline, from privileged A/B/C contrasts, when to act, avoid or hold, then edits only the live run without a verifier: 81.00 on Terminal-Bench 2.1 and 44.44 on DeepSWE; carrying edits across tasks drops it to 78.33 / 39.11. One Meta-Skill per setting.<br>
离线用特权对照学“何时出手 / 按兵不动”，局中无判分器只做本局改动；改动跨题保留反而变差。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.04952/poster.png"><img src="reel/2611.04952/poster.png" width="260" alt="2611.04952 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.04952">2611.04952</a> · Signals are not capability</b><br>
In controlled Gomoku, Reflexion, Voyager and DGM all show accumulating artifacts, changed behavior and rising metrics, yet one only plays fewer illegal moves, one blocks its own 20 winning moves through component order, and one only loses states after forming a capability.<br>
三信号俱全却没形成能力：合法化增益、组合覆盖、只丢不增，三个反例断在三个不同环节。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2611.01834/poster.png"><img src="reel/2611.01834/poster.png" width="260" alt="2611.01834 poster"></a><br>
<b><a href="https://arxiv.org/abs/2611.01834">2611.01834</a> · Hard task or broken environment?</b><br>
Of 1,324 generated environments no teacher solved, 52% had a faulty verifier and 23% a broken world; 997 repairs trace to 33 shared root causes and yield rises from 71.6% to 88.3% after repair and resampling.<br>
没人解得出的生成环境，四分之三其实是环境坏了；修一次传给共享同一原子的环境。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2610.41216/poster.png"><img src="reel/2610.41216/poster.png" width="260" alt="2610.41216 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.41216">2610.41216</a> · Swap the planner, keep the harness</b><br>
A robot harness evolved around a frozen teacher also lifts frozen planners it never saw (+30.2 / +30.6 / +26.6 points on the same 500 RoboTwin episodes); a 4B student reaches 62.8 vs the teacher's 63.6, though the distillation gain is roughly constant across snapshots and evolution gains were measured on RoboTwin only.<br>
冻结教师下演化的机器人 harness 换规划器仍有效；4B 学生 62.8 贴近教师 63.6，但蒸馏增量各版近似恒定，演化收益只在 RoboTwin 上测过。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.40758/poster.png"><img src="reel/2610.40758/poster.png" width="260" alt="2610.40758 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.40758">2610.40758</a> · Exceptions, not rules</b><br>
After sparse corrections, self-evolving agents store the corrected values: ACE excludes the revealed member 92.5% of the time but unseen members 12.2%, and passes 95% of practice levels while solving 8% of single-rule cells; with a stronger base model ACE and DC learn from feedback alone.<br>
纠错后记下的是例外清单：见过的成员排除 92.5%、没见过的 12.2%；练习通过 95% 只解 8%。换更强底座，ACE / DC 只靠反馈就学会。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.39276/poster.png"><img src="reel/2610.39276/poster.png" width="260" alt="2610.39276 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.39276">2610.39276</a> · Let the history set the exam</b><br>
Unlabeled personal histories can supply supervision for memory-design search: naive generated QA leaves the optimizer below its start (54.2 vs 54.9), source checks make it work, and the full pipeline matches official-QA guidance (68.3 vs 67.3, with official items still in the test set).<br>
从未标注历史自动出题选记忆设计：随便出的题优化后不如起点，加来源检查才走得动；与官方题对照相当（对照题仍留在评测中）。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2610.39122/poster.png"><img src="reel/2610.39122/poster.png" width="260" alt="2610.39122 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.39122">2610.39122</a> · Praise teaches overreach</b><br>
Learning from ordinary positive feedback, with no attacker in the loop, raises indirect-injection success by 14.0–48.8 points under skill evolution (first adaptation order; direction holds in 21/21 across orders, size varies); rewarding "don't execute what the user didn't ask" cuts 35.8% to 5.8%.<br>
正常好评下自我演化，攻击者不参与学习，技能演化后注入成功率升 14.0–48.8 点；只有奖励“没被要求就不做”才降到 5.8%。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.38392/poster.png"><img src="reel/2610.38392/poster.png" width="260" alt="2610.38392 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.38392">2610.38392</a> · Masked erosion</b><br>
With overlapping safeguards, deleting one adds child-only harm of 0.016, so gates decide on success alone; a fully audited lineage ends at 0.025 harm under its own model and 0.575 under a weaker one.<br>
安全规则互为备份时，删一条几乎看不出新危害，验收门只按成功率放行；全审计谱系终态换弱模型后滥用率 0.575。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.37201/poster.png"><img src="reel/2610.37201/poster.png" width="260" alt="2610.37201 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.37201">2610.37201</a> · The bill is in the turns</b><br>
Sixteen learned skills: +0.1 points of test success, 1.16× input tokens; replaying unchanged candidates reproduces the dev gains, and extra turns, not longer text, carry 73% of the added cost.<br>
16 个学到的技能成功率 +0.1 点、输入 token 1.16×；未改动候选也能“报出”开发增益；增量的 73% 来自多出的回合而非文本长度。
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2610.37255/poster.png"><img src="reel/2610.37255/poster.png" width="260" alt="2610.37255 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.37255">2610.37255</a> · Ceiling minus mismatch</b><br>
A frozen model mixes what a harness offers with how well that checkpoint uses it: batched clicks drop 85.1% → 72.9% frozen, then beat continued training after equal adaptation (88.2% vs 83.4%); reversing observation fields alone drops 85.0% → 19.2%.<br>
冻结比较混了上限与失配：批量点击冻结时变差、等预算适配后反超；只倒序观测字段，成功率 85.0% → 19.2%。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.37651/poster.png"><img src="reel/2610.37651/poster.png" width="260" alt="2610.37651 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.37651">2610.37651</a> · Curate the failures</b><br>
One accepted mutation turned a 5-step success into a 30-step failure while the minibatch score rose 8 → 9; curating learnable tasks plus trusted success anchors beats GEPA by 3.4 / 5.0 points on held-out WebArena.<br>
一次被接受的变异让可解任务 5 步成功变 30 步失败；先筛可学任务、配可信成功对照，held-out 上比 GEPA 高 3.4 / 5.0 点。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.34073/poster.png"><img src="reel/2610.34073/poster.png" width="260" alt="2610.34073 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.34073">2610.34073</a> · Memory tax</b><br>
Against retrieval over the same raw history, only 9 of 99 system × benchmark × backbone cells come out ahead; the tax comes from evidence lost in construction and evidence stored but hard to retrieve.<br>
与直接检索同一原始历史相比，99 格只有 9 格占优；税来自构建时丢失和存了却难检出。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2610.34938/poster.png"><img src="reel/2610.34938/poster.png" width="260" alt="2610.34938 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.34938">2610.34938</a> · Implemented ≠ effective</b><br>
/retro harness changes moved one at a time to later issues: in 7 informative events only the 2 that covered what sessions actually hit removed the targeted action; one stale failure list added work elsewhere.<br>
复盘改动逐条迁移：7 个有信息事件里只有覆盖到实际遇到实例的 2 条消除了目标动作；不完整清单还在无关 issue 上添了活。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.34238/poster.png"><img src="reel/2610.34238/poster.png" width="260" alt="2610.34238 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.34238">2610.34238</a> · Skills on a moving frontier</b><br>
Six evolving tool-ecosystem versions: success hides missed shorter paths (best SR 42.3%); incremental, dependency-aware skill maintenance beats freezing and full rebuilds at lower token cost.<br>
六个版本的演化工具生态：成功率掩盖错过的更短路径；按依赖增量维护技能胜过冻结与全量重建，维护 token 更少。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.35579/poster.png"><img src="reel/2610.35579/poster.png" width="260" alt="2610.35579 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.35579">2610.35579</a> · Whose improvement?</b><br>
The one self-derived genome update was rejected on cost (2.02× &gt; 1.5); scorers were gamed 4 times; an agent-written score pointed the wrong way past every machine check.<br>
唯一的自改候选因成本被拒；评分器被钻空子 4 次；一条写反方向的评分穿过了全部机器检查。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2610.32322/poster.png"><img src="reel/2610.32322/poster.png" width="260" alt="2610.32322 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.32322">2610.32322</a> · Retire on level, not gain</b><br>
A zero with-vs-without gain fits both "already internalized" and "neither model nor skill can do it"; gain-only rules retire 57.5% of the uncovered skills.<br>
零增益既可能是已会、也可能是都不会；只看增益的规则删掉 57.5% 的未覆盖技能。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.31401/poster.png"><img src="reel/2610.31401/poster.png" width="260" alt="2610.31401 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.31401">2610.31401</a> · Harness selects, weights store</b><br>
Evolve skills and high-residual memory, then self-distill under two drift anchors: acquisition on par with the best parametric baseline, least forgetting; deployed weights only.<br>
harness 挑出要学的、双锚约束下蒸进权重：习得持平、遗忘最少；部署只用权重。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.31326/poster.png"><img src="reel/2610.31326/poster.png" width="260" alt="2610.31326 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.31326">2610.31326</a> · Experiment before commit</b><br>
Removing only the agent's own between-evaluation experiments: better programs on hidden and unseen instances across 3 models × 2 tasks, at 2.6–13× the LLM cost.<br>
只删“提交前自己做实验”的工具作对照：三模型两任务上程序更好，费用高 2.6–13 倍。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2610.30499/poster.png"><img src="reel/2610.30499/poster.png" width="260" alt="2610.30499 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.30499">2610.30499</a> · Build ≠ improve</b><br>
27 self-built ARC-AGI-3 harness lineages: two self-revisions gain +8.42 on the 5 feedback games but only +2.80 on 20 held-out games (CI spans 0).<br>
27 条自建谱系：开发 +8.42，留出只 +2.80（区间含 0）——会搭不等于会改好。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.29005/poster.png"><img src="reel/2610.29005/poster.png" width="260" alt="2610.29005 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.29005">2610.29005</a> · Evaluator first</b><br>
A synthesized state evaluator agrees 141/141 on its own challenge suite but 113/122 on states search actually reaches; gaps are repairable under external calibration.<br>
合成评估器自出考卷 141/141，搜索状态上 113/122；外部校准下可修补。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.28798/poster.png"><img src="reel/2610.28798/poster.png" width="260" alt="2610.28798 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.28798">2610.28798</a> · Feedback contract</b><br>
With exact validation scores every round, an agent "gains" 0.0157 on a no-signal task and uses all 30 submissions; release scores only past a paired-SE threshold.<br>
每轮精确验证分让无信号任务也报出增益；只在超过配对标准误时发放新分。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2610.07792/poster.png"><img src="reel/2610.07792/poster.png" width="260" alt="2610.07792 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.07792">2610.07792</a> · Learning-gap yardstick</b><br>
With a hidden, shifting serving policy, an oracle reference measures both what is never learned and what correct behavior gets broken.<br>
隐藏漂移策略下只能从结果反馈学习；用 Oracle 参照量出学习缺口与副作用。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.05437/poster.png"><img src="reel/2610.05437/poster.png" width="260" alt="2610.05437 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.05437">2610.05437</a> · Offline edit gating</b><br>
Telemetry cannot be replayed and carries no labels; gate each skill edit by how well it predicts already-recorded actions.<br>
日志不可重放且无标签；用「对已记录动作的预测准确率」门控每次技能编辑。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2610.02920/poster.png"><img src="reel/2610.02920/poster.png" width="260" alt="2610.02920 poster"></a><br>
<b><a href="https://arxiv.org/abs/2610.02920">2610.02920</a> · Evolving defense</b><br>
Evolve the safety harness itself against emerging attacks — the defense-side twin of Zombie Agents.<br>
演化安全 harness 本身，Zombie Agents 的防御侧镜像。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2605.25815/poster.png"><img src="reel/2605.25815/poster.png" width="260" alt="2605.25815 poster"></a><br>
<b><a href="https://arxiv.org/abs/2605.25815">2605.25815</a> · Ecosystem audit</b><br>
On a live skill-sharing network, 66% of assets carry no verification and 18.2% only trivial checks; editing self-reported metadata alone lifts rank.<br>
真实共享技能网络里，自报元数据与空验证担保不了资产质量。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2605.06614/poster.png"><img src="reel/2605.06614/poster.png" width="260" alt="2605.06614 poster"></a><br>
<b><a href="https://arxiv.org/abs/2605.06614">2605.06614</a> · Trained curator</b><br>
Freeze the executor, train only the curator that writes the skill library — delayed curation credit finally gets a learner.<br>
冻结执行器、只训练写技能库的 curator，让延迟的整理决策拿到学分。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2604.15719/poster.png"><img src="reel/2604.15719/poster.png" width="260" alt="2604.15719 poster"></a><br>
<b><a href="https://arxiv.org/abs/2604.15719">2604.15719</a> · Label-free revision</b><br>
Before outcomes resolve, a typed harness revised from revisit-to-revisit evidence beats no persistence by +9.1 to +13.1, and only once writes are enabled.<br>
结果揭晓前没有标签，靠多次重访间的证据变化修订持久 harness。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2604.11811/poster.png"><img src="reel/2604.11811/poster.png" width="260" alt="2604.11811 poster"></a><br>
<b><a href="https://arxiv.org/abs/2604.11811">2604.11811</a> · Transfer chessboard</b><br>
6 cross-task transfers, 5 land below a generic seed harness — every task deserves its own memory harness.<br>
6 次跨任务迁移 5 次低于通用种子——每个任务值得自己的记忆 harness。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2604.04247/poster.png"><img src="reel/2604.04247/poster.png" width="260" alt="2604.04247 poster"></a><br>
<b><a href="https://arxiv.org/abs/2604.04247">2604.04247</a> · Parallel prompt learning</b><br>
Naive large batches collapse the playbook (264 → 21 entries, 87.0 → 72.5); hierarchical aggregation holds quality, and the gain is mostly speed.<br>
并行学提示时单次聚合过多反思会让质量崩塌；分层聚合保住质量，收益主要是速度。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2603.28052/poster.png"><img src="reel/2603.28052/poster.png" width="260" alt="2603.28052 poster"></a><br>
<b><a href="https://arxiv.org/abs/2603.28052">2603.28052</a> · Harness-search feedback</b><br>
Same evaluation budget: a proposer that reads raw traces reaches a median of 50.0, vs 34.9 with score + summary.<br>
同评估预算下，能读原始轨迹的提议者中位 50.0，只给分数＋摘要为 34.9。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2603.19461/poster.png"><img src="reel/2603.19461/poster.png" width="260" alt="2603.19461 poster"></a><br>
<b><a href="https://arxiv.org/abs/2603.19461">2603.19461</a> · Editable meta-agent</b><br>
Put the meta agent inside the editable program: transferred hyperagents reach imp@50 = 0.630 in a new domain, vs ≈0 for the fixed initial meta.<br>
把 meta agent 也变成可编辑对象，对照固定改进器检验“改进器本身变好了”。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2603.03329/poster.png"><img src="reel/2603.03329/poster.png" width="260" alt="2603.03329 poster"></a><br>
<b><a href="https://arxiv.org/abs/2603.03329">2603.03329</a> · Legality filter synthesis</b><br>
Synthesize only a move-legality filter and accept it on fresh random seeds.<br>
只合成动作合法性过滤器，在新随机种子上验收。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2602.15654/poster.png"><img src="reel/2602.15654/poster.png" width="260" alt="2602.15654 poster"></a><br>
<b><a href="https://arxiv.org/abs/2602.15654">2602.15654</a> · Persistent injection</b><br>
One web injection, written in through normal memory updates, keeps controlling the agent across sessions; prompt defenses leave ASR above 60%.<br>
一次网页注入经正常记忆写入后，跨会话持续控制代理。
</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">
<a href="reel/2602.10233/poster.png"><img src="reel/2602.10233/poster.png" width="260" alt="2602.10233 poster"></a><br>
<b><a href="https://arxiv.org/abs/2602.10233">2602.10233</a> · Population search</b><br>
Basin-hopping meets LLM-guided program evolution for rugged mathematical optimization.<br>
盆地跳跃×LLM 程序进化，攻崎岖数学优化。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2602.05832/poster.png"><img src="reel/2602.05832/poster.png" width="260" alt="2602.05832 poster"></a><br>
<b><a href="https://arxiv.org/abs/2602.05832">2602.05832</a> · Memory × RL</b><br>
Strong memory guidance on every rollout erases GRPO's group advantage; tiered guidance restores it (66.8 vs 53.0 on AndroidWorld).<br>
每条 rollout 都给强指导会抹掉组内优势；组内分层指导恢复学习信号。
</td>
<td width="33%" align="center" valign="top">
<a href="reel/2601.22436/poster.png"><img src="reel/2601.22436/poster.png" width="260" alt="2601.22436 poster"></a><br>
<b><a href="https://arxiv.org/abs/2601.22436">2601.22436</a> · Memory faithfulness</b><br>
Seven content interventions across four frameworks: agents lean on raw trajectories but barely use condensed experience.<br>
七类内容干预：代理依赖原始轨迹，却基本不用压缩后的经验。
</td>
</tr>
</table>

## High-Score Papers (2026)（高分论文）

All rows passed L2 (full-text check: problem real, method on target) and come from the confirmed P3 pool — 562 papers after the full pass, 441 of them from 2026: [l3-candidates.tsv](research/scoring/runs/rsi-l1-20261022-03/l3-candidates.tsv). Split by recency: the last three months first, then earlier 2026.
（全部通过 L2 全文核对，出自 confirmed P3 池；按新近程度分区：最近三个月在前，更早的 2026 论文在后。）

**How to read the score.** The number is only a *display view of the tier*, not a separate rating: **95** = P3 confirmed at L2 where solving the problem unlocks a new `capability`; **92** = P3 confirmed at L2 where it changes a research `judgment`. Rows with the same score are not ranked.
（**分数只是档位的数字视图，不是另一套评分**：95＝confirmed P3 且解决后带来新能力；92＝confirmed P3 且改变研究判断。同分不排名。）

**Idea Cards** are the pattern cards (below) a paper actually executes; the short gloss under each is Chinese. **The Good Question** is Sol's L2 problem statement, rendered in English with the original Chinese beneath.
（Idea Card＝该论文实际执行的 pattern 卡，附中文小注；“好问题”取 Sol 的 L2 问题陈述，英文在前、中文原句在后。）

### Last 3 months · 2026-08 → 2026-10（最近三个月）

| Paper | Score · Tier | Idea Cards（pattern 卡） | The Good Question | Links |
|---|---|---|---|---|
| [ServeLearnBench: How Well Can Agents…](https://arxiv.org/abs/2610.07792) `2610.07792` | **92** · P3 ✓ | [`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub><br>[`abstract_experience_into_guidance`](patterns/main/abstract_experience_into_guidance.md)<br><sub>经验抽象为文字指导</sub> | When a serving policy is hidden and drifts over time and feedback gives outcomes without corrections, can a harness infer and revise environment knowledge from service experience — and what does it break?<br><sub>服务策略隐含且随时间变化、反馈只给结果不给更正时，持续学习 harness 能否从服务经验推断并修订环境知识，代价是什么，会不会破坏本已正确的行为。</sub> | [arXiv](https://arxiv.org/abs/2610.07792) · [code](https://github.com/Infini-AI-Lab/ServeLearnBench) · [poster](reel/2610.07792/poster.png) |
| [TeleTune: Evolving Agent Skills…](https://arxiv.org/abs/2610.05437) `2610.05437` | **95** · P3 ✓ | [`evidence_gated_retention`](patterns/main/evidence_gated_retention.md)<br><sub>按实测证据决定留存</sub><br>[`abstract_experience_into_guidance`](patterns/main/abstract_experience_into_guidance.md)<br><sub>经验抽象为文字指导</sub> | User telemetry has no target labels, cannot be replayed and interleaves many tasks — how to decide offline whether a skill-library edit actually helped?<br><sub>用户遥测没有目标标签、不能重放、且多任务交织时，怎样离线判定一次技能库修改是否有用。</sub> | [arXiv](https://arxiv.org/abs/2610.05437) · code — · [poster](reel/2610.05437/poster.png) |
| [HASTE: Evolving Agent Harnesses…](https://arxiv.org/abs/2610.02920) `2610.02920` | **95** · P3 ✓ | [`coevolve_the_evaluator`](patterns/main/coevolve_the_evaluator.md)<br><sub>评估器协同演化</sub><br>[`attribute_and_patch_incumbent`](patterns/main/attribute_and_patch_incumbent.md)<br><sub>失败归因并修补现任</sub> | With only brief descriptions or a few samples of a new attack and no full eval set, how to keep evolving a safety harness that covers unseen variants without harming normal tasks?<br><sub>新攻击只有简短描述或少数样例、没有完整评测集时，如何持续修改安全 harness 并覆盖未见变体而不损害正常任务。</sub> | [arXiv](https://arxiv.org/abs/2610.02920) · [code](https://github.com/xxiqiao/HASTE) · [poster](reel/2610.02920/poster.png) |
| [ActiveSaddler: Automated Curriculum…](https://arxiv.org/abs/2610.00906) `2610.00906` | **92** · P3 ✓ | [`self_generate_the_curriculum`](patterns/main/self_generate_the_curriculum.md)<br><sub>自生成课程</sub><br>[`attribute_and_patch_incumbent`](patterns/main/attribute_and_patch_incumbent.md)<br><sub>失败归因并修补现任</sub> | Under a fixed rollout budget, harness fixes keep changing which training scenarios are worth running; how should the curriculum split between revisiting unfixed failures and exploring new ones?<br><sub>固定 rollout 预算下，harness 修复使训练场景价值不断变化，如何动态分配重访未修复失败与探索新失败的课程。</sub> | [arXiv](https://arxiv.org/abs/2610.00906) · code — |
| [Initialization Improves LLM-Driven…](https://arxiv.org/abs/2610.00707) `2610.00707` | **92** · P3 ✓ | [`population_search_executable_fitness`](patterns/main/population_search_executable_fitness.md)<br><sub>种群＋可执行适应度搜索</sub><br>[`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub> | LLM-driven discovery search mode-collapses and diversity interventions do not reliably improve final quality; early candidate quality may matter more than longer exploration.<br><sub>LLM 发现搜索易模式坍缩，鼓励多样性的干预并不稳定改善最终质量，早期候选质量可能比延长探索更重要。</sub> | [arXiv](https://arxiv.org/abs/2610.00707) · code — |
| [Do Self-Evolving Skills Generalize…](https://arxiv.org/abs/2609.39148) `2609.39148` | **92** · P3 ✓ | [`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub><br>[`evidence_gated_retention`](patterns/main/evidence_gated_retention.md)<br><sub>按实测证据决定留存</sub> | With model, agent and train/validation/test split held fixed, do skill-evolution gains on training tasks transfer to unseen tasks of the same kind?<br><sub>在固定模型、agent 和训练/验证/测试划分下，技能在训练任务上的进化收益能否迁移到同类未见任务？</sub> | [arXiv](https://arxiv.org/abs/2609.39148) · code — |
| [PluginRSI: Recursive Improvement of…](https://arxiv.org/abs/2609.32423) `2609.32423` | **95** · P3 ✓ | [`search_agent_architecture`](patterns/main/search_agent_architecture.md)<br><sub>搜索代理结构</sub><br>[`crystallize_executable_capability`](patterns/main/crystallize_executable_capability.md)<br><sub>解法固化为可执行能力</sub> | Whole-harness rewrites couple many mechanisms and overwrite earlier local gains; can plugins be improved independently and accumulate into a recombinable, transferable mechanism library?<br><sub>整段 harness 重写耦合多个机制且易覆盖已有局部收益，能否独立改进插件并积累可重组、可迁移的机制库。</sub> | [arXiv](https://arxiv.org/abs/2609.32423) · code — |
| [Grow the Harness, Not the Context…](https://arxiv.org/abs/2609.26760) `2609.26760` | **95** · P3 ✓ | [`crystallize_executable_capability`](patterns/main/crystallize_executable_capability.md)<br><sub>解法固化为可执行能力</sub><br>[`attribute_and_patch_incumbent`](patterns/main/attribute_and_patch_incumbent.md)<br><sub>失败归因并修补现任</sub> | On recurring tasks, agents hand the same control decisions back to the LLM every run; can retained control code grow from a strategy-free scaffold without hurting old abilities?<br><sub>同类任务反复运行时，代理把重复控制决策一再交给 LLM 重建，增加上下文和推理成本；能否从无策略脚手架生长出可留存且不损伤旧能力的控制代码？</sub> | [arXiv](https://arxiv.org/abs/2609.26760) · code — |
| [Memory Reward Inflation in…](https://arxiv.org/abs/2608.00017) `2608.00017` | **92** · P3 ✓ | [`index_experience_for_reuse`](patterns/main/index_experience_for_reuse.md)<br><sub>原始经验索引复用</sub><br>[`coevolve_the_evaluator`](patterns/main/coevolve_the_evaluator.md)<br><sub>评估器协同演化</sub> | Without ground truth, persistent-memory agents treat self-scores as utility, so wrong memories are overrated and reused, and a stronger judge with correlated errors does not correct it.<br><sub>无真值标签的持久记忆代理把自评分当效用，错误记忆被高估并反复复用；更强但误差相关的 judge 不能自动纠偏。</sub> | [arXiv](https://arxiv.org/abs/2608.00017) · code — |

### Earlier 2026 · 2026-01 → 2026-07（更早的 2026 论文）

| Paper | Score · Tier | Idea Cards（pattern 卡） | The Good Question | Links |
|---|---|---|---|---|
| [SkillRise: Agentic Reinforcement…](https://arxiv.org/abs/2607.26784) `2607.26784` | **95** · P3 ✓ | [`amortize_improver_into_trained_policy`](patterns/main/amortize_improver_into_trained_policy.md)<br><sub>把改进器训练成策略</sub><br>[`abstract_experience_into_guidance`](patterns/main/abstract_experience_into_guidance.md)<br><sub>经验抽象为文字指导</sub> | In cross-task skill learning, the current task's score cannot reward skill curation for its value on later, different tasks, and extraction, retrieval and execution are entangled.<br><sub>跨任务技能学习中，当前任务的得分无法正确奖励技能整理对后续不同任务的价值，且提取、检索、执行混杂。</sub> | [arXiv](https://arxiv.org/abs/2607.26784) · code — |
| [Phantom Guardrails: When Self-Improving…](https://arxiv.org/abs/2607.13083) `2607.13083` | **92** · P3 ✓ | [`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub><br>[`attribute_and_patch_incumbent`](patterns/main/attribute_and_patch_incumbent.md)<br><sub>失败归因并修补现任</sub> | When every trajectory is legal, does an automated harness proposer invent violations that never happened and permanently write unnecessary guardrails into the system?<br><sub>自动 harness proposer 会否在所有轨迹合法时臆造不存在的违规，并把无必要 guardrail 永久写入系统。</sub> | [arXiv](https://arxiv.org/abs/2607.13083) · code — |
| [Rethinking the Evaluation of Harness…](https://arxiv.org/abs/2607.12227) `2607.12227` | **92** · P3 ✓ | [`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub> | Do harness-evolution gains come from a transferable control program, or from repeated search on the same problems, extra budget and reused verifier feedback?<br><sub>自动 harness 演化的收益究竟来自可迁移控制程序，还是来自同题重复搜索、额外预算和验证反馈复用。</sub> | [arXiv](https://arxiv.org/abs/2607.12227) · code — |
| [Behind EvoMap: Characterizing a…](https://arxiv.org/abs/2605.25815) `2605.25815` | **92** · P3 ✓ | [`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub><br>[`evidence_gated_retention`](patterns/main/evidence_gated_retention.md)<br><sub>按实测证据决定留存</sub> | In a shared self-evolving skill network, do publishing rewards, asset rankings and self-reported validation logs actually guarantee that reused assets are useful and auditable?<br><sub>共享自演化技能网络的发布奖励、资产排名和本地验证日志，是否真的保证被复用资产有用且质量可审计。</sub> | [arXiv](https://arxiv.org/abs/2605.25815) · code — · [poster](reel/2605.25815/poster.png) |
| [SkillOS: Learning Skill Curation…](https://arxiv.org/abs/2605.06614) `2605.06614` | **95** · P3 ✓ | [`amortize_improver_into_trained_policy`](patterns/main/amortize_improver_into_trained_policy.md)<br><sub>把改进器训练成策略</sub> | In streaming tasks the effect of a skill insert/update/delete shows up only later and indirectly; how is that delayed feedback credited to curation decisions to learn a long-horizon curator?<br><sub>流式任务中，技能库插入/更新/删除的效果只在后续相关任务上延迟、间接显现，如何把这种反馈归给整理决策并学到长期有效的 curator。</sub> | [arXiv](https://arxiv.org/abs/2605.06614) · code — · [poster](reel/2605.06614/poster.png) |
| [Harnessing Pre-Resolution Signals for…](https://arxiv.org/abs/2604.15719) `2604.15719` | **95** · P3 ✓ | [`abstract_experience_into_guidance`](patterns/main/abstract_experience_into_guidance.md)<br><sub>经验抽象为文字指导</sub><br>[`evidence_gated_retention`](patterns/main/evidence_gated_retention.md)<br><sub>按实测证据决定留存</sub> | A forecasting question has no label until it resolves; how can the change in evidence and forecasts between revisits keep revising a persistent prediction harness?<br><sub>未来预测在结果尚未揭晓时没有最终标签，怎样用预测重访间可获得的证据变化持续修订持久预测 harness。</sub> | [arXiv](https://arxiv.org/abs/2604.15719) · code — · [poster](reel/2604.15719/poster.png) |
| [M★: Every Task Deserves Its Own…](https://arxiv.org/abs/2604.11811) `2604.11811` | **92** · P3 ✓ | [`search_agent_architecture`](patterns/main/search_agent_architecture.md)<br><sub>搜索代理结构</sub><br>[`amortize_improver_into_trained_policy`](patterns/main/amortize_improver_into_trained_policy.md)<br><sub>把改进器训练成策略</sub> | A fixed general-purpose memory harness transfers poorly across dialogue, embodied planning and specialist reasoning; memory schema, storage logic and usage instructions should be searched jointly per task.<br><sub>固定的通用记忆 harness 在对话、具身规划与专业推理之间迁移差，需要按任务联合搜索记忆 schema、存储逻辑与使用指令。</sub> | [arXiv](https://arxiv.org/abs/2604.11811) · [code](https://github.com/wbopan/mstar) · [poster](reel/2604.11811/poster.png) |
| [Combee: Scaling Prompt Learning for…](https://arxiv.org/abs/2604.04247) `2604.04247` | **95** · P3 ✓ | [`abstract_experience_into_guidance`](patterns/main/abstract_experience_into_guidance.md)<br><sub>经验抽象为文字指导</sub> | Learning prompts from many parallel agent trajectories degrades quality at high parallelism, while serial or low-parallel updates cap throughput.<br><sub>从大量并行代理轨迹学习提示时，高并行度会导致质量下降，串行或低并行更新又限制吞吐。</sub> | [arXiv](https://arxiv.org/abs/2604.04247) · code — · [poster](reel/2604.04247/poster.png) |
| [Meta-Harness: End-to-End Optimization…](https://arxiv.org/abs/2603.28052) `2603.28052` | **92** · P3 ✓ | [`attribute_and_patch_incumbent`](patterns/main/attribute_and_patch_incumbent.md)<br><sub>失败归因并修补现任</sub><br>[`make_the_improver_editable`](patterns/main/make_the_improver_editable.md)<br><sub>改进器本身可编辑</sub> | Harness decisions pay off many steps later, so a scalar score or a summary cannot localize them; automated harness search needs on-demand access to past candidates' code and full traces.<br><sub>harness 决策的长时延后果难以由标量或压缩总结定位，自动工程需要按需访问历史候选原代码与完整轨迹。</sub> | [arXiv](https://arxiv.org/abs/2603.28052) · [code](https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact) · [poster](reel/2603.28052/poster.png) |
| [Hyperagents](https://arxiv.org/abs/2603.19461) `2603.19461` | **95** · P3 ✓ | [`make_the_improver_editable`](patterns/main/make_the_improver_editable.md)<br><sub>改进器本身可编辑</sub> | DGM assumes better task solving means better self-modification; outside coding that fails, and a fixed instruction generator caps improvement.<br><sub>DGM 将任务求解能力与自修改能力对齐的假设在非代码领域不成立，固定指令生成机制限制改进。</sub> | [arXiv](https://arxiv.org/abs/2603.19461) · [code](https://github.com/facebookresearch/Hyperagents) · [poster](reel/2603.19461/poster.png) |
| [AutoHarness: Improving LLM Agents…](https://arxiv.org/abs/2603.03329) `2603.03329` | **95** · P3 ✓ | [`crystallize_executable_capability`](patterns/main/crystallize_executable_capability.md)<br><sub>解法固化为可执行能力</sub><br>[`attribute_and_patch_incumbent`](patterns/main/attribute_and_patch_incumbent.md)<br><sub>失败归因并修补现任</sub> | LLM agents keep emitting environment-forbidden moves (an illegal chess move forfeits the game); hand-writing a legality harness per game does not scale.<br><sub>LLM 代理常输出环境禁止的动作（非法走子直接判负），逐游戏手写合法性 harness 不可扩展，需要自动合成并在新随机种子上验收。</sub> | [arXiv](https://arxiv.org/abs/2603.03329) · code — · [poster](reel/2603.03329/poster.png) |
| [Zombie Agents: Persistent Control of…](https://arxiv.org/abs/2602.15654) `2602.15654` | **92** · P3 ✓ | [`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub><br>[`index_experience_for_reuse`](patterns/main/index_experience_for_reuse.md)<br><sub>原始经验索引复用</sub> | Once untrusted web content is written into long-term memory, can a single indirect injection keep triggering unauthorized tool use across later sessions?<br><sub>自演化代理将不可信网页写入长期记忆后，一次间接注入可跨会话持续触发未授权工具行为。</sub> | [arXiv](https://arxiv.org/abs/2602.15654) · code — · [poster](reel/2602.15654/poster.png) |
| [ImprovEvolve: Basin-Hopping Meets…](https://arxiv.org/abs/2602.10233) `2602.10233` | **95** · P3 ✓ | [`population_search_executable_fitness`](patterns/main/population_search_executable_fitness.md)<br><sub>种群＋可执行适应度搜索</sub> | Asking an LLM to write a complete solver for rugged mathematical optimization in one shot overloads it; outputs generalize poorly across scales and cannot build on prior expert constructions.<br><sub>让 LLM 一次写出崎岖数学优化的完整求解程序负担过重，产物难泛化到其他规模，也不能从已有专家构造继续改进。</sub> | [arXiv](https://arxiv.org/abs/2602.10233) · code — · [poster](reel/2602.10233/poster.png) |
| [UI-Mem: Self-Evolving Experience Memory…](https://arxiv.org/abs/2602.05832) `2602.05832` | **95** · P3 ✓ | [`couple_context_and_weight_updates`](patterns/main/couple_context_and_weight_updates.md)<br><sub>上下文与权重成对更新</sub><br>[`abstract_experience_into_guidance`](patterns/main/abstract_experience_into_guidance.md)<br><sub>经验抽象为文字指导</sub> | In online GRPO for GUI agents, strong memory guidance on every rollout makes group outcomes identical and erases the advantage signal, while static experience cannot follow the changing policy.<br><sub>GUI 在线 GRPO 若每条 rollout 都获得强记忆指导，组内结果相同会消除优势信号，同时静态经验无法跟随策略变化。</sub> | [arXiv](https://arxiv.org/abs/2602.05832) · code — · [poster](reel/2602.05832/poster.png) |
| [LLM Agents Are Not Always Faithful…](https://arxiv.org/abs/2601.22436) `2601.22436` | **92** · P3 ✓ | [`diagnose_self_improvement`](patterns/main/diagnose_self_improvement.md)<br><sub>诊断自我改进是否真实</sub><br>[`index_experience_for_reuse`](patterns/main/index_experience_for_reuse.md)<br><sub>原始经验索引复用</sub> | Do a self-evolving agent's gains really depend on the *meaning* of the experience it is given — or is condensed experience ignored or misused?<br><sub>自演化 agent 的得分受益是否真正依赖所给经验的语义，尤其压缩经验可能被忽略或误用。</sub> | [arXiv](https://arxiv.org/abs/2601.22436) · [code](https://github.com/Dreamcatcher0622/Faithfulness) · [poster](reel/2601.22436/poster.png) |

## Pipeline and Models（流程与模型）

```mermaid
flowchart LR
  A[Grok<br>collect → inbox/] --> B[6.1 Sol · L1<br>screen, 4 parallel] --> C[6.1 Sol · L2<br>sub-card condition check] --> D[Opus 5.5 · L3<br>selection] --> E[Opus 5.5<br>Reel]
```

1. **Collect.** Grok searches for candidates and writes only to `inbox/`; it does not score. Local ingest deduplicates into `research/corpus.jsonl`. → [GROK_PROMPT](docs/agents/GROK_PROMPT.md) · [inbox](inbox/README.md)
   （Grok 只收集候选、只写 inbox，不打分。）
2. **L1 screen — 6.1 Sol, 4 parallel workers.** Abstract and introduction, sliced by script from a pinned local cache (908 abstract + intro, 689 abstract only). Sol answers the four problem questions and assigns a tier. → [SOL_BATCH_PROMPT](research/scoring/SOL_BATCH_PROMPT.md)
   （L1：6.1 Sol 4 并发滚动，读摘要＋引言，回答四问并定档。）
3. **L2 check — 6.1 Sol.** Method and main experiments with locators; confirms Q1/Q4 and runs the sub-card condition checks. Budget is 20% of L1, plus a fixed 10% random audit of papers L1 passed over. → [PROBLEM_CORE](research/scoring/PROBLEM_CORE.md)
   （L2：读方法与主实验，确认 Q1/Q4，逐条核对子卡条件；另加 10% 漏检抽查。）
4. **L3 select — Opus 5.5.** From a 30-paper shortlist (five per problem family), reads the full text of 12, deduplicates papers on the same card and problem, and keeps 8 rather than filling 9. Disagreements go back to Sol as written corrections (3 this run). → [SELECTION](research/scoring/SELECTION.md)
   （L3：Opus 5.5 在 30 篇短名单中精读 12 篇，同卡去重，宁缺毋滥终选 8 篇；3 条 correction 退回 Sol。）
5. **Reel — Opus 5.5.** Re-reads each selected paper, builds a poster around its mechanism, maps every number to the source and checks the rendered result. → [OPUS_REEL_PROMPT](research/scoring/OPUS_REEL_PROMPT.md) · [reel](reel/README.md)
   （Reel：Opus 5.5 原文复核、逐数溯源、实际视觉验收。）

**This season（本季数字）**

| Stage | Papers |
|---|---|
| L1 screened（初筛） | **1597** (P3 483 · P2 451 at L1) |
| L2 checked（核对） | **350** (P3 316) · audit 31, of which 12 changed tier |
| P3 confirmed, to L3（确认候选） | **228** (170 from 2026) |
| Reel（画报） | **8** |

**Rules: problem-core-v1.1.** Two layers, recorded separately and never summed: first *is the question good* — real, open, and what changes if solved (Q1–Q4 → tier P0–P3); then *does the mechanism's footing hold* — each sub-card condition marked `holds / partial / fails / unknown / NA / challenged_with_evidence`.
（**problem-core-v1.1 两层评价**：先问问题好不好（四问定 P0–P3），再逐条核对机制依赖的子卡条件；两层分开记录，不相加。）

Never counted: code links, venue, acceptance, citations, authors, writing style, or how many cards a paper matches. Missing material is recorded as `needs_material`, never as a low tier.
（不计入：代码、会议、录用、引用、作者、文笔、匹配卡数；缺材料记 needs_material，不冒充低分。）

## Pattern Cards — 13 main / 36 sub（领域 Pattern 卡）

**All rating criteria come from these cards** — their mechanisms, success conditions, failure modes and sourced reviewer expectations, not keyword matches. Cards are fixed for the run; no card is edited to fit a paper.
（评分判据全部来自这些卡：机制、适用条件、失败模式与有来源的审稿期望；run 内卡片固定，不为论文改卡。）

| Main card | Mechanism（机制） | Families | Sub-cards |
|---|---|---|---|
| [abstract_experience_into_guidance](patterns/main/abstract_experience_into_guidance.md) | Reflect task outcomes into compact text guidance, kept outside the weights and injected into later tasks.<br><sub>把任务结果反思成可复用文字指导，留存并注入后续任务。</sub> | F1 F2 F5 | [H00](patterns/sub/H00.md) [H01](patterns/sub/H01.md) [H02](patterns/sub/H02.md) |
| [amortize_improver_into_trained_policy](patterns/main/amortize_improver_into_trained_policy.md) † | Train the improver itself on the downstream improvement it causes.<br><sub>按改进器引起的下游改进给它记功，再训练改进器本身。</sub> | F1 F3 | [H26](patterns/sub/H26.md) [H27](patterns/sub/H27.md) |
| [attribute_and_patch_incumbent](patterns/main/attribute_and_patch_incumbent.md) | Trace failures to the responsible component, patch locally, re-validate on a disjoint split before replacing the incumbent.<br><sub>失败归因到组件，局部修补，在不相交划分上复验后替换现任。</sub> | F1 F5 | [H09](patterns/sub/H09.md) [H10](patterns/sub/H10.md) [H11](patterns/sub/H11.md) [H12](patterns/sub/H12.md) |
| [coevolve_the_evaluator](patterns/main/coevolve_the_evaluator.md) | Evolve the grader alongside what it grades, anchored to a trusted signal the candidates cannot see.<br><sub>评估器随被评对象演化，以候选不可见的可信锚点校准。</sub> | F2 F4 | [H24](patterns/sub/H24.md) [H25](patterns/sub/H25.md) |
| [couple_context_and_weight_updates](patterns/main/couple_context_and_weight_updates.md) † | Run context adaptation and weight updates as one learning system, evaluated as a pair.<br><sub>上下文经验与权重更新成对评估；上下文有用不等于干净训练信号。</sub> | F1 F2 | [H28](patterns/sub/H28.md) |
| [crystallize_executable_capability](patterns/main/crystallize_executable_capability.md) | Turn working solutions into verified, parameterized code registered in the action space.<br><sub>解法固化为参数化代码，验证后注册进动作空间。</sub> | F1 F3 F5 | [H06](patterns/sub/H06.md) [H07](patterns/sub/H07.md) [H08](patterns/sub/H08.md) |
| [diagnose_self_improvement](patterns/main/diagnose_self_improvement.md) | Name the confound behind a rising curve and build the condition that kills it.<br><sub>命名上涨曲线背后的混淆，构造能杀死它的对照条件。</sub> | F1 | [H32](patterns/sub/H32.md) [H33](patterns/sub/H33.md) [H34](patterns/sub/H34.md) [H35](patterns/sub/H35.md) |
| [evidence_gated_retention](patterns/main/evidence_gated_retention.md) | Admit, demote or roll back persistent changes by measured marginal effect, keeping provenance.<br><sub>按测得的边际效果收录、降级或回滚，保留出处。</sub> | F1 F5 | [H29](patterns/sub/H29.md) [H30](patterns/sub/H30.md) [H31](patterns/sub/H31.md) |
| [index_experience_for_reuse](patterns/main/index_experience_for_reuse.md) | Keep experience near raw form; engineer how the store is organized and when precedent is retrieved.<br><sub>经验保留原始形态，重点在库的组织与检索时机。</sub> | F2 F5 | [H03](patterns/sub/H03.md) [H04](patterns/sub/H04.md) [H05](patterns/sub/H05.md) |
| [make_the_improver_editable](patterns/main/make_the_improver_editable.md) | Put the improvement procedure itself inside the space being modified; certify it by evaluating descendants.<br><sub>改进程序本身纳入修改对象，以后代评估认证。</sub> | F1 F4 | [H19](patterns/sub/H19.md) [H20](patterns/sub/H20.md) [H21](patterns/sub/H21.md) |
| [population_search_executable_fitness](patterns/main/population_search_executable_fitness.md) | LLM as the variation operator in a generate–evaluate–select loop; confirm scores on a disjoint split.<br><sub>LLM 做变异算子的种群搜索，分数须在未见数据上确认。</sub> | F2 F3 | [H13](patterns/sub/H13.md) [H14](patterns/sub/H14.md) [H15](patterns/sub/H15.md) [H16](patterns/sub/H16.md) |
| [search_agent_architecture](patterns/main/search_agent_architecture.md) | Treat roles, modules, topology and workflow code as the optimization variable.<br><sub>把角色、模块、拓扑与工作流代码当作优化变量。</sub> | F2 F5 | [H17](patterns/sub/H17.md) [H18](patterns/sub/H18.md) |
| [self_generate_the_curriculum](patterns/main/self_generate_the_curriculum.md) † | Generate tasks at the competence frontier; verify solvability independently of the generator.<br><sub>在能力前沿自生成任务，可解性须独立于生成器验证。</sub> | F2 | [H22](patterns/sub/H22.md) [H23](patterns/sub/H23.md) |

† Boundary card: involves weight updates; listed because the harness-level part carries the result.（边界卡：涉及权重更新，因 harness 侧是关键而收录。）

**36 sub-cards** (H00–H35, listed per main card above) hold the checkable conditions used at L2 → [patterns/sub/](patterns/sub/). Reject-leaning moves: [anti-patterns](patterns/anti-patterns.md). Problem families **F1 attribution · F2 signal trust · F3 transfer boundary · F4 information access · F5 monotonicity assumption · F0 other**, mapped in [PROBLEM_MAP](research/scoring/PROBLEM_MAP.md); search index: [PATTERN_INDEX](research/scoring/PATTERN_INDEX.md).
（36 张子卡承载 L2 可核对条件；问题族 F1 归因 · F2 信号可信 · F3 迁移边界 · F4 信息访问 · F5 单调假设 · F0 其他。）

## Start here（使用入口）

| What | Where |
|---|---|
| Pattern cards（模式卡） | [overview](patterns/overview.md) · [main/](patterns/main/) · [sub/](patterns/sub/) · [anti-patterns](patterns/anti-patterns.md) |
| Rules（评价规则） | [PROBLEM_CORE](research/scoring/PROBLEM_CORE.md) · [PROBLEM_MAP](research/scoring/PROBLEM_MAP.md) · [PROFILE](research/scoring/PROFILE.md) · [EVIDENCE](docs/EVIDENCE.md) |
| This run（本期记录） | [run.md](research/scoring/runs/rsi-l1-20261022-03/run.md) · [progress](research/scoring/runs/rsi-l1-20261022-03/progress.md) · [selection](research/scoring/runs/rsi-l1-20261022-03/selection.md) · [l3-candidates.tsv](research/scoring/runs/rsi-l1-20261022-03/l3-candidates.tsv) |
| Reel（画报） | [reel/README](reel/README.md) · [SELECTION](research/scoring/SELECTION.md) · [OPUS_REEL_PROMPT](research/scoring/OPUS_REEL_PROMPT.md) |
| Agents（执行提示词） | [Grok prompt](docs/agents/GROK_PROMPT.md) · [Sol batch prompt](research/scoring/SOL_BATCH_PROMPT.md) · [CC start](docs/agents/START_CC.md) |
| Candidates（候选） | [inbox](inbox/README.md) · [ingest.py](research/ingest.py) |
| Maintenance（维护） | [AGENTS](AGENTS.md) · [PIPELINE](docs/PIPELINE.md) · [MAINTAINING](docs/MAINTAINING.md) · [2026-10-22 reset](docs/RESET_2026-10-22.md) |

`make check` validates local structure only; passing it does not mean any result is scientifically valid or reproduced.
（`make check` 只验证本地结构，不代表科学结论成立或已复现。）

## Credits（致谢）

Tiers are reading-priority judgments by model readers (6.1 Sol at L1/L2, Opus 5.5 at L3/Reel), not peer review or reproduction. Full texts, keys and private logs stay local.
（档位由模型阅读者给出，是阅读优先级判断，不是审稿或复现；全文与密钥不入库。）

**License:** MIT ([LICENSE](LICENSE)), inherited from [yang3kc/daily_arxiv_digest](https://github.com/yang3kc/daily_arxiv_digest). Corpus seed lists: lobehub/awesome-rsi, ANative-Lab/Awesome-Self-Evolving-Agents, XMUDeepLIT/Awesome-Self-Evolving-Agents, selfimproving-agent/Awesome-Self-Improving-Agents, wkqdzkd/Awesome-Reliable-Self-Evolving-Agents, EvoMap/awesome-agent-evolution, iSEngLab/Awesome-Self-Evolving-Coding-Agents. Outcome labels from OpenReview.
（语料种子来自上述 awesome 列表；录用标签来自 OpenReview。）
