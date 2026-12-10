# 2612.11786 · SOURCE（selection-034）

- 题名：Breadth or Depth? Toward Adaptive Search in Reflective Prompt Optimization（arXiv 2612.11786v1，2026-11-21；Thinh Hung Truong, Yulia Otmakhova）
- 最新 L2 记录：`research/scoring/runs/rsi-rolling-20261023-01/batches/inc-l2-46.jsonl`（P3 / confirmed / to_l3 / high；F1、F5；q3 = judgment）
- 核对材料：节选缓存 `research/fulltext/2612.11786.txt`（21,359 字符）——含摘要、§1、§3.1–§3.3、§4.1–§4.2、§5.1–§5.3（§5.3 在 "receives feedback on th […]" 处截断）、§6、Responsible-use statement；**缺** §2、§5.3 后半、附录 A–C；缓存内**全部数学被剥离**（符号、公式与紧随其后的数值）。本地无 `.full.txt`。
- 事实核对程序：`assets/quote_check.py` 把下表引用的 99 句英文原文逐条在缓存里定位（空白、标点旁空格、弯直撇号不敏感），结果 99 / 99 命中、0 缺失（其中 3 句先由人工定位、后补入脚本）。命中只证明"这句话这样写"，不证明被剥离的数值。
- 缓存内可见的阿拉伯数字只有：1、2、3、4、5、6、12、15%、20、95%、100（其余为年号、节号、arXiv 号）；six / eight / three / ten / nine / four 以英文单词出现。海报只在缓存可见处使用数字，被剥离的数值一律不补写。
- **收录依据**：问题（谱系 / 深度的收益归因）+ 预算匹配的根重置基线 + 三臂受控分解，属可放进反思式 prompt 优化闭环的搜索策略诊断（`docs/EVIDENCE.md` 的 B 类组件），不涉及权重。
- 证据等级：task（作者自测；作者自述为 preliminary empirical step；本席未运行论文代码、未复现）。**confirmed 只指问题档位判断成立，不是数值复核。**

## 数字与计数表（海报写法 → 原文）

| # | 海报位置与写法 | 原文数值 / 表述（节） | quote_check 行 |
|---|---|---|---|
| 1 | 刊头、④ 标题：两轮探针 | "a lightweight two-round probe"（摘要）；§3.3 标题 "An exploratory two-round signal" | 23 |
| 2 | 刊头、②、⑤：GEPA **四**个任务上没有 depth-positive | "Across the four tasks that motivate our comparison … No task is depth-positive for either model pair"（§5.1，Table 2） | 82、83 |
| 3 | ① 谱系卡：Pareto 父代选择三步 | §3.1 "for each example, the highest-scoring candidates are marked as winners; dominated candidates are removed from the union of winners; and a parent is sampled … with probability proportional to its win count" | 42 |
| 4 | 匹配条：两臂提案总数相同 | "Each arm gets the same total number of proposals."（§3.1） | 37 |
| 5 | 匹配条：评估时间表固定 | §1 "holding the initial prompt, models, feedback, proposal budget, and evaluation schedule fixed" | 29 |
| 6 | 匹配条：判读三分（depth-positive / breadth-sufficient / inconclusive），δ 为实用下限（数值被剥离） | §3.1 "We use [..] as a practical floor for the lineage advantage."；"We label a configuration depth-positive if [..] …" | 46、47 |
| 7 | ② 副标题：四条规则（全大写 → 反转词序 → 末尾加 END → 开头加 BEGIN），反馈逐条揭示 | §5.2 "convert all words to uppercase, reverse the word order, append END, and prepend BEGIN"；§4.1 "Feedback reveals the rules one at a time" | 125、72 |
| 8 | ②：两个对比的定义 | §3.2 "The first contrast measures the benefit of giving a fresh root revision all feedback revealed in previous rounds. The second measures the additional benefit of starting from the edited parent …" | 59、60 |
| 9 | ② 结果左：各臂在起始条件下都能解（该处的要求数被剥离） | §5.2 "All arms solve the task when [..]." | 124 |
| 10 | ② 结果左：Root-local 停在第一条要求，两个历史臂接近最高分 | §5.2 "root-local remains limited by the first requirement, whereas both history arms approach the maximum score" | 89 |
| 11 | ② 结果右：DeepSeek-V4 的宽区间仍跨过正值的 δ | §5.2 "DeepSeek-V4's wide intervals at [..] and [..] still span positive values above [δ]" | 94 |
| 12 | ② 结果右：全规格对照下两历史臂同样接近天花板 | §5.2（Appendix B） | 95 |
| 13 | ③ 右副标题：10 个新的配对中档种子 · 每臂 9 个可用提案 · 计分不变 · 三种反馈条件 | §5.3 "we run ten fresh paired mid-tier seeds with nine usable proposals per arm and unchanged scoring under three feedback conditions" | 109 |
| 14 | ③ 条件一 First-failure feedback（细节在缓存处截断） | §5.3 "• First-failure feedback: This is the feedback rule used by our original staged evaluator where each policy receives feedback on th […]" | 126 |
| 15 | ④：门槛——原始差不低于实用下限 δ，且收回 ≥ 15% | §3.3 "We set [..] (matching our practical-effect floor) and [..] (requiring lineage to recover at least 15% …)" | 67 |
| 16 | ④：15% 是未经校准的经验阈值 | §3.3 "The second cutoff is an uncalibrated heuristic used only to filter out weak relative gains in this proof of concept." | 68 |
| 17 | ⑤：GEPA 四任务每臂 6 个提案迭代、其余两臂比较 8 个 | §4.2 "The GEPA reference-suite comparisons use six proposal iterations per arm; the remaining two-arm comparisons use eight." | 75 |
| 18 | ⑤：反馈 minibatch 3 个样本 | §4.2 "All use feedback minibatches of three examples" | 75 |
| 19 | ⑤：100 个留出测试样本只评一次 | §4.2 "evaluated once on 100 held-out test examples" | 76 |
| 20 | （未上海报）双侧 95% 配对区间；每 run 12 训练 / 12 选父代 / 12 验证 / 20 测试；各档配对运行次数被剥离 | §4.2 | 77、79、75 |

## 主张表（不含数字）

| 海报写法 | 原文（节） | 行 |
|---|---|---|
| 导语：三种收益来源（多份反馈引导的候选、跨轮携带的反馈、后序候选继承先前编辑） | 摘要 | 17 |
| 导语：谱系让搜索串行——父代生成并评估之前提不出子代 | §1 | 27 |
| 导语、匹配条：两臂共享初始 prompt、模型、解码、反馈批、评测器、划分、接受规则、提案数，只差父代 | §3.1 | 40 |
| ① 根重置卡：每次修订重写初始 prompt，得到可并行评估的独立一步替代 | §1；§3.1 | 18、41 |
| ① 谱系卡：后代可再作父代；不沿单支，留候选池、每轮从池里选 | §3.1 | 43、44 |
| ② 注：两个历史臂每轮记录完全相同；其余评测反馈移出反思上下文 | §3.2 | 57、58 |
| ② 结果右：信息相同后，保留被编辑的父代没有一致额外收益；两历史臂贴天花板，小增益难检出 | §5.2 | 92、93 |
| ③ 左上：MBPP 失败属于单个程序；函数调用的格式通常一次修订可学会 | §5.3 | 99 |
| ③ 左下：过了前一关才揭示的规则跨样本适用；子代能吸收并保留格式所学；根修订只拿当前轮反馈 | §5.3 | 103、104 |
| ③ 阶梯图：结构化抽取（合法 JSON 与正确键 → 字段级修正，如输出此人明年的年龄）；TOP-v2（树格式 → 顶层意图 → 槽位标签 → 精确结构）；MASSIVE（输出格式 → 粗场景 → 细意图） | §5.3 | 103、105 |
| ③ 注：三类共享结构任务上谱系优势"跳升"（幅度被剥离）；这是经验模式，不是一般决策规则 | §5.3 | 101、102、107 |
| ③ 右"为何做"：两个评测器过了前一关才揭示后续修正，谱系可能靠保留编辑、靠拿到后续修正，或两者 | §5.3 | 108 |
| ③ 右：双方都拿到本批次全部目标信息——差距缩小但只覆盖当前批次；双方拿同一份谱系收集的历史——root reset 两任务均值更高（MASSIVE 区间含零） | §6 | 116 |
| ③ 右结论：新的根修订能用上累计反馈，不必继承此前的 prompt 编辑 | §6；§5.2 | 117、113 |
| ③ 右、刊头：谱系最有用于"满足早期要求才解锁关于后续要求的反馈"（作者预期） | §6 | 118 |
| ④：三个不相交的数据角色；两轮步骤；记录带符号原始差与可收回余量比例 | §3.3 | 62、63、64、65、66 |
| ④：探针尚未解决路由；只是离线诊断 | §6；Responsible-use | 120、122 |
| ④：早期差异与完整优化后的谱系优势相关联 | §6 | 120 |
| ⑤：量的是继承的额外收益，不是 prompt 优化的总收益 | §6 | 111、112 |
| ⑤：个别效应方向与精度不一——HotpotQA 两档持平，PUPA 中档区间为正但很宽 | §5.1 | 84 |
| ⑤：深度不该被一棍子打死——谱系是保住"过了前一关才出现的信息"的实用办法 | §6 | 114 |
| ⑤："逐例具体 / 可一步吸收"是作者对基准的事先划分；没有给出可操作的检测器 | §4.1；§5.3 | 70、71、107 |
| ⑤ 右：作者设想的下一步——在并行根修订与串行子代之间分配提案；本文是第一步 | 摘要；§1；§6 | 22、35、119 |

## 自绘示意图说明（均非原文图）

- 图① 两张小图（星形 = 根重置的独立一步替代；分叉链 = 谱系，金色路径为一条被选中的父代链）：纯示意，节点数与层数无数据含义。
- ② 三泳道图：每个令牌写的是"该轮反思上下文里可见的要求记录条数"。**Root-local 每轮可见的到底是哪一条，原文该处符号被剥离，缓存内不可见**，所以海报只写"每轮只拿一条要求，不累计"，不写"第 t 轮那条"；两个历史臂逐轮为 1 / 2 / 3 / t 条，是按"累计记录"画的示意，不代表真实的轮数或每轮揭示条数（后者被剥离）。"相对上一行多了什么"一栏是本席对两个对比的文字归纳，差值的正负方向未写出（原式 (2) 被剥离）。
- ③ 阶梯图：每行按原文列出的先后顺序排列评测器揭示的要求，框宽不表示难度或时长。
- ④ 探针流程图：按 §3.3 文字画的流程示意，每批提案数被剥离，图中不标数量。

## 未上海报的缓存可见信息及原因

- 模型配置名（deepseek-v4-flash-0731 / deepseek-v4-pro-0813；gpt-5.6-luna / gpt-5.6-terra）：与"归因"主线无关，留给 SOURCE 备查。
- 每 run 的 12 / 12 / 12 / 20 面板与 20 个测试样本、双侧 95% 配对区间：属协议细节，海报只保留提案数匹配方式与"100 个留出样本只评一次"。
- GEPA 更严格保留规则下的四任务均值、"均值下降"等语句：数值全部被剥离，无法带条件地写出。
- 被剥离的全部效应量、区间宽度、配对运行次数、各档 δ：不补写。

## 阅读备注（不改 L2 记录）

- L2 的 q3_loss 写"独立的根修订与谱系等价"，比原文"often match / adds little / no consistent advantage"偏强；海报按原文写"常常相当""没有稳定加成"。
- "No task is depth-positive" 只限 GEPA 四个任务（§5.1）；共享结构任务上谱系优势跳升（§5.3），§6 径称 "The depth-positive tasks"。海报标题因此写成"GEPA 四任务上没有 depth-positive"。
- 配平历史对照的三种反馈条件里，只有第一种（First-failure feedback）的名称可见；另两种按 §6 的描述转述，名称标注"被截断"。

## L2 核对结论

逐项核对 q1（measured_own）、q2（open_failure）、q3（judgment）、q4（fits）与六条子卡判断所依据的原文表述，均能在缓存中定位；未发现改变档位或 q1 / q3 / q4 的实质错误。Correction：0 条。
