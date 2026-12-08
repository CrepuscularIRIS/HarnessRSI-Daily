# 2612.06756 · CoEvo-RSI — 数字与主张对照表

- 论文：CoEvo-RSI: A Recursive Self-Improvement Framework for Long-Horizon Model–Harness Co-Evolution（arXiv 2612.06756v1，2026-12-04；作者 Junde Wu、Jiayuan Zhu、Minhao Hu、Weixiang Shen、Fenglin Liu、Jiazhen Pan、Qirong Ho、Min Xu，取自 research/corpus.jsonl；cs.AI；无 comment）
- 全文材料：research/fulltext/2612.06756.txt（**节选缓存**，24,549 字符，仅本地：摘要、§1、§2.1–§2.5、§3.1–§3.4（§3.4 在 "alongside the default of at most ite[…]" 处截断）、§4 Conclusion 可见；§3.5 以后、附录与全部表格 / 图读数不在缓存；无 .full.txt，不联网补抓）。HTML 转文本时数学元素被剥离：§2 的公式与符号、§3.1 的全部超参数、§3.3 的 Table 1 读数、§3.4 的 Figure 3 读数都读不出（本期用正则核对 §3.4 内只剩 B0–B6 标签与 "Terminal-Bench 2" 的 "2"）。海报因此只写 §3.2 正文里以文字给出的检查点读数与 §3.3 / §3.4 的定性陈述。
- 初筛记录：L1 batches/inc-l1-31#2612.06756 → L2 batches/inc-l2-41#2612.06756（P3 / confirmed / to_l3，F1、F2，capability；主卡 couple_context_and_weight_updates + diagnose_self_improvement；子卡 H28、H32；q1 measured_own、q2 challenges_barrier、q4 fits）。本期程序化复核：L2 两条 facts 与海报所用 34 个字符串全部在缓存定位（含 23.8→35.4/40.8/44.6、34.6/33.0、39.6、34.2→44.6、5.2→13.6、B0–B6 清单、五个种子、Qwen3.5-35B-A3B 三职、提交门、留出划分），无 correction；一条阅读备注见 selection-032。
- 引文转写说明：下表英文引文按缓存抄写；缓存由 HTML 转文本、引用标记被剥离后留下多余空格（如 "( Merrill et al., 2026 ) "），表中按常规间距抄写，被剥离的数字以 […] 标出。
- 海报：reel/2612.06756/poster.html（1800×1320：左侧 604px 深藏青通栏"两车道循环 + 分配器 + 两个信号"，右侧浅纸面"跨检查点配对矩阵 + 失配缺口条 · 三卡 · 七条分配规则阶梯（折线示意）+ CoEvo 读数卡 · 读法边界 / 对本仓读者"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 刊头 · F1/F2 · capability · 边界型 | 问题族与 q3；范围判定 | L2 记录；本期编辑判断（docs/EVIDENCE.md） |
| 标题 · 一条轨迹该喂给谁 | "At its core is a trajectory-allocation mechanism that determines which experiences should drive each model and harness update as the two components evolve." | §1 |
| 标题 · 全喂给双方会先升后降 | "sending all trajectories to both receivers initially improves performance, but the curve peaks near round […] and falls to […]. FIFO replay also gains quickly before declining." | §3.4 |
| 标题 · 静态路由会失配 | "fixed routing can become misaligned as failure responsibility shifts over time"；"Static failure routing improves initially but declines after approximately round […]" | §1；§3.4 |
| 导语 · 交替 GRPO / 编码 agent 改源码 | "The model update holds […] fixed and trains on […]. The subsequent harness update holds […] fixed while a coding-agent evolver inspects and modifies the current harness source." | §2.1 |
| 导语 · 两种先前做法及其问题 | "Existing systems either reuse trajectory evidence across both updates or rely on fixed attribution rules. Shared updates can induce conflicting adaptation and erode model–harness compatibility as both components change […], while fixed routing can become misaligned as failure responsibility shifts over time" | §1 |
| 导语 / 左栏 · 分配器按两个信号打分 | "scores each task for a receiving component based on the measured effect of the counterpart's latest update and a failure attribution weighted by the outcomes of prior interventions" | 摘要 |
| 左栏图 · 候选面板均匀抽出、面板轮换 | "The candidate panel is sampled uniformly from the evolution pool before either receiver scores it. Panels rotate across rounds" | §2.5 |
| 左栏图 · 模型更新：harness 固定、GRPO、二元 verifier 奖励、按分数归一化采样 mini-batch | "The model update uses binary reward […]"；"Policy optimisation uses GRPO"；"A deterministic verifier assigns a binary outcome"；"normalising defines […], from which training mini-batches are drawn" | §2.1；§3.1；§2.5 |
| 左栏图 · harness 更新：模型固定、编码 agent、改指令 / 工具 / 记忆 / 控制流、同一分数取 Top-K + 完整轨迹 | "a coding-agent evolver inspects and modifies the current harness source"；"The evolver may patch instructions, tools, memory and context management, or control flow."；"The harness uses the same score for Top- […] selection."；"supplies the evolver with […] tasks, their full trajectories, and the current source" | §2.1；§2.5；§2.2 |
| 左栏图 · 同一轮里的顺序 | "In one round, the model consumes the preceding harness-induced change […], trains, and yields a model-induced change for the harness update." | §2.5 |
| 左栏图 · 测量只比较相差一个组件的相邻状态；成功与成功执行成本一起看 | "Measurements compare adjacent states […] that differ in exactly one component."；"Behavioral-Change measures how the counterpart's latest update changes task success and successful execution cost" | §2.3；§1 |
| 左栏图 · 提交门 | "An edit is committed after a path guard, safety linter, compilation, unit tests, and a fixed regression suite pass." | §2.5 |
| 左栏卡 · Behavioral-Change | "We combine them in the receiver-specific score"；"Behavioral-Change can prioritize a task after a counterpart update even when it succeeds"；"Magnitude gives priority to improvements and regressions. A harness edit that changes success identifies tasks for the next model update. A model update that regresses a task can reveal a harness assumption for the evolver to revisit." | §2.2；§2.3 |
| 左栏卡 · Self-Judgment | "For each failed trajectory, a separate post-execution call asks the task model which component is more likely to improve the outcome. […] The call does not alter the execution trajectory or enter policy training. We take a majority vote over failed trajectories for each task, with ties assigned to the model"；"Its weight follows intervention feedback through […] where […] is the fraction of previously routed interventions whose intervention gain […] was positive"；"A weak judge consequently leaves allocation close to change-based routing, while successful interventions allow failed tasks assigned to a receiver to receive more attention."；"As these changes become smaller later in training, Self-Judgment plays a larger role in directing persistent failures" | §2.4；§1 |
| 左栏注 · 精确混合解释 | "Normalizing Eq. 4 for model sampling yields an exact mixture of change-proportional and attribution-based sampling, with attribution share […] when both terms have positive mass." | §2.2 |
| 左栏注 · 校准用独立于路由的失败任务、丢弃分支 | "To measure that accuracy, each round we draw failed tasks independently of routing. From the same starting state, each receives a small model-only update and a harness-only edit on discarded branches. Their gains yield a comparative label […]；"These calibration interventions use […] of the round budget."（比例数字被剥离） | §2.4 |
| 右栏副题 · 交叉配对、对角线上升、后期 harness 并非对早期模型更好、失配有方向 | "Both components evolve here, allowing us to directly test whether improvements remain compatible across training stages. Along the diagonal, where model and harness checkpoints are matched, held-out success increases from 23.8 at round 0 to 35.4, 40.8, and 44.6 at rounds 13, 26, and 40, respectively."；"These regressions show that later harnesses are not uniformly beneficial to earlier models."；"The incompatibility is therefore directional and reflects how each component adapts to the evolving behavior of the other."；"this effect cannot be explained by ordinary training progress alone" | §3.2 |
| 矩阵 · M13 配 H26 / H40 → 34.6 / 33.0 | "For […], replacing its matched harness with later harnesses […] or […] reduces success from 35.4 to 34.6 and 33.0." | §3.2 |
| 矩阵 · M26 配 H40 → 39.6 | "Likewise, […] achieves 40.8 with […] but only 39.6 with […]." | §3.2 |
| 矩阵 · M40 配 H0 34.2 → H40 44.6；+10.4 | "For […], success rises from 34.2 with […] to 44.6 with […]."；+10.4 为本席按 44.6 − 34.2 计算（L2 q3_loss 同记 10.4） | §3.2 |
| 矩阵 · 虚线空格 = 缓存未报告 | 缓存只给出上述格子；M0 配 H13–H40、M13 / M26 配 H0、M26 / M40 配 H13、M40 配 H26 未报告 | 本期核对 |
| 矩阵 · 失配缺口 5.2 → 13.6；条长按比例 | "the deficit increases from 5.2 points for adjacent checkpoints to 13.6 points for the most distant pairing"（定义："relative to the better of the two corresponding matched states"）；条长 40 : 105 = 5.2 : 13.6 | §3.2 |
| 矩阵注 · HASE 同向、差距更小 | "Figure 2(b) shows the same qualitative pattern for HASE, although the gap between matched and mismatched checkpoints is smaller." | §3.2 |
| 三卡 ③ · 推论 | "an experience that becomes informative after a model update need not remain equally informative after a harness update, and vice versa" | §3.2 |
| 阶梯 · 七条规则与归属 | "uniform sampling (B0), all trajectories to both receivers (B1), success filtering (B2, HarnessForge), FIFO replay (B3, HarnessX), a proof-of-concept gate (B4, HASE), static failure-to-harness routing (B5), and entropy sampling (B6)" | §3.4 |
| 阶梯 · 固定什么、只换什么 | "Figure 3 isolates trajectory allocation by keeping the update loop, evolver, optimiser, rollout cap, and split fixed." | §3.4 |
| 阶梯 · B1 先升后降、B3 快升后下降、B5 初期改善后下降、B6 最强替代 | 见标题两条；"Entropy sampling is the strongest plotted alternative" | §3.4 |
| 阶梯 · B2 / B4 "长程进展有限" | "More selective rules reduce some of this degradation but still show limited long-horizon progress. Success filtering and the proof-of-concept gate finish at […] and […] on Terminal-Bench 2." | §3.4 |
| 阶梯 · 折线只表达方向 | 本席按上述定性陈述画的示意，不对应任何读数 | **示意** |
| 读数卡 · 起步更慢、若干轮后反超、持续到 round 40、三个基准收于峰值 | "CoEvo-RSI does not rely on the fastest initial gains. Several alternatives lead during the early rounds on Terminal-Bench 2 and SearchQA, before CoEvo-RSI overtakes them around round […] and continues improving through round […]."；"It finishes at its peak on three benchmarks and only […] points below its peak on SWE-bench Pro." | §3.3 |
| 读数卡 · 主结果五个种子 | "Main results use five seeds, and appendix studies use three unless noted." | §3.1 |
| 读数卡 · Table 1（作者报告）四基准超最强基线、均值高于 HELIX-A 与初始 harness | "Table 1 confirms this long-horizon advantage across all four benchmarks. At round […], CoEvo-RSI reaches […] on Terminal-Bench 2, […] on SWE-bench Pro, […] on GAIA, and […] on SearchQA, exceeding the strongest baseline in each setting by […], […], […], and […] points. Its mean final score reaches […], compared with […] for HELIX-A and […] for the initial human harness." | §3.3 |
| 读数卡 · 其它对照臂 | "We compare standardized adaptations of HarnessX, HarnessForge, HASE, SIA, and HELIX […], the harness-only systems AHE […] and Self-Harness […], three static human harnesses, and budget-matched test-time scaling."；"SIA and Self-Harness gradually lose part of their early gains, while HarnessForge and HASE remain more stable but plateau earlier." | §3.1；§3.3 |
| 边界 · 范围 | L2 biggest_gap（总控指定边界项）：harness 侧自改是承载部分；贡献在分配器（§3.4 固定循环只换分配规则） | L2；§3.4 |
| 边界 · 设置（40 轮、四基准、同模型三职、rollout 上限、留出划分） | "We evaluate […] rounds on Terminal-Bench 2 […], SWE-bench Pro […], GAIA […], and SearchQA"；"Terminal-Bench 2 uses disjoint evolution tasks and the pinned 2.0 release of held-out tasks. SWE-bench Pro evolves on SWE-Gym and holds out the public set. GAIA uses a […] validation split and one submission per system, from its first seed, to the private […] test set. SearchQA uses evolution and held-out tasks."；"Unless noted, Qwen3.5-35B-A3B serves as task model, judge, and evolver."；"Measurements, calibration interventions, edit validation, and model training all draw from the same per-round rollout cap" | §3.1；§2.5 |
| 边界 · 缺的臂 | L2 sub/H28 Step 5：缓存中无同循环的 weights-only 臂；harness-only 对照是别的方法 | L2；本期核对 |
| 边界 · 不在缓存 | §3.5 以后与附录（Appendix F 成本、Appendix N 校准、Appendix L null correction）不在缓存；Table 1 / Figure 3 读数被剥离 | 本期核对 |
| 边界 · 同模型三职 | §3.1 "task model, judge, and evolver" 同为 Qwen3.5-35B-A3B；§2.4 Self-Judgment 由 task model 发出；校准结果在 Appendix N（不在缓存） | §3.1；§2.4 |
| 对本仓读者 · 与 ready 池的关系 | 2611.15268（两层交叉）、2610.31401 HERD（harness 挑要学的再蒸进权重）、2612.06167（分离编辑者 / 目标）、2612.04951（预算先花在模型）的 reel/README.md 一句话 | 本期编辑判断 |

## 自绘与示意

- 左栏"两车道循环 + 分配器"：**示意**。方框、箭头与"同一轮里的顺序"按 §2.1 / §2.5 文字排版，不是原文 Figure。
- 右栏矩阵：格子数值为 §3.2 正文读数；颜色（绿 = 配对、红 = 早期模型配后期 harness、金 = 最终模型配初始 harness、灰 = round 0）为本席分类；虚线空格表示缓存未报告，不是原文为空。
- 失配缺口两条：按 5.2 : 13.6 成比例。
- 七条规则阶梯的折线：**示意**，只表达原文陈述的方向（先升后降 / 平台 / 下降 / 最强替代），不对应任何读数。
- 三卡与"对本仓读者"：本席概括。

## 范围与证据等级（本项目判定）

- 收录类别：**边界型，按 harness 级部分承载收录**（L2 biggest_gap 已记总控指定边界项）：权重侧是标准 GRPO（本文不主张改进器变强）；harness 侧每轮由 evolver 自主改源码并经机械门提交，且"对方最新更新"这一分配信号以 harness 自改为前提——去掉 evolver 信号即不存在。§3.2：最终模型配 H0 34.2、配 H40 44.6。
- 证据等级：**retained**。留出任务上，演化出的 harness（留存改动）使最终模型从 34.2 升到 44.6；分配器的 7 条规则对照在固定循环下比较的是 40 轮后的轨迹，不是改进器本身。
- 与 2612.04951 的口径差别：那边被演化的是任务程序（B 类）；这边被演化的包含 agent 自己的 harness。

## 核对结论

- L2 两条 facts（分配分数的两项构成、提交门、同轮上限；40 轮 / 四基准 / 五种子 / 留出分离、检查点读数 23.8→35.4/40.8/44.6、34.6/33.0、34.2→44.6、5.2→13.6、B1 / B3 先升后降、B5 若干轮后下降）逐句定位，无实质错误，**无 correction**。
- 阅读备注（不改档位）：L2 sub/H32 Tactical 一项写"§3.4 的分配比较数值在 Terminal-Bench 2 与 SearchQA 上给出（熵采样两处数字）"——当前缓存 §3.4 内所有读数（含熵采样两处、CoEvo 两处与后期优势两点）均为被剥离的数学元素，只剩 B0–B6 标签；该括注不能从本缓存核对，但不影响任何字段。
- 海报没有使用任何 Table 1 / Figure 3 读数；"40 轮"取自摘要（§3.1 "We evaluate […] rounds" 的数字被剥离）。
