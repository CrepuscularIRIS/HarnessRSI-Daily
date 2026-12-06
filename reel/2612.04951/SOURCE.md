# 2612.04951 · The Economics of LLM-Driven Program Search — 数字与主张对照表

- 论文：The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve（arXiv 2612.04951v1，2026-12-03；作者 Tuyen (Harry) Tran、Raffay Hamid，取自本地 inbox/2026-12-04-0930.jsonl 的 abs 页记录，缓存正文不含作者行）
- 全文材料：research/fulltext/2612.04951.txt（**节选缓存**，仅本地：摘要、§1、§3.1–§3.4（§3.4 末句截断）、§8 前半至 Limitations "a level result does not show tha[…]" 可见；§2、§3.5、§4–§7、§8 后半与全部附录不在缓存；无 .full.txt，不联网补抓）。逐格数值（Table 3–7）与 SFPG 设计细节因此不可见，本张只写摘要与 §1 / §3 / §8 可见的数字。
- 初筛记录：L1 batches/inc-l1-30#2612.04951 → L2 batches/inc-l2-40#2612.04951（P3 / confirmed / to_l3，F1、F5，judgment；主卡 population_search_executable_fitness + search_agent_architecture + diagnose_self_improvement；q1 measured_own、q2 challenges_barrier、q4 fits；子卡 9 项——5 成立 / 3 部分 / 1 challenged_with_evidence）。本期程序化复核 L2 两条 facts 与 poster 所用 37 个字符串，全部在缓存定位，无 correction。
- 引文转写说明：下表英文引文按缓存抄写；缓存由 HTML 转文本、引用标记被剥离后留下多余空格（如 "(Table 6 )"、"Independent Sampling , Random-Parent"），表中按常规间距抄写，并以 […] 省略被剥离的引用或跳过的句子。
- 海报：reel/2612.04951/poster.html（1800×1340 深墨绿横版，"每次尝试携带什么 + 换记账单位名次互换 · 三发现卡 · 优先序 · 任务筛选条 · 读法边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 刊头 · F1/F5 · judgment | 问题族与 q3 | L2 记录 |
| 刊头 · B 类：匹配成本的搜索比较协议 | 本项目的收录判定（见下文"范围与证据等级"） | 本期编辑判断（docs/EVIDENCE.md） |
| 标题 · 等算力下演化系统没有明显胜过简单贪心 | "At equal computational cost, no evolutionary system is clearly better than Greedy and Parallel Greedy Search, two controls that build on the best program." | 摘要 |
| 标题 · 模型优先，其次简单贪心，最后更多尝试 | "an order of priority (model first, a simple greedy loop second, compute budget last)" | 摘要 |
| 导语 · 三个输入 | "Its outcome depends on three inputs, the model that proposes changes, the search method that selects parents, and the compute budget." | 摘要 |
| 导语 · 先前工作一次只变一个输入、成本单位各异 | "Earlier works mostly vary one input at a time and use different computational cost units, tasks and scoring, so they cannot show how to divide a budget among them."；"Some papers count attempts […], others count model calls […], others count dollars […] or compute […]." | 摘要；§1 |
| 导语 · 20 任务 / 6 领域、7 方法、9 模型 / 3 家族、同一共享环境 | "spanning 20 tasks in six domains, seven search methods (three open evolutionary systems, four simple controls) and nine models from three families, all scored in one shared environment" | 摘要 |
| 导语 / 图 ① · 四个控制逐项加料 | "The four controls are Independent Sampling, Random-Parent Search (Random-Parent), Greedy Search (Greedy) and Parallel Greedy Search (Parallel Greedy), and each adds one ingredient to the one before." | §3.1 |
| 导语 · 三种成本单位、系统自身额外调用计入 | "We count computational cost per attempt, per net token and per token rate unit (TRU)."；"ShinkaEvolve’s meta-recommendations and CodeEvolve’s meta-prompting add model calls, and these calls count toward each run’s net tokens and TRU." | §3.4；§3.1 |
| 导语 · 三条结论 | "the computational cost unit decides which method leads"；"a stronger model achieves more than a better search method for Claude and Qwen, and about as much for Codex"；"a larger compute budget gives diminishing returns" | 摘要 |
| 行 A 副题 · 每次尝试的三步 | "All seven methods run attempts in the same way. In each attempt, a coding agent proposes a change to a program, the evaluator scores the result, and the method decides which program the next attempt builds on." | §3.1 |
| 图 ① · 控制组一段"同一提示 · 回复完整程序" | "The controls share one prompt and reply with a full program" | §3.1 |
| 图 ① · 已发表系统"各自提示 · 多数回复 diff" | "the published systems use their own prompts and mostly reply with diffs" | §3.1 |
| 图 ① · 三个系统都有"档案进提示" | "The published systems are OpenEvolve […], ShinkaEvolve […] and CodeEvolve […], which keep archives of earlier programs and show several of them in each prompt." | §3.1 |
| 图 ① · OpenEvolve 无"交叉 / 自改提示" | "ShinkaEvolve and CodeEvolve also combine programs and change their own prompts during a run, and OpenEvolve does neither." | §3.1 |
| 图 ① · "额外调用计入 token"（仅 ShinkaEvolve / CodeEvolve） | "ShinkaEvolve’s meta-recommendations and CodeEvolve’s meta-prompting add model calls, and these calls count toward each run’s net tokens and TRU. These systems also spend more per attempt, because each prompt carries earlier programs and extra calls summarise or edit prompts." | §3.1 |
| 图 ① · Greedy 注"始终建立在目前最佳程序上" | "Greedy Search, which always builds on the best program found so far" | §1 |
| 图 ① · Parallel Greedy 注"多条贪心链并行" | "parallel chains add an improvement for Claude and Codex"；SFPG "hands each chain from a strong model to a computationally cheaper one" | §8；摘要 |
| 图 ① · Random-Parent 注"建立在另一个程序上，而不是最佳程序" | "building on the best program yields about three times the improvement per net token of building on another program"——把"另一程序"对应到 Random-Parent 是按阶梯顺序与名称的读法 | §8（读法） |
| 图 ① · Independent Sampling 注"阶梯起点；具体规则在原文附录（不在缓存）" | "Table 2 lists the seven methods, and Appendix F gives the exact rules and settings of every method." | §3.1 |
| 图 ① 图例 · 输入占净 token 86%–95% | "Input makes up 86% to 95% of a run’s net tokens across the seven methods and three model families, so net tokens mainly measure how much context a method sends to the model." | §3.4 |
| 图 ② · 同一批 Codex 运行、换单位第一名易主 | "In our runs with the Codex models, CodeEvolve ranks first when every method receives the same number of attempts, but Parallel Greedy Search ranks first when every method receives the same token budget." | §1 |
| 图 ② · 按尝试次数 Codex 与 Qwen 上演化系统第一、净 token 多达中位 4.3 倍 | "Per attempt, an evolutionary system ranks first for Codex and Qwen, but these systems use up to 4.3 times the median net tokens." | 摘要 |
| 图 ② · 虚线框只表示"不是第一"；其余名次不在缓存 | 缓存缺 §4–§5（Table 3–7） | 本期核对 |
| 图 ② 读法 · 先统一成本单位再谈方法 | "The choice of computational cost unit can even reverse a ranking." | §1（本席概括） |
| 行 A 注 · 每次尝试花得少得多 | "Greedy and Parallel Greedy match or beat the published systems at equal computational cost mainly because they require far less per attempt (Sections 4.1 and 4.2)." | §8 |
| 发现 ① · "没有明显更好"的区间含义 | "With 30 task-seed groups per family, the 95% interval of a paired net win reaches about 0.3 on each side of the estimate (Table 6), so a smaller difference reads as level" | §8 |
| 发现 ② · 同任务获胜概率 | "Measured as the chance of winning on the same task, a stronger model achieves more than a better search method for Claude and Qwen, and about as much for Codex (Section 5.2 and Table 7)." | §8 |
| 发现 ② · 每净 token 更强模型都是更好的选择 | "A stronger model comes first, because per net token it was the better choice in every family we tested." | §8 |
| 发现 ② · 便宜模型接手一段、省 TRU 不省净 token、限于所测设置 | "The strong-first test shows that a computationally cheaper model can replace the strong one for part of a run, which cuts TRU but not net tokens (Section 7.2)."；"Because the study measures each input at a few fixed settings, it says what each input achieves at those settings, and how the inputs combine across their whole range remains open." | §8 |
| 发现 ③ · 1,000 → 3,000 次尝试三倍成本无明显改进 | "With Sonnet on three tasks, going from 1,000 to 3,000 attempts tripled the computational cost with no clear improvement." | 摘要 |
| 发现 ③ · 拆成重启无益 | "Extra compute budget shows diminishing returns, and splitting it into fresh runs did not help (Sections 6.1 and 6.2)." | §8 |
| 小图 · 两条成本条 1 : 3、"质量：无明显改进" | 同上两条；条长按"三倍"画，质量只写"无明显改进" | 摘要（**示意**） |
| 优先序三行 | "A stronger model comes first […] It should run with Greedy or Parallel Greedy, which build on the best program. Where TRU matter, a computationally cheaper model can take over part of the run, as in SFPG, and additional attempts bring only modest returns."；"model first, a simple greedy loop second, compute budget last" | §8；摘要 |
| SFPG 卡 · 强模型起手、便宜模型接链 | "Strong-First Parallel Greedy Search (SFPG), which hands each chain from a strong model to a computationally cheaper one." | 摘要 |
| SFPG 卡 · 留出任务上质量相当、0.16–0.70× TRU | "On held-out tasks it matches the quality of Parallel Greedy Search and the open systems at 0.16-0.70 times their computational cost in token rate units."；"tests each one on the unseen tasks, which played no part in their design" | 摘要；§3.1 |
| SFPG 卡 · 条件（多数未见任务测试只用 Claude、SFPG 也跑 Codex、Qwen 未定） | "Most unseen-task tests used Claude models only. BG was also tested across families, and SFPG also ran with Codex, so transfer of the strong-first rule to Qwen remains open." | §8 Limitations |
| 简单控制读数 · Greedy 明显胜 Independent Sampling | "Among the control methods, Greedy clearly beats Independent Sampling for Claude and Codex (Section 4.2)." | §8 |
| 简单控制读数 · 建在最佳程序 ≈ 3 倍每净 token 改进 | "For Codex and Qwen, building on the best program yields about three times the improvement per net token of building on another program, and parallel chains add an improvement for Claude and Codex (Section 4.3)." | §8 |
| 简单控制读数 · BG 多约 3 个百分点余量 | "On unseen tasks, BG adds about 3 percentage points of headroom over Greedy (Section 7.1)."（BG = Backtracking Greedy Search） | §8；§3.1 |
| 简单控制读数 · "相邻两级之差就是那一样料的价钱" | 对"each adds one ingredient to the one before"设计的读法 | §3.1（本席概括） |
| 任务筛选条 · 六个领域 | "We use 20 tasks from published benchmarks and problems, sorted into six groups by what the program builds or chooses."；六个分组的项目符号标题依次为 "Mathematical constructions" / "Performance engineering" / "Machine-learning design" / "Control" / "Black-box and engineering optimization" / "Programming" | §3.2 |
| 任务筛选条 · 一半过于饱和 | "Half the tasks, including popular ones, are too saturated to rank methods." | 摘要 |
| 任务筛选条 · 六个有余量任务来自五个领域 = 主比较 | "the main comparisons rest on six headroom tasks from five of the six domains" | §8 Limitations |
| 任务筛选注 · 13/20 重建、6 个易记忆任务换新实例 | "Thirteen of the 20 tasks are re-created […] For six of them, the published problem comes with public instances and best answers that a model may have memorised, so we generate new instances instead. […] Every method sees the same instances" | §3.2 |
| 边界 · 计分与最佳程序 | "Each task’s evaluator gives every program one number, its score or fitness, such as a packing value relative to a published reference or a speed-up over NumPy, and a higher score is better."；"The best program is the one with the highest evaluator score, which we also call its fitness." | §3.2；§3.1 |
| 边界 · 2026 年 10 月的模型、少数固定设置 | "All runs use models available in October 2026"；"Because the study measures each input at a few fixed settings" | §8 |
| 边界 · ±0.3 | "the 95% interval of a paired net win reaches about 0.3 on each side of the estimate" | §8 |
| 边界 · 只有 SFPG / BG 在未见任务上确认、多数未见任务测试只用 Claude | "We then design two compute-aware refinements of the greedy searches, Backtracking Greedy Search (BG) and Strong-First Greedy Search (SFG), and apply the strong-first rule to Parallel Greedy as Strong-First Parallel Greedy Search (SFPG). Section 7 describes how they work and tests each one on the unseen tasks, which played no part in their design (Section 3.5)."；"Most unseen-task tests used Claude models only." | §3.1；§8 |
| 边界 · 净 token 与 TRU 的定义、Qwen 无 TRU | "A run’s net tokens remove F from every call but count output tokens in full"；"A token rate unit is the list price of 1,000 Claude Haiku 4.5 input tokens on 11 October 2026. A run’s TRU count weights each token by its model’s list price on that date"；"Qwen is self-hosted and has net tokens only, with no TRU." | §3.4 |
| 边界 · 缓存缺 §2、§3.5、§4–§7 | 本地缓存范围 | 本期核对 |
| 边界 · 第一阶段每任务 28 次运行、后续设计见 §3.5 | "All four Claude models first run every method once on each of the 20 tasks, which gives 28 runs per task. We call these the first-stage runs, and Section 3.5 describes what they show and how they shaped the rest of the study." | §3.3 |
| 边界 · 重启对照 | "Restarts splits the 300-attempt compute budget into 3 runs of 100 or 6 runs of 50, each starting from the seed program, and keeps the best program of all runs. Section 6.2 tests it on three development tasks."；"splitting it into fresh runs did not help" | §3.1；§8 |
| 边界 · 被演化的是任务程序、harness 固定 | "Every proposal in our study is made by a coding agent, and within each model family the harness is held fixed, so that differences in results can be traced to the model rather than to the scaffolding around it." | §1 |
| 对本仓读者 · 与 ready 池的关系 | 2611.23068 分辨率假说、2611.13524 The RSI Tax、2612.02442 Freehand 的 reel/README.md 一句话 | 本期编辑判断 |

## 自绘与示意

- 图 ①（七个方法的分段条）：**示意**。分段的有无按 §3.1 文字，分段宽度不对应任何实测 token 数（标题已注明）。
- 图 ②（名次互换）：只画两种记账单位下各自的第一名（§1）；两个虚线框只表示"不是第一"，不表示具体第几名。
- 发现 ③ 的小图：**示意**，两条按"三倍成本"成比例，质量只写"无明显改进"，不画任何分数曲线。
- 优先序编号、任务筛选三格条：本席按 §8 与摘要排版，不是原文图表。

## 范围与证据等级（本项目判定）

- 收录类别：**B 类**。本篇自身不是 harness 自改闭环（A 类）：被演化的是任务程序，提案由编码 agent 发出、家族内 harness 固定。放进本仓的理由有三：(1) 它审计的三个已发表系统中，ShinkaEvolve 与 CodeEvolve 会在运行中改自己的提示——这是提案 agent 的非权重组件自改，而本文给出的恰是"可比预算的对照实验"（三种成本单位、系统自身调用计入）；(2) 它交付的是可直接搬进 harness 自改闭环的东西——匹配成本的比较协议、四个逐项加料的简单控制作基线、强先接链的分配规则（SFPG）；(3) 本仓主卡 population_search_executable_fitness（H14）的审稿期望正是它测的东西：预算匹配（语料 24 篇中 7 篇全匹配）、简单搜索基线（4/24）、种子方差（5/24）、评估器防记忆（1/24）。与 inc-l2-40 判 OOS 的两篇的区别：2612.05815 RSInfer 改的是推理服务引擎（不涉及提案 agent 的任何组件），2612.04936 Copanion 的方法搜索面向被研究的方法且组件不能不改目标地复用。范围边界待 lead 复核，详见 run/selection-030.md。
- 证据等级：最高 **task**。分数是任务程序的评估器分；本文不主张改动留存在之后的任务上带来提升，也不主张改进机制变强。
- 对卡片的一条反证（L2 已记 challenged_with_evidence）：主卡认知障碍"更好的提案者就是贡献；适应度函数与分配规则通常更重要"——本文在程序搜索里测到的是提案模型 > 搜索方法；证据范围是六个有余量任务、三个开放系统、2026-10 模型、区间约 ±0.3。

## 核对结论

- L2 两条 facts（三成本单位与额外调用计入、Codex 上按尝试 / 按 token 的第一名；六有余量任务、30 任务-种子组、±0.3、多数未见任务只用 Claude、ShinkaEvolve / CodeEvolve 运行中自改 prompt）逐句定位，无实质错误。
- 海报没有使用任何 Table 3–7 的逐格数值（不在缓存）；"half the tasks"按原文写"一半"，不写成具体任务数；Random-Parent 的"另一程序"读法已注明。
- 与 028 / 029 做法一致：缓存为节选、缺 §2 / §3.5 / §4–§7 的限制已在上海报"读法边界"与本文头部如实记录。
