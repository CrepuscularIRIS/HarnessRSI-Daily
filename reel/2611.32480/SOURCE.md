# 2611.32480 · VISE: Verifier-Independent Skill Self-Evolution with Feedback from Tool Implementations — 数字与主张对照表

- 论文：VISE: Verifier-Independent Skill Self-Evolution with Feedback from Tool Implementations（arXiv 2611.32480v1，2026-11-24）
- 全文材料：research/fulltext/2611.32480.txt（**节选缓存**：含摘要、§1、§3、§4、§5.1–5.2、§6.1–6.4、§7、Limitations；缺 §2、Table 1–3 数值、附录 A–C；部分数值在缓存中被剥离）
- 初筛记录：batches/inc-l2-28#2611.32480（P3 / confirmed / to_l3，F2，capability；abstract_experience_into_guidance + evidence_gated_retention 锚点）
- 海报：reel/2611.32480/poster.html（1500×1700 浅底竖版，"源码漏斗 · 五信号源区间条 · 受益分布"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 头部 · +9.14–13.35 | VISE 作为四种演化方法（Self-Refine / TraceEvo / SkillLearn / SkillRevise）的追加修订阶段，相对 No-verifier 的总体 P@1 增益（pp） | 摘要、§5.2 |
| 头部 · +12.36–18.29 | 三次执行全成功的任务占比增益（pp） | 摘要、§5.2 |
| 头部 · 46.35→61.37 | 冻结后直接迁到 §3.2 的 233 个 SkillsBench 变体：总体成功率 46.35–49.36% → 61.37–66.52% | §6.2 Fig 5 |
| 头部 · 4 + 3 | 四种演化方法 + 三种验证器反馈对照（Binary / Report / Diagnostic） | §5.1 |
| 问题陈述 | 任务特定验证器不总可得；反馈须指出哪条指令缺/错、怎么改 | 摘要、§1、§3.3 |
| ① 构建工具 | 给定请求 r 复用/生成脚本得 S；由 S 与 r 生成初始指引 G | §4.1 |
| ② 抽取操作知识 | LLM 读完整源码（有解析支持时附语法索引）→ workflow 级记录〈能力, 适用条件, 有序步骤, 实现约束, 源码引用〉；模型标文件/行范围，VISE 核对并附代码；物体计数示例 | §4.2 Eq.1 |
| ③ 构造反馈 | 以 r 与历史轨迹为上下文对照 K 与 G；对齐记录（任务要求 / 现有指令 / 支撑知识 / 缺口）；反馈项 = 问题 / 建议 / 何时适用 / 引用；更正引冲突原文 | §4.3 |
| ④ 修订指引 | 原文段落 ↔ 替换指令 + 所回应反馈项；唯一匹配且不重叠；得 G′，脚本不变；冻结后评估 | §4.4 Eq.2 |
| 案例注 | 视频计数：原执行 CSV 建好后才对单帧调用计数器；修订后进"帧–模板"循环、解析打印计数并汇总 | §6.3 RQ3 |
| 五信号源 · No-verifier | 请求 + 脚本 + 指引 + 历史轨迹 = 基线 | §5.1 |
| 五信号源 · Binary | 加 PASS/FAIL；降低 Self-Refine 的总体 P@1 | §5.2 |
| 五信号源 · Report | 再加测试失败报告（期望/观测值）；四种方法总体 P@1 +2.37–8.38 | §5.1、§5.2 |
| 五信号源 · Diagnostic | 判定 + 评估元数据 + 诊断消息 + 失败轨迹；Report→Diagnostic 对 Self-Refine/TraceEvo 升、对 SkillLearn/SkillRevise 降 | §5.1、§5.2 |
| 五信号源 · VISE | P@1 / P@3 / 全成功 +9.14–13.35 / +4.59–7.93 / +12.36–18.29，四方法全升 | §5.2 |
| 对三种验证器条件 | P@1 与全成功更高：超最佳验证器条件 P@1 0.76–9.16、全成功 3.62–16.10（后者每法差距更大）；P@3 排序因方法而异（VISE 在 TraceEvo、SkillLearn 最高）；SkillLearn/SkillRevise 原生流程 P@1 与全成功更高而 VISE P@3 更高 | §5.2 |
| 区间条刻度 | 刻度 −10 至 +20 pp；Report 条 2.37–8.38；VISE 条 9.14–13.35；Binary 为负向点（Self-Refine）无数值 | §5.2 |
| 谁在受益 | 只成功 1–2 次的任务占比：VISE 20.3–22.3% vs No-verifier 29.1–32.2%；SkillLearn 公共集 VISE 与 Report P@3 同 61.58%，"至少成功一次"中全成功占 67.0% vs 40.4% | §6.2 Fig 6 |
| 组件对照 | 60 任务（TraceEvo）：去工作流修订 P@1 与全成功降、P@3 不变；至少成功一次的任务平均成功次数 1.93→2.26；解 46 vs 36（直接源码+轨迹改写）；去工作流对齐后 P@1 优势缩小、一次成功任务更多、三次相近 | §6.4 Table 3 |
| 反转 1 | SkillLearnBench 软件工程：Report +5.9–21.6，VISE 变化上限 3.9%（下限在缓存中被剥离） | §6.1 Fig 4 |
| 反转 2 | Productivity Tools：Diagnostic 让 SkillRevise −21.6；VISE +3.9–15.7（四方法）；数学/OR 与 Utilities/Other 上 VISE 全胜 | §6.1 |
| §3 实证 | CoEvoSkills 52.44→46.44 两次评估，相对 No-skill 收益 10.24 / 9.96；Self-Refine 两次各 50 题满分，9 题丢 9 题得；P1/P2/P3 变体可削弱或反转技能收益 | §3.1–3.2 |
| 设置 | SkillsBench + SkillLearnBench；GPT-5.5 同时演化与执行；每任务 3 次下游执行、基准原生验证器；P@1 / P@3 / 全成功按任务等权汇总 | §5.1 |
| 限制 | 闭源/远程 API 工具只有调用逻辑可见；源码抽取额外 token 成本未报；RQ3 单案例；缓存节选 | Limitations、§4.2、§6.3 |

## 海报中的示意元素
- "源码漏斗"四段的左侧色条宽度（28/22/16/10 px）为**示意**，表示信息从脚本收窄到定向编辑，不对应原文图形。
- 五信号源区间条按刻度线性映射；Binary 与 Diagnostic 无单一区间，用点/文字标注。
- "谁在受益"双柱按 29.1–32.2% 与 20.3–22.3% 的区间中值线性缩放。

## 未上海报但核对过的相关数
- §5.2：Skill-Creator 为未演化基线；No-verifier 下只有 SkillRevise 超过它。
- §6.2：耦合需求变体对每种方法都是最低分类，修订后亦然。
- §6.4：Full VISE 在 P@3 上与去工作流修订相同。
