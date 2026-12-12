# 2612.14007 · SOURCE（selection-035）

- 题名：A Deconfounded Memory Mechanism for Machine Learning Engineer Agent Systems（arXiv 2612.14007v1，2026-12-08；Yinhan He 等）
- 最新 L2 记录：`research/scoring/runs/rsi-rolling-20261023-01/batches/inc-l2-47.jsonl`（2026-12-10；P3 / confirmed / to_l3 / high；F1、F2；q3 = capability；主卡 evidence_gated_retention + attribute_and_patch_incumbent；子卡 H11、H29、H30）。
- 核对材料：节选缓存 `research/fulltext/2612.14007.txt`（25,721 字符）——含摘要、§1（末句截断）、§3、§4（§4.1–§4.3，§4.3 末句截断）、§5（§5.1–§5.5）、§7 与各项声明；**缺** §2、§6、附录与各表表体；**缓存内数学符号与绝大多数结果数值被剥离**（如 "increasing FNLR from to"）。本地无 `.full.txt`。因此本张只用正文里仍可见的计数与案例读数；被剥离的数值一律不补写，结果只写方向。
- 事实核对程序：`assets/quote_check.py` 把下表依赖的 66 句英文原文逐条在缓存里定位（空白、标点旁空格、弯直撇号不敏感；被剥离的数学处照缓存字面写，不补词）。`assets/qa_numbers.py` 双向核对海报数字与下表。
- 收录依据（`docs/EVIDENCE.md`）：B 类组件——MLE agent 的记忆机制（写入 + 检索两个算子）。可搬的是**写入前先对负结果做归因、按原因决定写法、检索留预算给未查清的假设**。
- 证据等级：任务层 `task`——评测在受控假设集与 MLE-Bench Lite 任务上；本席在缓存范围内未见跨任务保留或改进器被改写的证据。本席未运行论文代码、未复现。
- 全部读数都是作者自测；"原文数值 / 表述"一列照原文抄写。

## 数字表（海报写法 → 原文）

| # | 海报位置与写法 | 原文数值 / 表述（节） | quote_check 行 |
|---|---|---|---|
| 1 | ② 公式行：12 个假设（半对半错），每个 ML 任务 | §5.1 "we first curate 12 hypotheses (half valid and half invalid) for each ML task" | 31 |
| 2 | ② 公式行：正确实现 × 4 档算力预算 × 2 个性能指标 → 已知结果表 | §5.1 "we implement it correctly, evaluate it at four compute budgets using two performance metrics, and record the resulting outcomes in a table" | 32 |
| 3 | ② 要点 1：8 个任务，取自 MLE-bench Lite 的任务族 | §5.1 "eight tasks drawn from the task families of MLE-bench Lite" | 35 |
| 4 | ② 要点 2：基线 = 3 个 MLE agent 的记忆机制 + 6 个通用记忆 + 无记忆 | §5.1（AIDE、AIRA、MLEvolve；Reflexion、ExpeL、A-MEM、Mem0、ReasoningBank、Memp；"no-memory"） | 36、37、38 |
| 5 | ② 要点 3：骨干 3 个——GPT OSS 120B、Qwen 3.5 397B、DeepSeek-v4-pro | §5.1 | 39 |
| 6 | ④ 要点 1：同 episode 数、同算力（限每条流与每轮的时间）两种条件（Tables 1–2） | §5.2 | 41、42、43 |
| 7 | ④ 要点 2：开放环境 AIDE + GPT-OSS-120B，4 个数据集，每任务 5 个种子，同时间预算；Figure 3 四个任务都更好 | §5.2 | 44、45、46 |
| 8 | ④ 表题：消融在 DeepSeek-v4-pro 上（Fig. 4） | §5.3 | 47 |
| 9 | ④ 表：LE、CA → FNLR ↑；CW → FNLR ↑；FR → FNLR ↑、CPG ↓（只写方向） | §5.3（具体数值被剥离） | 48、49、50 |
| 10 | ④ 末条（§5.4）：探查成本系数调大 → 探查更少 → FNLR 升、CPG 降；丢弃阈值调高可提高 CPG | §5.4 | 52、53、54 |
| 11 | ⑤ 副标题：AIDE · DeepSeek-v4-pro · MLE-Bench Lite 在线评论情感分类任务 | §5.5 | 55 |
| 12 | ⑤ 车道图：两条流，首轮 episode 注入同一处 harness 故障（静默 bug） | §5.5 | 56 |
| 13 | ⑤ 车道图读数：原版 AIDE macro-F1 0.8842；带 DEC-MEM 重访后分出的那条分支 0.9192 | §5.5 "(macro-F1 0.9192) compared to that of vanilla AIDE (macro-F1 0.8842)" | 58 |
| 14 | ⑤ 注：单任务、两条流的对照读数，不是均值 | §5.5（由行 55、56 的设定得出） | 55、56 |
| 15 | ① 原因层：HYP / HNS / CPT / MSN 四类 | §3 Remark 1 | 11 |
| 16 | ⑥ 要点 2：探查成本是模拟值，相对一轮 episode 的平均算力 | Reproducibility Statement | 59 |
| 17 | ⑥ 要点 1：4 档预算 × 2 个指标这张真值表 | §5.1 | 32、62 |

## 主张表（不含数字）

| 海报写法 | 原文（节） | 行 |
|---|---|---|
| 标题：失败的那一轮，不等于假设无效 | §7 "distinguishing unsuccessful episodes from invalid hypotheses" | 60 |
| 导语：记忆按这一轮的最终结果升降假设 | 摘要 "promote or demote hypotheses in memory based on the final outcome of the episode in which they are tested" | 1 |
| 导语：负结果可能是实现写错、算力不够、评测指标不合适 | §1 "an invalid hypothesis, but also from a semantically incorrect implementation, an insufficient compute budget, or an unsuitable evaluation protocol" | 4 |
| 导语：有效假设被降级、从此不再重审 = 假阴性 / 假阴性锁定 | 摘要；§1 | 2、5 |
| 导语：写入前做成本受控的反事实探查；假设连同原因与证据一起写进记忆 | 摘要；§4.1 | 3、61、28 |
| 导语：检索时给还没查清的假设重审机会 | §4.1 "underexplored hypotheses whose validity remains uncertain" | 30、10 |
| ① 根：一轮 episode 得到负结果 | §4.1 "When an episode receives a negative outcome" | 28 |
| ① 日志检查：证据检测器按手写规则找固定模式（损失非有限、分类器恒输出同一类），得到原因的初始分布；日志不够再探查 | §4.2 | 16 |
| ① 探查 HNS：换成已验证的正确实现；不再失败 → 是 harness | §4.2 | 17、18 |
| ① 探查 CPT：先把预算调低（更便宜），必要时再加；加预算后改善 → 算力不足 | §4.2 | 19、20 |
| ① 探查 MSN：换一个对齐任务目标的指标重评已有输出；转正 → 度量出了问题 | §4.2 | 21 |
| ① 选证条：每步选单位算力期望风险下降最大的探查；错把有效假设降级的损失最大 | §4.2 | 23、24、22 |
| ① 写入 · 判为 HYP：反复检验都指向假设本身才移除 | §1；§4.3 | 9、25 |
| ① 写入 · 判为 HNS：记下诊断到的 harness 错误与修正后的实现 | §4.3 | 26 |
| ① 写入 · 判为 CPT 或 MSN：记下探查证据，假设保留待重审 | §4.3 | 27、29 |
| ① 检索（FR）：一部分检索预算留给有效性仍不确定的假设；光留在记忆里不够，必须能重新进入后续 R&D | §1；§4.1；§5.3 | 10、30、51 |
| ② 受控评测：先有真值表；agent 从候选集合提假设，记忆 / 归因 / 检索在线 | §5.1 | 62、33、34 |
| ③ FNLR 管检索（首次混淆负结果后再没被重审即锁定）；FNF1 管写入（按原因的宏平均 F1）；CPG 管表现（正结果之和）；探查成本归一化 | §3；§5.1 | 13、14、63、15、40 |
| ④ 消融表"对应缺口"一列：证据归因 / 写入策略 / 检索策略 | §1 三个缺口；§1 "To address the first challenge …" | 6、7、8、64 |
| ⑥ 四类原因互斥是作者的前提（Remark 1） | §3 | 65 |
| ⑥ 锁定按"任务–假设对"计 | §3 | 66 |

## 自绘示意图说明（均非原文图）

- ① 分叉树：按 §3–§4 的文字自上而下画成"负结果 → 日志检查 → 三种探查 → 选证 → 四类原因 → 三种写入 → 检索"，用来表达"探查、原因、写法三者的对应"；不是原文 Fig. 2 的复刻，方框内文字是本席对原文的概括。"HNS｜harness（实现）"里的"实现"是本席按 §1（semantically incorrect implementation）与 §4.2（替换代码实现）加的注。
- ⑤ 车道图：两条流各画三个框（首轮 → 后续 → 读数），只表达 §5.5 文字给出的先后与两个读数；没有轨迹数据，不表示各轮的具体走势。

## 未上海报的缓存可见读数及原因

- 缓存里没有任何主结果、消融、参数分析的具体数值（均被剥离），只有案例的两个 macro-F1 与实验设定的计数；被剥离的读数一律不补写。
- 引言里 AIDE 的示例（神经网络假设因训练预算不足而欠优化、从此不再被考虑）与海报导语同旨，为节省版面未单列。

## 阅读备注（不改 L2 记录）

- L2 的 H29-5 写"去掉 FR 或 CW 使 FNLR 上升、CPG 下降"：原文 §5.3 只对 FR 写了 CPG 下降（"reducing CPG from to"），对 CW 只写 FNLR 上升。海报按原文分开写。
- L2 的 H11-5"agent 不知道有效性标签"是 L2 的推断：原文只说 FNLR 的精确计算需要知道每个假设是否有效、真值靠"正确 harness × 多档预算 × 多个指标"建立，并说评测中 agent 从预登记的候选集合里提假设；缓存里没有直接写"不告诉 agent 标签"的句子。海报不替 L2 补这一句。
- §5.3 "removing the cause-specific memory writing policy (CW in Fig. 4 ) also increases FNLR to and , respectively"：被剥离处应为两个数值，"respectively" 指哪两种变体在缓存里看不到；海报只写"FNLR ↑"。

## L2 核对结论

逐项核对 L2 记录（inc-l2-47：P3 / confirmed / to_l3 / high；F1、F2；capability；H11、H29、H30 共 18 条子卡判断）所依据的原文表述，均能在缓存中定位；L2 已写明"受控评测 + 逐组件消融 + 多种子""三个缺口对应三个部件"，与原文一致。上面三条阅读备注都不改变档位或 q1 / q3 / q4。Correction：0 条。
