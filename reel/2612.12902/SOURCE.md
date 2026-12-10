# 2612.12902 · SOURCE（selection-034）

- 题名：When Solver Progress Outruns Selection in Self-Evolving Agents（arXiv 2612.12902v1，2026-12-08；ZhenDong Zhang 等）
- 最新 L2 记录：`research/scoring/runs/rsi-rolling-20261023-01/batches/inc-l2-45.jsonl`（P3 / confirmed / to_l3 / high；F2、F1；q3 = judgment）
- 核对材料：节选缓存 `research/fulltext/2612.12902.txt`（22,295 字符）——含摘要、§1、§2、§3、§4（正文至消融段 "With 25% of the […]" 截断）、结论与 Limitations；**缺** Related Work、Table 1–4 的表体、图注；缓存内数学符号与其所在处的数值被剥离。本地无 `.full.txt`。
- 事实核对程序：`assets/quote_check.py` 把下表引用的 92 句英文原文逐条在缓存里定位（空白、标点旁空格、弯直撇号不敏感），结果 92 / 92 命中、0 缺失（其中 3 句先由人工在缓存定位，随后补入脚本）。
- **收录依据是诊断，不是方法**：Verification Plateau 诊断 + 冻结池重放归因 + 评测器一侧的纪律（证据策略、弃权、一次性门控）。RVD 的验证器本体是冻结 Qwen3-8B 上的 rank-16 LoRA 适配器（38M 可训练参数），属权重训练，**不在收录范围**（`docs/EVIDENCE.md`）。
- 证据等级：task（作者自测，五种子 / 三种子均值；本席未运行论文代码、未复现）。

## 数字表（海报写法 → 原文）

| # | 海报位置与写法 | 原文数值 / 表述（节） | quote_check 行 |
|---|---|---|---|
| 1 | 标题行 2：AppWorld 上缺口十个轮次从 8.7 点宽到 23.8 点 | "On AppWorld, the gap between them widens from 8.7 to 23.8 points over ten rounds."（摘要） | 16 |
| 2 | ② 图：AppWorld coverage 39.0 → 57.6 | §2 "coverage rises from 39.0 to 57.6" | 38 |
| 3 | ② 图：AppWorld realized accuracy 30.3 → 33.8 | §2 | 38 |
| 4 | ② 图：AppWorld 缺口 8.7 → 23.8 | §2 "the gap grows from 8.7 to 23.8 points" | 38 |
| 5 | ② 图：LiveCodeBench coverage 48.9 → 68.9 | §2 | 39 |
| 6 | ② 图：LiveCodeBench realized accuracy 43.8 → 50.9 | §2 | 39 |
| 7 | ② 图：LiveCodeBench 缺口 5.2 → 18.0（按原文写 5.2；两端四舍五入相减为 5.1，原文说明均值与差值用未舍入值） | §2；§4 Statistics "Averages, gains, and ratios use unrounded means." | 39、76 |
| 8 | ② 图纵轴 25–75 点、每点 2 px（自绘标度，截断轴） | 示意标度，非原文图；点位由 #2–#6 计算 | — |
| 9 | ② 副标题：Qwen3-8B solver × GEPA 十轮 · 五个种子 · 固定自验证器 · 开发任务（AppWorld、LiveCodeBench） | §2 首段与第二段 | 33、34、35 |
| 10 | ② 要点 1：轮次 0–10 事先固定；要求缺口变化的配对 95% bootstrap 区间下界大于零；两个基准都成立 | §2 "With rounds 0 to 10 fixed in advance, we require the paired 95% bootstrap interval for […] to lie above zero."；"The criterion holds with […] on AppWorld and […] on LiveCodeBench" | 37、40 |
| 11 | ② 要点 2：固定验证器换成更强的 GPT-5.5 judge，平台期仍在（该条件下的缺口数值在缓存被剥离） | §2 | 40 |
| 12 | ② 要点 3：oracle 选择从每个保存的池中恰好收回——排除检查器与汇总错误，损失落在选择上 | §2 | 41 |
| 13 | ② 注：任务 ID、候选数、验证器提示、环境版本在各轮间固定 | §2 | 35 |
| 14 | ③ 条：V-STaR（学习验证器）43.1 | Table 2 正文 "42.9 and 43.1 for the aggregated and learned verifiers of Weaver and V-STaR" | 78 |
| 15 | ③ 条：Weaver（聚合验证器）42.9 | 同上 | 78 |
| 16 | ③ 条：成对提示选择器（最强基线）44.2 | Table 2 正文 "47.4 against 44.2 for the strongest baseline, the pairwise prompted selector" | 78 |
| 17 | ③ 条：RVD 47.4（开放权重选择器中最高平均准确率；三基准平均） | Table 2 正文 "Among open-weight selectors, RVD reaches the highest average accuracy, 47.4" | 78 |
| 18 | ③ 要点 1：RVD 相对成对提示选择器 AppWorld +4.7、LiveCodeBench +4.1，Holm 校正后仍显著 | 摘要；Table 2 正文 | 19、79 |
| 19 | ③ 要点 1：三基准平均收回成对提示选择器留在 oracle coverage 之下余量的 23.8% | Table 2 正文 | 79 |
| 20 | ③ 图：静态自验证 = 朴素参照（读数不在缓存）；oracle = coverage 上限；GPT-5.5 快照 = 更强的闭源 judge | §4 基线段 | 68、69 |
| 21 | ④ 要点 1：GEPA + RVD 在三个基准上 realized accuracy 最高：47.6 / 61.4 / 35.0（AppWorld / LiveCodeBench / SWE-bench Verified） | Table 3 正文 | 90 |
| 22 | ④ 要点 2：solver 演化在路线池上把缺口拉宽，GEPA 平均 +3.3 点、AgentFlow +4.0 点（相对无适配） | Table 3 正文 | 89 |
| 23 | ④ 要点 3：RVD 相对试点固定自验证器的增益，从初始 solver 到演化后 solver：AppWorld 4.5 → 10.9、LiveCodeBench 2.1 → 10.8、SWE-bench Verified 4.2 → 5.3 点 | Figure 4 正文；"The initial verifier here is the pilot's fixed self-verifier" | 91、92 |
| 24 | ④ 图：AppWorld 测试池分层，池内 1–2 / 3–5 / 6–7 条正确（共 8 条）时 RVD 增益 11.7 / 8.6 / 4.6 点；**该句未重申对照，同段上文为相对成对提示选择器**（图下注已写明） | §4 边界分析 "On AppWorld test pools with 1–2, 3–5, and 6–7 of 8 candidates correct, RVD gains 11.7, 8.6, and 4.6 points." | 81 |
| 25 | ④ 图下注：正确候选越少，增益越大 | §4 "The gain is largest where correct candidates are rarest." | 80 |
| 26 | ④ 要点 4：SWE-bench Verified 增益只有 0.8 点，不显著；余量 11.8 点与 LiveCodeBench 的 11.2 接近；可标注候选 18%（AppWorld 46%） | §4；Limitations "The SWE-bench Verified gain is not statistically significant" | 82、83、108 |
| 27 | ④ 要点 4：作者据此判断，限制增益的是稀疏监督，不是标签噪声或模型容量 | §4 "sparse supervision limits the gain to 0.8 points"；"Label noise and model capacity are not the bottleneck"（同句的 "a 32B base reaches 34.9" 量纲原文未写明，未上海报） | 82、84 |
| 28 | ④ 要点 5：前瞻测试 9 个设置里 8 个选对 | 摘要 "picked the better route in 8 of 9 prospective settings" | 20、102 |
| 29 | ④ 要点 5：路由测试覆盖三个基准 × 三档预算，不支持一般性的资源分配或成本结论 | Limitations | 108 |
| 30 | ⑤：两名评审审计精度 95.5 / 96.8 / 91.4%（AppWorld / LiveCodeBench / SWE-bench Verified） | §3 | 52、53 |
| 31 | ⑤：去掉弃权，产率 46.0% → 91.0%，精度 95.5% → 84.2% | §4 消融（该句未点名基准；其前一句为 AppWorld，95.5 与 AppWorld 审计精度一致） | 94、95 |
| 32 | ⑤：每轮在全新的一片 40 题已标注开发任务上只评一次；配对 95% bootstrap 改进区间下界为正才替换 | §3 | 56、57 |
| 33 | ⑤ 图：干净标签下去门只差 0.3–0.5 点 | §4 消融 | 96 |
| 34 | ⑤ 图：打乱证据、强制更新：无门 36.2，有门停在 40.5 基线 | §4 消融 | 97 |
| 35 | ⑤ 边界栏：rank-16 LoRA 适配器，38M 可训练参数，冻结 Qwen3-8B | §4 | 66、67 |
| 36 | ① 图：coverage 与 realized accuracy 的定义；头条只数 realized accuracy | §1；§2 "on untouched test pools […] remains the headline metric" | 22、44 |
| 37 | ① 要点 1：coverage 取决于 solver、解码、候选数、任务集与检查器；realized accuracy 还取决于验证器；两者并列报告 | §2 | 43 |
| 38 | ① 图：池示意 8 条候选 | §4 "of 8 candidates"（AppWorld 测试池）；对错与选中为虚构示例 | 81 |

## 主张表（不含数字）

| 海报写法 | 原文（节） | 行 |
|---|---|---|
| 导语：自演化系统改的是生成候选的 solver（技能、prompt、记忆、工作流），这些修改主要增强生成 | 摘要 "rewriting the skills, prompts, memories, and workflows of the solver that generates candidate trajectories"；§1 "these revisions mainly strengthen generation" | 110、111 |
| 导语：成功要走两步——生成一条对的轨迹，并在结果可见前认出它；逐 checkpoint 只报一个端到端成功率，把两步混成一个量 | §1 | 21、28、29 |
| ① 要点 2：对的轨迹可能已在池里却被选择器丢掉，solver 的进步不必变成任务成功 | §1；摘要 "traces this loss to correct trajectories that a fixed verifier passes over" | 28、17 |
| ③ 图：冻结池重放固定有序候选、标签、候选数，只换验证器 → coverage 不可能变 | §1；§2；Table 2 正文 | 25、45、77 |
| ③ 要点 3：损失是漏掉的，不是缺失的；选择器是要改的部件——本报按诊断收录 | §1 | 26、27 |
| ④ 要点 1：solver 路线抬 coverage（AgentFlow 在三个基准上 coverage 最高）；RVD 在 base-solver coverage 上抬实际准确率 | Table 3 正文 | 87 |
| ⑤：证据策略评判候选承诺的 claim（如播放器状态），不评判任务成败；检查全过给 1，失败未恢复给 0，其余弃权 | §3 | 49、50 |
| ⑤：证据缺失或含糊时不产生配对，沿用上一个被接受的验证器 | §3 | 58 |
| ⑤ 图：候选检查点由 evidence buffer 训练 | §3 "adds the new pairs to an evidence buffer, trains a candidate checkpoint on […]" | 112 |
| ⑥ 要点 1：RVD 只收回漏掉的候选，造不出缺失的；需要有余量，且已完成任务的证据能迁移到后续选择 | Limitations | 104 |
| ⑥ 要点 2：没有可审计信号的反馈不在范围内；此时仍用 prompted 或闭源 judge；冻结池诊断仍可在小的已标注重放子集上做 | Limitations | 105、106 |
| ⑥ 要点 3：每个基准要自己的证据策略，在开发数据上验证、测试前冻结 | Limitations | 107 |
| ⑥ 要点 4：SWE-bench Verified 增益不显著；静态池上一次性训练已拿到大部分增益 | Limitations | 108、98 |
| ⑥ 要点 5：试点只有一个 solver 骨架与 GEPA；路线池上以 AgentFlow 复核缺口扩大；coverage 是相对官方检查器的 | §2；§4 "Official execution outcomes define checker-relative coverage." | 33、64、89 |
| ⑥ 要点 6：据本文转述，Weaver 已量过生成–验证缺口 | §1 | 23 |
| ⑥ 要点 7：缓存限制（见文首"核对材料"） | — | — |

补入 quote_check 的三句（文件第 110–112 行）最初由人工在缓存定位：导语前半对应摘要首句 "Self-evolving agents improve by rewriting the skills, prompts, memories, and workflows of the solver that generates candidate trajectories." 与 §1 "these revisions mainly strengthen generation"；"候选检查点由证据缓冲训练" 对应 §3 "Each round collects evidence on the current development slice, adds the new pairs to an evidence buffer, trains a candidate checkpoint on […], and evaluates once on a fresh gate slice of 40 labeled development tasks."

## 自绘示意图说明（均非原文图）

- ① 候选池图：8 条候选、对错与"验证器选中"均为虚构示例；只有"每池 8 条"取自原文（AppWorld 测试池）。
- ② 斜线图：只连轮 0 与轮 10 两个缓存可见读数，中间轮次读数不在缓存；纵轴自 25 点起截断；两线之间为示意性斜线带，无数据含义。
- ③ 锁图：画的是重放协议（固定项 / 可换项），不是实验结果；选择器条的横轴 40–48 截断，长度按数值成比例（`assets/qa_fig.py` 在 PNG 上核对像素左右沿）。
- ④ 分层条：长度按 11.7 / 8.6 / 4.6 成比例；该句对照未重申，见图下注。
- ⑤ 门控流程图：按 §3 文字画的流程示意。

## 未上海报的缓存可见读数及原因

- 路线段 "gains 9.8 points over no adaptation against 6.9 for GEPA … 7.8 and 4.8 points against 6.4 and 3.4"（Table 3 正文）：该句未写明所抬的是哪个量，只写"哪边更高因基准而异"的定性结论。
- "a 32B base reaches 34.9"：量纲未写明。
- RVD 距闭源 GPT-5.5 judge 0.6–1.2 点（不显著）、AppWorld 多花 6.2 GPU 小时、证据来源占比与精度、SWE-Gym 式逐点验证器 41.2 / 59.7、打乱证据的逐轮读数：超出"一个诊断 + 一个结果 + 一个限制"的版面预算，留给 SOURCE 备查。
- 缓存中被剥离的数值（试点每任务候选数、GPT-5.5 judge 下的缺口、跨模型结果、若干消融读数）一律不补写。

## 阅读备注（不改 L2 记录）

- LiveCodeBench 轮 0 缺口：原文写 5.2，按四舍五入的两端相减为 5.1；海报照原文写 5.2 并在此说明。
- 分层增益句未重申对照；海报图注写明"同段上文为相对成对提示选择器"，不把对照写成原文的直接陈述。
- L2 记录写"检查器自身的假阳性 / 假阴性未被审计"，属本席之外的推断；海报只写原文口径 "checker-relative"。
- 消融的弃权句未点名基准，海报标题改写为"§4 消融"，不标 AppWorld。

## L2 核对结论

逐项核对 q1（measured_own）、q2（open_failure）、q3（judgment）、q4（fits）与 H32 / H25 子卡判断所依据的原文表述，均能在缓存中定位，未发现改变档位或 q1 / q3 / q4 的实质错误；L2 已写明"验证器属权重训练、提请 L3 按诊断而非方法取舍"，与本报的收录边界一致。Correction：0 条。
