# 2612.04773 · Self-Modification Without Self-Improvement? Self-Applying Improvers under Matched Budgets in LLM-Driven Algorithm Design — 数字与主张对照表

- 论文：Self-Modification Without Self-Improvement? Self-Applying Improvers under Matched Budgets in LLM-Driven Algorithm Design（arXiv 2612.04773v1，2026-12-03）
- 全文材料：research/fulltext/2612.04773.txt（**节选缓存**，仅本地：摘要、§1、§3（方法全文）、§8 Discussion 可见；§2、§4–§7（Study 1–4 结果正文、§4.3 过程证据、Table 2 资源向量、逐问题分解）不在缓存；无 .full.txt，不联网补抓）。正文中多处数值在 HTML→文本时被剥离为 "U"，本张数值全部来自摘要与 §3 / §8；Study 2 的具体区间未写。
- 初筛记录：batches/inc-l2-39#2612.04773（L2：P3 / confirmed / to_l3，F1，judgment；make_the_improver_editable + diagnose_self_improvement 锚点；q1 measured_own、q2 open_failure、q4 fits；子卡适用 12 项——11 成立 / 1 部分）。本期逐数核对与 L2 一致，无 correction。
- 海报：reel/2612.04773/poster.html（1500×1764 暖米纸竖版，"双谱系 block + 嵌套包络 · 区间图 + 四研究表 · 过程证据 · 边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 改进器可重写自己 | "In LLM algorithm design, the 'improver' can rewrite itself." | 摘要 |
| 导语 · 四个 IOHprofiler 实验、六个伪布尔问题 | "Four IOHprofiler experiments on six pseudo-Boolean problems compared self-application (R) with the 'stateful fixed driver' (F) based on the frozen seed improver." | 摘要 |
| 导语 · 共享种子 / 资源向量 / 代数 / 元效用 / 历史接口，唯一外生开关 | "Both arms share the seed, the per-generation resource vector, the generation count, the meta-utility and the state interface … The only exogenous switch is which program executes the step" | §3.1 |
| 导语 · 每次嵌套调用记入全部祖先 | "Every nested call, at any depth, is charged to all its ancestors, preventing descendants from bypassing caps." | §3.4 |
| 导语 · 端点只在封存实例上测 | "D_sealed (sealed; endpoints only)" | §3.2 |
| 导语 · δ=0.05 在任何 F/R 数据之前固定 | "the prespecified equivalence margin was δ=0.05"；"The margin … was fixed before any F/R data as a coarse design scale." | 摘要、§3.5 |
| 导语 · Study 1 数值与判读 | "Across 30 blocks at generation 5, Δ=+0.003 (90% CI [−0.027, +0.032]), meeting equivalence." | 摘要 |
| 导语 · 宽包络 Δ=−0.019 在 ±δ 内 | "Under a higher resource cap, Δ=−0.019 (90% CI [−0.036, −0.002]), within equivalence bounds ±δ." | 摘要 |
| 导语 · 弱种子 R 劣于 F | "With a different, weaker seed, R underperformed F (Δ=−0.055; 95% CI [−0.107, −0.003]), but both outperformed that seed." | 摘要 |
| 导语 · 五倍长、提议减半、评估未增 | "median improver size grew from 24 to 127 lines"（摘要）；"its code grew fivefold, it proposed half as often … None of this increased the number of evaluations it completed" | 摘要、§8 |
| 示意图 ① · 种子改进器 24 行、8 个元层提议 | "The seed improver (24 lines; Appendix I) scores the incumbent, then issues 8 proposals at the meta level (4 at the object level)." | §3.3 |
| 示意图 ① · R：当前改进器改写自己；候选选择规则可演化 | "R (self-applying) … Candidate selection belongs to the improver, so F's rule is fixed and R's may evolve; a returned improver is accepted if valid." | §3.1 |
| 示意图 ① · F：冻结 I0 驱动当前改进器；固定 ≠ 无记忆 | "F is stateful: its frozen driver reads through the same interface as R, so fixed code does not mean memoryless search" | §3.1 |
| 示意图 ① · 每 block 四个新实例；D_adapt / D_sel / D_sealed | "Each block uses four fresh instances: D_adapt (adaptation), D_sel (selection, where U_M is scored) and D_sealed (sealed; endpoints only)." | §3.2 |
| 示意图 ① · 端点预算与发现预算分开；端点分数永不回传 | "Endpoint budgets are separate from discovery budgets and identical across deliverables; endpoint scores never reach a lineage." | §3.5 |
| 示意图 ① · 推断单位 = block | "Blocks, not episodes or API calls, are the independent units." | §3.1 |
| 示意图 ① · 编号 226–345 | "Studies 1 and 2 used identifiers 226–345 (1–225 went to development and the pilot)." | §3.2 |
| 示意图 ① · R 改了自己没改产出（五条） | "R changed almost everything about how it searched: its code grew fivefold, it proposed half as often, and it stopped issuing most of the requests that the envelope refused. None of this increased the number of evaluations it completed … Both policies did improve on the seed, so the meta-level step itself was useful; what self-application added was a different search behaviour, not a detectably better result." | §8 |
| 示意图 ① · 选择噪声解读为探索性 | "The selection results suggest one reason: much of what an improver believes it has gained is selection noise. This reading is exploratory, since Study 1 isolated no mechanism" | §8 |
| 示意图 ① · DGM / HyperAgents 数字与资源核算差别 | "DGM reports 50.0% on SWE-bench versus 39.0% without self-improvement, and HyperAgents reports a median paper-review test score of 0.710 for its full method versus 0.0 for the ablation with a fixed meta-agent … These systems differ from ours in resource accounting (DGM estimates about 2.2 times the cost for its self-improving run), initial meta-agent, archive-based exploration" | §8 |
| 示意图 ① · 筛选提高开发分；自改进系统消耗更多 | "Screening can improve development scores; self-improving systems usually consume more resources than baselines." | §1 |
| 示意图 ② · 两臂各自拥有相同的按谱系上限 | "The arms have separate, identical per-lineage caps; actual use can differ." | §3.4 |
| 示意图 ② · 元效用 = 12 个 episode 平均成一个 panel | "the candidate improver runs twice per problem from six fixed random-search starting heuristics, adapting on D_adapt and scoring on D_sel. The 12 episode scores are averaged into one panel" | §3.3 |
| 示意图 ② · 第 9 次请求被拒 | "the request cap refuses a ninth attempt, if reached" | §3.4 |
| 示意图 ② · 最坏情形准入 | "A new meta-level utility evaluation requires enough remaining allowance for its worst case (48 model calls, 96 test runs, 96,000 oracle evaluations, 720 s CPU). Otherwise, it is refused and the improver keeps its current valid result. This is an admission threshold, not a fixed charge: actual use is charged as incurred, and unused reservations are released." | §3.4 |
| 示意图 ② · 宽包络下 R 未用逾三分之一调用；F 完成 panel 两倍以上 | "R did not spend the larger allowance, leaving over a third of its model calls unused"；"F completed more than twice as many panels under it" | §8 |
| 示意图 ② · 计数 oracle、1,000 次评估、20 个固定种子归一 | "A heuristic solve(oracle, n, budget, seed) sees the problem only through a counting oracle, with at most 1,000 evaluations. Performance is the normalized utility where … reached by 1,000-evaluation random search and by a fixed RLS/(1+1)-EA hybrid, each averaged over 20 fixed seeds per instance and problem." | §3.2 |
| 示意图注 · 方框 / 箭头 / 嵌套层级 | 本席绘制 | **示意** |
| 读法注 ③ · 决策规则 | "we declare advantage if the 95% lower bound is …, disadvantage if the 95% upper bound is …, equivalence if the 90% interval lies within … (two one-sided tests …), and uncertain otherwise; verdicts may hold jointly."；"Analysis is intention-to-treat: a failed episode scores …; runs affected by infrastructure failures are reconstructed from checkpoints rather than imputed."；"analyses outside the plans are exploratory and marked" | §3.5 |
| 区间图 · Study 1 / 3 / 4 点与区间 | 摘要三句（见导语行）；横轴 −0.10…+0.05，等价带 ±0.05 | 摘要 |
| 区间图 · F 相对种子 +0.044 < δ | "F gained +0.044 over the seed, below δ, so equivalence cannot exclude R advantages below δ." | 摘要 |
| 四研究表 · Study 2 相近、探索性重测 | "Continuation of the same blocks to generation 10 yielded similar results with nominal CIs; exploratory retests pointed to possible evaluation noise." | 摘要 |
| 四研究表 · Study 3 两策略均值无变化 | "Relaxing the whole resource vector produced no detected change in the two-policy average, and R did not turn the larger allowance into a better deliverable: … met the equivalence criterion with a 90% interval wholly below zero, but not the disadvantage criterion." | §8 |
| 四研究表 · Study 4 2×2、36 块、集中于三题、原 24 块含零 | "Study 4 crossed seed (… or a weaker seed) × strategy (R or F) on 36 new task blocks."（§1）；"the original 24 blocks alone gave an interval including zero, and the deficit came from three of the six problems"；"R's deficit was smaller in the original batch than in the 'blind completion run'"（摘要） | §1、§8、摘要 |
| 四研究表注 · 不支持"I0 太强掩盖 R 优势"；F 对弱种子改进约两倍 | "The explanation that …'s strength masked an R advantage is not supported, and the data point the other way: F improved the weaker seed about twice as much as R." | §8 |
| 四研究表注 · 不证明自改普遍有害 | "A deficit at one weaker seed, concentrated in part of one problem suite, does not show that self-modification is harmful in general." | §8 |
| 过程证据 · 宽包络 W 为容纳 I0 完整请求结构而设计；不支持纯评估容量解读 | "W was designed to accommodate …'s full request structure, and F completed more than twice as many panels under it, yet neither … changed detectably. More completed evaluations did not yield a detectable improvement, which does not support a pure evaluation-capacity reading, although W isolates no single factor." | §8 |
| 边界 · 单一模型 / 模式 / 指纹 | "All model calls used the DeepSeek API with model identifier deepseek-flash in non-thinking, non-streaming mode, with temperature 0.7, output capped at 8,192 tokens and input at 16,000 bytes … Responses with version information showed one system fingerprint in Studies 1 and 2 … Study 3 used a different single fingerprint"；"Results apply only to one model's 'non-thinking mode' and these problems." | §3.3、摘要 |
| 边界 · 六个问题是同一套件的变换实例、等权均值 | "These are transformed instances of one six-problem suite, and the equal-weight six-problem mean is the target of inference." | §3.2 |
| 边界 · 缓存范围 | 本席记录 | — |
| 边界 · 预注册时间线 | "The Study 1 plan was committed to the project repository on 22 Oct 2026; its two addenda … were committed before the first model call on 23 Oct. Study 2's plan and addendum were frozen before its first model call on 25 Oct. … Both plans and the frozen manifests were deposited in an embargoed external registration on 25 October 2026 … after Study 1 and after Study 2 began, but before Study 2 was unblinded. Study 3's design contract and analysis plan were registered externally before each of its runs began … Study 4's plan was registered before its first formal model call"；"Every confirmatory result was recomputed from the raw exports by a separate agent session that did not import the experiment code." | §3.6、§3.7 |
| 边界 · 与 ready 池的关系 | 2603.19461 Hyperagents、2610.35579 Infinity Machine、2611.39968 Measure Then Revise 在池内 | 本期编辑判断 |
| 边界 · improver 级证据标准 | docs/EVIDENCE.md 证据等级 improver | 仓库规范 |

## 核对结论

- L2 两条 facts（R/F 共享种子、资源向量、代数、meta-utility 与状态接口，block 四实例切分与封存端点；95% / 90% CI 决策规则、δ=0.05 预先固定、Study 1 / Study 4 数值与 OSF 注册）逐句定位，无实质错误。
- 海报上所有数值（24 → 127 行、+0.003 / −0.027…+0.032、+0.044、−0.019 / −0.036…−0.002、−0.055 / −0.107…−0.003、30 / 36 块、48 / 96 / 96,000 / 720 s、8,192 token / 16,000 字节、50.0% / 39.0% / 0.710 / 0.0 / 2.2×）均可在缓存摘要或 §3 / §8 原文定位；Study 2 未写数值。
- 等价性的边界（F 增益 +0.044 < δ，不能排除小于 δ 的 R 优势）与"不证明自改普遍有害"均已上海报，未把等价写成"R 一定不更好"。
