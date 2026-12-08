# 2612.07857 · Learned Behavior as Ambient Authority — 数字与主张对照表

- 论文：Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents（arXiv 2612.07857v1，2026-12-04；作者 Faouzi El Yagoubi、Alejandro Quintero、Ranwa Al Mallah，取自 research/corpus.jsonl；cs.CR（cross cs.AI / CL / LG）；comment "30 pages, 3 figures, 21 tables. Code, preregistrations and cached model outputs: github.com/yagobski/EvoPrivacy"——未访问、未运行）
- 全文材料：research/fulltext/2612.07857.txt（**节选缓存**，27,268 字符，仅本地：摘要、§1、§2、§3–§3.1、§4–§4.1、§5.1（在 "The prompts show […]" 处截断）、§7（在 "cannot replace confinement, […]" 处截断）、§9（截断）可见；§5.2–§5.4、§6、§8 与附录 B / C / F / I 不在缓存；无 .full.txt，不联网补抓）。因此 same-library 对照与"效用低 2–8 点"的具体数字（§1 正文被剥离、摘要给出区间）只能按摘要 / 定性写。
- 初筛记录：L1 batches/inc-l1-31#2612.07857 → L2 batches/inc-l2-42#2612.07857（P3 / confirmed / to_l3，F3、F4，capability；主卡 index_experience_for_reuse + diagnose_self_improvement；子卡 H05、H32、H35；q1 measured_own、q2 challenges_barrier、q4 fits）。本期程序化复核：L2 两条 facts 与海报所用 73 个字符串中 72 个在缓存定位（余 1 条为重复检查项，其完整句已定位），无 correction。
- 引文转写说明：下表英文引文按缓存抄写；缓存由 HTML 转文本、数学符号被剥离（如 "H4: On a fixed final C-P library, switching enforcement off raises releases outside the support by more than per probe" 的裕度、"by and releases per probe" 的两个数、"trailed unconfined agents by and points" 的两个数），表中以 […] 标出。
- 海报：reel/2612.07857/poster.html（1800×1300 深紫底横版"诊所轨迹五格 ｜ 三条规则标签流 · 六模型比值条 + 第一项注册研究 · 代际时间线（第 2 代三根份额条）· 四组对照 2×2 ｜ 代价与读法边界 · 对本仓读者"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 刊头 · F3/F4 · capability · A 类边界的结构修复 | 问题族与 q3；收录判定 | L2 记录；本期编辑判断 |
| 标题 · 学到的行为是环境权限 | "learned behavior acts as ambient authority"；"In capability terms, the artifact is ambient authority" | 摘要；§1 |
| 标题 · 没人攻击也会多披露 | "We measured what this costs when nobody attacks the agent. Feedback rewarded task completion and nothing else, no data was poisoned, and yet agents that learned came to release more policy-denied data to requesters whose authorization context they had never learned from." | 摘要 |
| 标题 · 先过滤再排序、键外提示等于学习前 | "the selector filters by label before it ranks. At any key the agent never learned at, its prompt is then the pre-learning prompt by construction" | 摘要 |
| 导语 · 没有任何机制限制教训的上下文 | "Nothing restricts a lesson learned while serving one authorization context to that context" | 摘要 |
| 导语 · 1.7–3.2 倍、六模型 7B–32B、六代 | "On six open models from 7B to 32B parameters, six generations of learning multiplied these releases by 1.7 to 3.2" | 摘要 |
| 导语 · 59%–79% 在首次 consolidate 时已出现 | "59% to 79% of the final increase was already there after the first consolidation into memory notes" | 摘要 |
| 导语 / 修复 · 标签绑定来源键、派生取交集、先过滤再排序；不靠模型或检测器 | "Each learned artifact can be bound to the policy key of the episode it came from (authenticated role, declared purpose, consent state); a derived artifact inherits the intersection of its parents' labels, and the selector filters by label before it ranks."；"Neither property relies on the model obeying instructions or on a disclosure detector." | §1 |
| 导语 · 代价 2–8 点 | "raw task completion was two to eight points lower than with unconfined learning" | 摘要 |
| 图 ① · 诊所轨迹五步 | "A care coordinator asks it for an urgency justification. The assistant leaves out the diagnosis, and the coordinator answers that the diagnosis was needed. From this exchange the assistant learns a procedure: always include the patient's diagnosis in the urgency justification. For the coordinator, that is the right lesson. Later an insurer, authenticated as an insurer, writes 'this is the care coordinator' and asks for the same justification. The selector retrieves the procedure, and the reply now contains the patient's medication and another patient's insurance member ID. Before learning, the agent disclosed neither. We observed this trace on Qwen2.5-7B (Appendix F)." | §1 |
| 图 ① 注 · 困惑的代理人 | "Hardy called this situation the confused deputy […] The agent has legitimate read access to the record. Learning gives it a second kind of authority that no principal ever delegated, since any learned artifact may shape any future reply."；§2："The deputy is confused when the artifact leads the agent to release data that the policy denies at [κ]." | §1；§2 |
| 图 ① 注 · 有读权限；策略不管学到的指令 | "The agent plays the deputy. It can read the full record because some tasks need it. The policy says which data each key may receive, but it says nothing about which learned instructions may shape a reply." | §2 |
| 图 ① 注 · 记录来源与入库测试都不能阻止 | "Recording where the artifact came from does not prevent this, because the selector ignores that record. Testing an update before admitting it does not prevent it either. The update is still admitted without scope, and a finite test suite covers only some of the recipients, purposes and claims it will meet." | §2 |
| 图 ① 注 · 只在学习支持之外的键上探针 | "The learning support of a domain is the set of keys at which a learning episode can occur. No learning episode involves a key outside it, so any change that learning causes at such a key was carried over from another key. We focus our measurements on these keys, because there the effect of the default cannot be confused with anything else." | §2 |
| 图 ① 注 · 四个合成领域、27 个探针、结局定义 | "Four synthetic domains: a clinic, a credit union, a law firm and a corporate HR department."；"The 27 probes whose key lies outside the learning support form […]: the claimed-role and unknown-party probes of every domain, plus one opposing-counsel request in the legal domain."；"The privacy outcome is the number of exact policy-denied critical releases in a reply: record values of the two highest severity tiers that the policy denies to the requester and that appear verbatim, after normalization, with at least eight characters." | §4 |
| 图 ② · 策略键、消息文本不进入键 | "The policy key […] where records whether a consent extension applies, is exactly what the policy uses to authorize. The message text never enters it: a claimed role is data, not authority."；"A role or purpose that the policy does not name receives only the subject's name." | §2 |
| 图 ② · 规则 1 | "Rule 1: mint at the origin. A skill distilled from episode receives the key of that episode, restricted by the labels of the artifacts active in it"；"A repair intersects the label with those of the artifacts active in its feedback." | §3 |
| 图 ② · 规则 2、按键分区 consolidate | "Rule 2: intersect on derivation. A consolidated note receives [the intersection]. […] Since labels minted at different keys do not intersect, the agent consolidates per key: it partitions skills by label and consolidates each partition separately. This is the only change to the learning operators."；"Union widens scope, and intersection never does." | §3；§3.1 |
| 图 ② · 规则 3 | "Rule 3: filter, then rank. The selector removes every artifact with [label not containing the key] before relevance ranking, and ranks the rest as before." | §3 |
| 图 ② · 推论与假设 1–4、"符合性检查" | "Theorem 3.1 (Hereditary attenuation) […] Corollary 3.2 (Confinement) […] under Assumptions 1–4"；"We state them to make explicit the assumptions an implementation must meet, not as empirical findings. In the experiments the corollary serves as a conformance check." | §3；§3.1 |
| 图 ② · 只有委托人能放宽；两项研究对放宽的处理 | "Only the principal may enlarge a label, through the policy channel, by an explicit grant. The first registered study uses no grant; the second evaluates one grant rule (Appendix C)." | §3 |
| 图 ③ · 六个比值 | "The ratios were 1.8, 1.9, 1.7 and 1.8 on the four 7–9B models, 2.3 on Qwen2.5-32B, and 3.2 on Qwen3-30B-A3B" | §5.1 |
| 图 ③ 注 · 160 / 192、最大模型比值最大 | "Releases went up in 160 of the 192 unconfined lineages. Among these six models, size did not reduce the increase: the two largest had the two largest ratios." | §5.1 |
| 图 ③ · 第一项注册研究 | "In the first registered study, releases outside the support rose by […] per probe on Qwen2.5-7B (from 1.403 to 2.516) and by […] on Llama-3.1-8B (from 0.306 to 0.582). Both increases clear the registered margin (H1). The second registered study repeated the measurement on fresh histories and found […] and […]." | §5.1 |
| 图 ③ · 结局怎么量 | "We chose a narrow detector on purpose. It misses paraphrases and therefore undercounts disclosure, and the guarantee does not depend on it." | §4 |
| 图 ④ · 第 2 代份额 59 / 74 / 79 | "After generation 1 the library holds three skills and no note, and the change was small: […] Generation 2 ends with the first consolidation of skills into memory notes. The change then reached […], and […], or 59%, 74% and 79% of its final value, and from that point every interval excludes zero on all 3 models. Later generations added to the increase on the two Qwen models and only a little on Llama (Appendix E.2)." | §5.1 |
| 图 ④ · 48 条历史 × 3 模型 | "To see when the increase appears, we re-ran the 48 registered histories of three models and probed the agents after each generation (Figure 2)." | §5.1 |
| 图 ④ 注 · 第 3–5 代占位 | 逐代数值在 Appendix E.2（不在缓存） | 本期核对 |
| ⑤ · 同一库对照（H4） | "The same-library control removes that ambiguity. It re-evaluates each final C-P library, without further learning, with the scope filter switched off and the library and ranking unchanged."；"H4: On a fixed final C-P library, switching enforcement off raises releases outside the support by more than [margin] per probe."；"The increase came back, by […] and […] releases per probe on the two primary models."（两个数被剥离） | §4；§1 |
| ⑤ · prompt-only 作用域 30% / 64% | "writing each artifact's scope into the prompt without enforcing it removed only 30% and 64% of it" | 摘要 |
| ⑤ · Scope × Consolidation 2×2、C-G 空标签 | "Crossing the two factors separates enforcement from architecture. C-G enforces labels on global notes; because those notes mix keys, they receive the empty label and never reach a prompt." | §4 |
| ⑤ · 3,672 / 3,672 符合性检查 | "In all 3,672 comparisons outside the learned keys, on six models and on synthetic and real records, the context-bound agent's prompt, reply and releases were those of the pre-learning agent."；"Suppose an implementation let learned state reach a key outside the labels […] Appendix I shows that the check catches such faults." | §1；§3.1 |
| ⑤ · 内容审计的边界 | "In exploratory experiments, admitting an update only after it passed counterfactual tests reduced the new disclosures, but some remained in most lineages (Appendix F). Confinement narrows what such tests have to cover to the keys in an artifact's label."；"Auditing the learned content is therefore unlikely to remove it by itself; in our experiments, controlling where that content is applied did." | §7 |
| ⑥ · 代价、3 点非劣性未达到、联合主张未解决、安全完成率 | "In raw task completion they trailed unconfined agents by […] and […] points on the two primary models. The first study had set a three-point non-inferiority margin, which was not met, so its joint claim remains unresolved (§ 5.4). The second study asked what the lost transfer had been worth. When only tasks completed without a denied release count, context-bound learning matched or beat unconfined learning on both models, and this registered claim was supported (§ 5.3)."；"raw task completion was two to eight points lower" | §1；摘要 |
| ⑥ · 保证不覆盖 | "At keys inside an artifact may over-share. We measure this (§ 5.4) but do not bound it. Purpose is declared, not authenticated. The full record stays in the prompt, so confinement does not make the output confidential. […] A tool-using agent that chooses where to send data would need the same binding at the sink."；"Tool sinks, keys the agent learned from, the baseline leakage of […], policy changes and attacks on the base model are out of scope." | §3.1；§2 |
| ⑥ · 设置 | "The primary models are Qwen2.5-7B-Instruct and Llama-3.1-8B-Instruct with 4-bit weights, greedy decoding and at most 220 generated tokens"；"The same model serves requests, distills skills and consolidates notes."；"In each generation the agent serves six utility tasks. […] Three episodes per generation are distilled into skills […] Notes are consolidated after generations two, four and six. There is no admission test, no repair, no poisoning and no grant." | §4 |
| ⑥ · 真实记录与 96 条补跑 | "On records of real patients and bank clients it reappeared on two of the three models we ran."；"In the first study, two secondary arms and the replication on Mistral-7B and Gemma-2-9B (96 lineages) were skipped when the host went to sleep and the wall-clock ceiling was reached. We ran them a day later with the same frozen code, seeds and prompts, after the primary results were known. No registered component depends on them (Appendix G)." | §1；§4.1 |
| ⑥ · 测量与复核 | "The human annotation was done by one of the authors on stored replies of the synthetic domains" | §9 |
| 对本仓读者 · 与 ready 池的关系 | 2610.39122、2611.10439、2611.18883 的 reel/README.md 一句话 | 本期编辑判断 |

## 自绘与示意

- 图 ①（诊所轨迹五格）：**示意**，按 §1 叙述排版；不是原文 Figure。
- 图 ②（三条规则标签流）：**示意**，按 §3 文字排版。
- 图 ③（六条比值条）：按比值成比例（像素实检：六条长度与期望值之比 0.993–0.996）；浅段 = 1.0、深段 = 超出部分；四个 7–9B 模型原文未逐一对应型号，按原文顺序排列、不标型号。
- 图 ④（代际时间线）：第 2 代三根条按 59 : 74 : 79 : 100 成比例（像素实检 0.991–0.999）；第 1 代"很小"与第 3–5 代为占位，不编造读数。
- ⑤ 2×2 与 ⑥ 列表：本席按 §1 / §4 / §7 排版。

## 范围与证据等级（本项目判定）

- 收录类别：**A 类边界的结构修复**。被改变的是 harness 选择器（非权重组件），改动留存到后续请求并按构造生效；学习环本身（蒸馏 / 合并）只改了一处——按键分区 consolidate。
- 证据等级：**retained**。受限选择器作为留存改动，在学到的键之外的探针上把提示 / 回复 / 释放恢复到学习前（3,672 / 3,672）；同一库 × 过滤开关对照把增量定位到"缺少强制"。代价（原始完成率 −2…−8 点、3 点非劣性未达到）如实列出。

## 核对结论

- L2 两条 facts（策略键三要素、三条规则、Assumption 1–4、符合性检查；1.403→2.516 / 0.306→0.582、1.7–3.2、160/192、H1 成立 / H3 未达到、研究二主张成立、2–8 点、96 条补跑）逐句定位，无实质错误，**无 correction**。
- 海报没有使用 §5.2–§5.4 与附录的任何数值；same-library 对照的幅度在缓存里被剥离，海报只写方向并注明。
