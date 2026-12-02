# 2611.39968 · Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop — 数字与主张对照表

- 论文：Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop（arXiv 2611.39968v1，2026-11-29）
- 全文材料：research/fulltext/2611.39968.txt（**节选缓存**，仅本地：摘要、§1、§3–§7 可见；§3.3 / §5.2 / §6 的行内数学值在 HTML→文本时丢失；§5.4 在 5.4.1 处截断；Appendix A–D 不在缓存）
- 初筛记录：batches/inc-l2-34#2611.39968（L2：P3 / confirmed / to_l3，F1/F3，judgment；search_agent_architecture + diagnose_self_improvement 锚点；q4 fits）
- 海报：reel/2611.39968/poster.html（1800×1350 深底横版，"预算地图 · 三段分解 · 先测再修三步 · 统一 effort 对照 · 读法边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 规模 | 75 次完整循环、966 个 harness、>445,000 次 τ-bench 对话；未见任务；2× executor 输出 token 预算 | 摘要 |
| 导语 · prompt/guard | 留出 −3.0 到 +0.2pp | 摘要、§5.1 |
| 导语 · 路由器 | 跨五个 proposer 172/180（95.6%）胜 root；109/180（60.6%）超预算 | 摘要、§5.3 |
| 导语 · 先测再修 | 预算违规 38/72 → 2/72；六个修订种子留出增益全正 | 摘要、§5.4.1 |
| 导语 · 判断 | 路由器不超过统一 medium effort；"harness evolution here acts primarily as automated, training-free compute calibration" | 摘要、§6、§7 |
| 预算地图 · 预算线 | 预算 = 2 × root 平均输出 token / episode；预算内 / 超预算 | §3.1 |
| 预算地图 · 聚类与计数 | prompt 指引 / guard −3.0…+0.2pp、候选平均不胜父代；开环路由器 172/180 胜、109/180 超；先测再修 38/72→2/72、留出 +11.6±2.9 | §5.1、§5.3、§5.4.1、摘要 |
| 预算地图 · 参考点 | L / M / H = 统一 low / medium / high effort；M 为预算内参考、与路由器配对比较无显著差异 | §5.2、§6 |
| 预算地图 · 右栏 | 每循环 4 轮 × 3 候选 + root = 13 个 harness；提议者与候选选择都碰不到留出奖励；执行器 gpt-oss-120b；τ-bench retail | §3.1、§1 |
| 预算地图注 | 点位与刻度为示意，只标注原文给出的聚合计数 | 原文核对记录（Figure 4/6 逐点不在缓存） |
| 三段分解 | 无约束 oracle / 合格 oracle / shipped 增益；shipped = 无约束 − cap loss − selection loss；cap loss = 候选超预算丢掉的潜在改进；selection loss = 最佳合格候选 − 按 search 分选出的 | §3.2 |
| 为什么 prompt/guard 不泛化 | 1,380 条 root episode：训练任务总带 order ID 且无条件请求、测试任务有省略 / 条件请求；修失败的规则同时压低成功任务；guard 只在要写库时介入、常在错误计划已成形后；36 个候选里 32 个退化 | §5.1 |
| 为什么路由器难守预算 | 成本取决于规则触发频率；静态轨迹与旧候选成本给不出新路由器成本；high-effort 约 673 输出 token、medium 约 255；search 上贴预算的到未见任务常超 | §4.2 |
| 先测再修 · 步骤 1 | 50 个 search 任务各 1 次 rollout（共 50 个任务）；均值超阈值触发修订，省掉其余两次（该草稿 2/3 的 search episode） | §4.2 |
| 先测再修 · 步骤 2 | 通过初筛补齐到 150 个 search episode；超阈值（留安全裕度）仍触发修订 | §4.2 |
| 先测再修 · 步骤 3 | proposer 收到路由器代码、各级别实测 token、各级别分配回合数、重生成频率；朝目标修订并保留原策略；最多三次；留出不参与 | §4.2 |
| 对照 discard-and-resample | 拒掉超预算草稿、最多两次重采样、不提供细节反馈 | §4.2 |
| 效果 | GLM-5.3 六种子 / 方法、search-only：违规 38/72→2/72；浪费 search episode −53%；六个修订种子全正，+11.6±2.9 vs +5.4±6.4；72 个初稿 64 个触发修订，有的 token 达 root 数倍 | 摘要、§5.4.1 |
| 路由器接口 | route(stage, info, ctx)，≤150 行 Python，评估前检查语法与签名；Turn / Call 两阶段；Call 阶段可重生成一次、两份响应 token 都计入；不能访问环境状态、工具实现、领域策略、评测结果 | §4.1 |
| 路由器 ≈ 统一 medium | 同样 token 下 65 个留出任务配对检验未确立显著差异；从统一 medium 起步演化在两种 cap 下都退化；离线 TF-IDF 开场消息分类器追踪同样成本–精度趋势 | §6 |
| 三个复现分配器 | Confidence-Turn 用 token log 概率；BAAR-Turn 训 ModernBERT、验证 AUC 一般、一个种子留出超 cap；CPO-RL-Turn 三种子分别塌向统一 medium / 初始策略 / 统一 low | §6、Table 4 |
| 成立条件 | Qwen3.8-27B、Inkling 2 Small、gpt-oss-20b 对更高统一 effort 无显著改进；τ-bench airline 复现留出增益与预算违规；更强 proposer 多数精度提升在第 1 轮，之后主要改善预算合规 | §6、Appendix C.2（转述）、Table 15 |
| 留出与噪声 | 实验前切分；提议者与候选选择碰不到留出奖励与 token；root 跑 12 次估计翻转率与留出标准误（数值丢失）；报告跨种子均值 ± 标准差与任务配对 t | §3.1、§3.3 |
| 读法边界 1–4 | 主结论是判断；optimizer token 未单独核算；范围（单执行器、115 测试 / 65 留出、按 proposer 分别搜索）；三种子扫描用 combined-cost、六种子用 search-only | §6、§3.1、原文核对记录 |
| 读法边界 5 | 缓存为节选；丢失值清单；"修订目标 1.5×"在缓存中不可见、未引 | 原文核对记录 |
| 读法边界 6 · 与 ready 池关系 | BiPA / Memory Tax 同属先对齐算力再读增益；本篇新增预算约束进循环、三段分解、路由器 ≈ 统一 medium 的匹配预算对照 | 本期编辑判断（selection-026） |

## 海报中的示意元素
- 预算地图（散点 / 参考点 / 预算线 / 刻度）为示意：点位与刻度不代表原文逐 harness 数据，只标注原文给出的聚合计数；参考点 L / M / H 的位置为示意（原文 medium / high 的 token 倍数在缓存中丢失）。
- 三段分解柱图为示意，只表达 §3.2 的定义关系，不按原文数值比例。
- 先测再修三步为按 §4.2 文字顺序绘制的流程卡，不对应原文 Figure 2 / Algorithm 1 的版式。

## 未上海报但核对过的相关数
- §3.1：每循环 4 轮 search、每轮从当前最高分合格 harness 生成 3 个候选，含 root 共评估 13 个 harness；两种 eligibility 规则（search-only 为主、combined-cost 为回顾性补充）。
- §5.3：五个 proposer 的名字（Gemini 4 Argon、Gemini 3.8 Flash、DeepSeek V4.1 Flash、GLM-5.2、GLM-5.3）；每 proposer 丢弃 49–60 个超预算草稿；GLM-5.3 72 个候选中 63 个胜 root、38 个超 search token cap；GLM-5.2 上去掉候选成本历史或丢弃过滤进一步退化（Table 12）。
- §5.4.1：combined-cost 规则下跨 345 个 episode 的违规变化（数值丢失）。
