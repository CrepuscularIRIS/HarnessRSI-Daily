# 2612.16674 · SOURCE（selection-035）

- 题名：Better at Tasks, Better at Self-Improvement? Controlling Collateral Regressions in Recursive Self-Improvement via Error Books（arXiv 2612.16674v1，2026-12-10；Yizhuo Li、Hongliang Sun、Bolin Zhang、Yao Zhu、Qingbin Liu、Dianhui Chu、Zhiying Tu、Dianbo Sui）
- 最新 L2 记录：`research/scoring/runs/rsi-rolling-20261023-01/batches/inc-l2-48.jsonl`（P3 / confirmed / to_l3 / high；F1、F2；q3 = judgment；主卡 diagnose_self_improvement + make_the_improver_editable + evidence_gated_retention；子卡 H32、H31、H19）。
- 核对材料：节选缓存 `research/fulltext/2612.16674.txt`（20,130 字符）——含摘要、§1、§3（§3.1–§3.3）、§4（§4.1–§4.3）、§5（§5.1–§5.5）、§6、Limitations；**缺** §2、附录 A–E 与各表表体；**缓存内数学符号与绝大多数正文数值被剥离**（如 "( pp, )"）。本地无 `.full.txt`。因此本张只用摘要里的数值与正文里仍可见的计数；正文被剥离的读数一律不补写。
- 事实核对程序：`assets/quote_check.py` 把下表引用的 89 句英文原文逐条在缓存里定位（空白、标点旁空格、弯直撇号不敏感；被剥离的数学处照缓存字面写，不补词），结果 89 / 89 命中、0 缺失。`assets/qa_numbers.py` 双向核对海报数字与下表。
- 收录依据（`docs/EVIDENCE.md`）：A 类——任务 agent 代码（task_agent.py）与改进器都被改写并留存到下一代。可搬的是**把净变化拆成 Gain / Loss 两本账、以父代自噪声校准、把回退当修复信号**。
- 证据等级：任务层 `retained`（IMO-Reserve 与 PR-Blind 盲评）；元层级对照具备 `improver` 级设计（锁定预算、未见父代），但每臂只有一次三代运行，本席只记为 pilot 证据。本席未运行论文代码、未复现。
- 全部读数都是作者自测；"原文数值 / 表述"一列照原文抄写。

## 数字表（海报写法 → 原文）

| # | 海报位置与写法 | 原文数值 / 表述（节） | quote_check 行 |
|---|---|---|---|
| 1 | ① 审计账：瞄准（targeting）93.3% 对 29.2% | 摘要 "the evolved meta-agent raises targeting (93.3% vs. 29.2%)" | 1 |
| 2 | ① 审计账：新解出（Gain）16.3% 对 10.5%，p < 0.0001 | 摘要 "newly solved items (16.3% vs. 10.5%, p < 0.0001)" | 1 |
| 3 | ① 审计账：附带回退（Loss）17.8% 对 20.1%；父代自噪声 13.0% | 摘要 "yet leaves collateral regressions uncontrolled (17.8% vs. 20.1%, above the 13.0% self-noise)" | 1 |
| 4 | ① 条形图：三对条按 0–100% 成比例、不截断；虚线在 13.0% | 自绘标度；由 #1–#3 计算，非原文图 | — |
| 5 | ① 表头"同起点对照 · IMO-GradingBench" | 摘要 "Auditing HyperAgents (DGM-H) on IMO-GradingBench under same-start controls" | 2 |
| 6 | ① 注：净准确率变化 = Gain − Loss；父代自噪声 = 重复评估之间的成对分歧损失 | §3.1 "measures newly solved items and measures collateral regressions"；"We define parent self-noise as ordered pairwise disagreement loss across repeats of" | 21、23 |
| 7 | ① 注：基准规模——IMO-GradingBench 812 道四类证明评分题；Peer Review 711 篇二分类 ICLR 稿件 | §5.1 | 49、50 |
| 8 | ③ 副标题：40 个 Generation-1 Peer Review 候选（取自 258 个），盲评 PR-HeldOut（0 invalid outputs） | §5.3 | 64、66 |
| 9 | ③ 计账图：准确率，EB-Full 对 Orig——28 胜 1 平 11 负 | §5.3 "pp accuracy (28W/1T/11L, 95% CI" | 67 |
| 10 | ③ 计账图：回退削减，EB-Full 对 Orig——38 胜 1 平 1 负 | §5.3 "pp loss cut (38W/1T/1L" | 68 |
| 11 | ③ 计账图：准确率，EB-Stats 对 Orig——30 胜 4 平 6 负 | §5.3 "30W/4T/6L" | 69 |
| 12 | ④ 要点 1：对贪心选择 8 胜 2 平 0 负（+3.6 pp，p = 0.0039） | 摘要 | 4 |
| 13 | ④ 要点 1：Peer Review 三代回退减少 4.0 pp（p = 0.0039） | 摘要 "cuts regressions by 4.0 pp across three Peer Review generations (p = 0.0039)" | 4、59 |
| 14 | ④ 要点 1：盲评准确率 64.1% 与 77.5% | 摘要 "reaching 64.1% and 77.5% blind accuracy on" | 4 |
| 15 | ④ 要点 2：IMO-Reserve 上 10 条配对的两代轨迹，8 / 10 胜、0 负 | §5.2 | 55、56 |
| 16 | ④ 要点 2：回退与自噪声持平、SD 约为贪心的一半 | §5.2 "matching the self-noise with half the SD of" | 57 |
| 17 | ④ 要点 2：预登记的 EB-Task(init) 5 / 5 胜；5 个修复后的端点都胜过贪心 | §5.2 | 58 |
| 18 | ④ 要点 3：30 步里验证器接纳 17 / 28 次修复（8 次可行性修正、9 次净增益），拦下 11 次过度修复 | §5.2 | 63 |
| 19 | ⑤ 要点 1：每父代 3 次 LLM 调用、2 次评估 | §5.1 "meta-improvers are capped at 3 LLM calls and 2 evaluations per parent" | 53 |
| 20 | ⑤ 要点 2：未见过的 Peer Review 父代上超额损失削减近 90% | 摘要 "it cuts excess loss by nearly 90% vs." | 5 |
| 21 | ⑤ 要点 2：零样本到 IMO-GradingBench 56.7%（超额损失 −1.4 pp） | 摘要 | 6 |
| 22 | ⑤ 要点 3：每臂一次三代运行；3 个训练父代；7 个盲评父代（4 个 Peer Review + 3 个 IMO） | §5.4、§5.5 | 74、75、76、78 |
| 23 | ⑤ 要点 3 与 ⑥ 要点 5：盲评 Peer Review 父代上有一臂只改动了 1 / 4 个父代 | §5.4 "modifies only 1/4 parents" | 77 |
| 24 | ③ 要点 1：三种处理 EB-Full / EB-Stats / EB-Ver | §5.3 | 65 |

## 主张表（不含数字）

| 海报写法 | 原文（节） | 行 |
|---|---|---|
| 标题：任务变强，不等于更会改进自己 | Abstract "Standard evaluations track final task accuracy alone, leaving open whether an improved agent becomes better at improving itself."；§1 "Yet the core premise of RSI remains untested" | 7、8 |
| 标题：两本账分开记——回退当修复信号，不当过滤信号 | 摘要；§6 "Reliable recursive self-improvement treats regression as a structured repair signal rather than a scalar filter" | 3、84 |
| 导语：用单一标量验证分选更新，把新解出与附带回退混在一起；统计接受器只会拒绝或放行 | §1 | 9、10、11 |
| 导语：同起点对照审计；重放编辑后的 task agent 暴露不对称双通道；两个改进者的 Loss 都高于自噪声 | §1；§3.2 | 12、13、14、15、30 |
| ① 注：随机解码让未改动的父代也会翻转答案，原始 Loss 混有评测噪声；不超过自噪声才算"不比原样重跑更差" | §3.1 | 22、24 |
| ① 注：标量验证准确率看不出编辑是干净地新解题，还是等量地弄坏已解题 | §3.1 | 20 |
| ② 流程：算两本账 → 编 Error Book → 一次外科修复 → 门 | §4.1 | 36、37 |
| ② 方框：带超额回退且有正增益的候选才编 Error Book | §4.2 | 85、17 |
| ② 方框：只修回退，不回退到父代 | §4.2 "fixing while keeping without reverting to" | 41 |
| ② 方框：可行性优先的验证器；种子锚与增益下限 | §4.2 | 40、42、43、86 |
| ② 注：纯拒绝会停滞；高增益的编辑常把真见解与局部过度修正混在一起 | §3.3 | 19、34、35、61 |
| ③ 要点 1：EB-Stats 不给样例；EB-Ver 在 PR-Val 上验证 | §5.3 | 65 |
| ③ 要点 2：不给样例的 EB-Stats 在准确率上高出 EB-Full；作者的解释 | §5.3 | 70、71、72 |
| ③ 要点 3：两种修复都相对 Orig 大幅削减 Loss | §5.3 | 73 |
| ④ 要点 3：只做回退门停在 Gen 1；去掉验证器使 SD 近乎三倍 | §3.3；§5.2 | 35、61、62 |
| ⑤ 要点 1：EB-Meta 演化领域无关的 Python 改进器；沙箱锁定预算；静态检查 | §4.3 | 44、45、38、87 |
| ⑤ 要点 3：这只是一个 pilot 探针 | §5.4、§5.5 | 78、47 |
| ⑥ 要点 1：摘要四个百分数的评测集（见阅读备注） | §3.2 "Asymmetric two-channel capability on unseen replay." | 27、28 |
| ⑥ 要点 2：64.1% / 77.5% 记在 M_T 上（见阅读备注） | 摘要 | 4 |
| ⑥ 要点 3：两本账需要可验证的真值标签；重复评估有波动 | Limitations | 81、82 |
| ⑥ 要点 4：两个领域、三代视野、固定骨干配对 | Limitations | 83 |
| ⑥ 要点 5：元层级"低超额损失"部分来自少动手 | §5.4、§5.5 | 77、80 |
| ⑥ 要点 7：验证 Loss 能预测留出 Loss；Loss 主导留出方差 | §3.3 | 32、33 |
| ② 方框：配对研究里 EB-Full = 两本账统计 + 回退与改进的样例 | §5.3 | 65 |
| 页脚：版本、作者、缓存范围（见文首"核对材料"） | — | — |

## 自绘示意图说明（均非原文图）

- ① 条形图：三对条按 93.3 / 29.2、16.3 / 10.5、17.8 / 20.1 的高度成比例（0–100% 不截断）；虚线 = 父代自噪声 13.0%，只在条与条之间的空档和两端画，避免穿过数值标签。
- ② 流程图：按 §4 的文字画的五步示意；方框内文字是本席对原文的概括，不是原文图。
- ③ 计账图：每格一个候选，按胜 / 平 / 负顺序从左到右填色；三行各 40 格。

## 未上海报的缓存可见读数及原因

- §5.4 的 372 行 / 253 行（演化出的改进器与 M0 的代码行数）、Gen 2 的 33 / 50 个漏判 accept、PR-Train / Val / MetaVal / HeldOut 各 100 与 200 篇并集 PR-Blind 的划分细目、IMO 六个划分的题数：超出"一个诊断 + 一个结果 + 一个限制"的版面预算，留给本表备查。
- 8 胜 2 平 0 负与 8 / 10 胜 0 负：前者是摘要对"IMO-GradingBench 上对贪心选择"的总括，后者是 §5.2 对 IMO-Reserve 上 10 条配对两代轨迹的描述；海报分开写，不合并。
- 被剥离的数值（IMO-Reserve 与 PR-Blind 的具体准确率、SD、EB-Stats 高出多少、配对研究的 pp 与 p 值、Gen 1 / Gen 2 的提升）一律不补写。

## 阅读备注（不改 L2 记录）

- 摘要四个百分数的评测集：引言把 "raises targeting … Gain over … while Loss stays above the parent self-noise" 挂在 "Replaying edited task agents on unseen problems" 之下，§3.2 把同一组读数放在 "Asymmetric two-channel capability on unseen replay"（IMO-Confirm）一段；但正文数值被剥离，无法逐格对上 Table 1 Part B。海报只写"IMO-GradingBench，同起点对照"（摘要口径），并在读法边界写明。
- 64.1% / 77.5%：摘要写 "reaching 64.1% and 77.5% blind accuracy on M_T"，M_T 的定义在缓存被剥离；按句序推测分别对应 IMO-GradingBench 与 Peer Review 两句，未能核对，海报不拆开对应。
- L2 的 facts[0] 定位写 "§3.1–§3.2（Eq. 1–3；Table 1 Part A/B）" 并把摘要数值列在一起；与上一条相同，Part A / Part B 的归属无法在缓存内核实，海报不替 L2 补这一归属。
- EB-Full 两行计账（28 / 1 / 11、38 / 1 / 1）的对照对象：缓存 §5.3 该句只写 “pp accuracy (28W/1T/11L, 95% CI” 与 “pp loss cut (38W/1T/1L”，没有显式写出对 Orig；按同一节的配对研究设计（每个 Orig 候选分别接受三种处理）与 EB-Stats 行的显式写法（“pp vs. Orig”）读作对 Orig。

## L2 核对结论

逐项核对 q1（measured_own：DGM-H 审计为本文自测，L1 与 L2 记录均为此值）、q2（challenges_barrier）、q3（judgment）、q4（fits）与 H32 / H31 / H19 共 9 条子卡判断（6 成立、3 部分）所依据的原文表述，均能在缓存中定位；L2 已写明"元层级只是每臂一次三代运行的 pilot""EB-Stats 胜过 EB-Full""Limitations 四条"，与原文一致，未发现改变档位或 q1 / q3 / q4 的实质错误。Correction：0 条。
