# 2612.00733 · MESH: Co-Evolving Beliefs and Solutions for Recursively Self-Improving Discovery — 数字与主张对照表

- 论文：MESH: Co-Evolving Beliefs and Solutions for Recursively Self-Improving Discovery（arXiv 2612.00733v1，2026-12-01）
- 全文材料：research/fulltext/2612.00733.txt（**节选缓存**，仅本地：摘要、§1、§4、§5、§6 可见；§2–§3 不在缓存；行内数学符号（分支上界 K、退役阈值 K、信念/槽/候选的符号）在 HTML→文本时丢失；Appendix A 与 §5.5 以后不在缓存；无 .full.txt）
- 初筛记录：batches/inc-l2-35#2612.00733（L2：P3 / confirmed / to_l3，F1/F5，capability；attribute_and_patch_incumbent + population_search_executable_fitness 锚点；q1 measured_own、q2 challenges_barrier、q4 fits）
- 海报：reel/2612.00733/poster.html（1800×1350 暖纸底横版，"信念槽 × 搜索树示意图 · 三种失败读法 · 同预算对照 · 递归账 · 消融表 · 读法边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 分数与证据 | 每次执行既量化候选质量也提供关于假设的证据；现有树搜索主要靠分数 | 摘要、§1 |
| 导语 · 信念槽四要素 | 目标候选 · 机制（引用支持它的候选）· 干预 · 预期结果 | 摘要、§4.1 |
| 导语 · 按已产生的改进竞争预算；有界执行序列；弱首版可被精炼 | 同上 | 摘要、§1、§4.2 Bounded commitment |
| 导语 · 17 / 19 · 0.203→0.253 · 结构不改平台期 | 19 任务 17 最佳；MLE-bench IQM 0.203→0.253；换结构不改变平台期 | §5.2 Main Results、摘要 |
| 示意图 · 三个信念槽 | 槽 1 执行 5 / 改进 2 / 累计 +0.11；槽 2 首执行失败、诊断与预期矛盾、执行 3 / 改进 0；槽 3 空槽、连续若干分支无改进退役、下次修订填入 | **示意**：按 §4.2 Credit / Allocation 与 §4.3 的规则绘制，数值为虚构占位，不对应原文任何实验 |
| 示意图 · 槽记录不能靠改措辞重置 | 统计归槽不归信念，改写措辞不能重置记录，只有退役才清 | §4.2 Credit |
| 示意图 · 搜索树 + 有界分支 + 委托执行 | 粗线 = 信念导向分支（首执行崩溃 → 修复 → 第 3 次超 incumbent 关分支）；虚线 = 分数驱动委托执行 | §4.2（分支关于首次超 incumbent；委托执行按分选父代）；Figure 1 的 e1/e2/e3 逻辑重绘为示意 |
| 示意图 · 修订读作反驳 | f1 诊断与预期矛盾 → 改写 / 重定向 / 替换 | §4.1（三种情形）、§4.3 |
| 图下读法 | 分数不说为什么；结果对照预期才能三分；信用按实测改进记槽；委托执行是参照 | §4.1、§4.2 Eq.(2)(3)、§1 "delegation is the reference" |
| 三种失败读法 · 崩溃 | 实现局限，由分支后续执行修复，不反驳假设 | §4.1 "A crash exposes an implementation limitation" |
| 三种失败读法 · 朝预期动未超 | 精炼实现（分支内或下次修订） | §4.1 "An outcome that moves toward [expected] without improving the incumbent" |
| 三种失败读法 · 诊断矛盾 | 反驳机制 → 改写 / 重定向 / 替换；Figure 1 例子：验证精度不升、训练损失高 → 欠拟合 → 加宽网络 → 新 incumbent | §4.1、§4.3 Figure 1 解读 |
| 预算卡 | 每槽记录消耗执行数、改进 incumbent 的执行数、累计改进；Thompson 采样按每次执行的改进率 × 改进均值；分支与委托同台；归槽不归信念 | §4.2 Credit / Allocation, Eq.(2)(3) |
| 同预算对照 · 设置 | Mesh 委托 AB-MCTS-A 并共享树 / worker / 提示；MLGym 16 次（gpt-5-mini）、MLE-bench 40–50 次（Claude Sonnet 5）；三种子；基线 Linear / MCTS / AIRA / MLEvolve / AB-MCTS-A | §5.1 Baselines / Evaluation |
| 同预算对照 · 17 / 19 · 1.26 vs 2.74 · 0.445→0.463 · 0.203→0.253 | 同海报 | §5.2、Table 3 |
| 两个例外 | Breakout 低 0.9 分；Battle of the Sexes 对手复制首招、分数即可引到 1.440 | §5.2 |
| 换结构不改平台期 | aptos2019 五基线 QWK 0.167–0.192 vs 0.297；MLE-bench 中位归一分 0.179–0.196 vs 0.259；AB-MCTS-A 领先 13 任务、MLEvolve 4 个 | §5.2 "Search structure does not move the plateau" |
| 递归账 · 139 / 166 · 29.5% / 9.9% / 8.7% · ≥84% | 信念导向分支 139/166 执行；首执行之后 29.5% 改进 vs 9.9%（AB-MCTS-A）vs 8.7%（Mesh 委托）；每次运行贡献后续上升 ≥84% | §5.3 Figure 3 |
| 递归账 · 25 / 67 · 22% · 16 / 41 · 76% vs ≤48% · 2.2×→5.4× | 同海报 | §5.3 |
| 消融表 · Colonel Blotto 22% / 0.2% / 59% | 去机制+预期结果 22%；分支上界设 1 损失 0.2%；第 5 次执行后冻结 59% | §5.4 Table 4 |
| 消融表 · CIFAR-10-L1 43% / 54% / 32% | 同海报 | §5.4 Table 4 |
| 消融注 · 任一模块 >40%；BoS 0.003 | 同海报 | §5.4 |
| aptos2019 卡 · 3.6 倍 / 1.6 倍 / 七次 | 最后三个改进分支增益是前三个的 3.6 倍、面对高 1.6 倍的 incumbent；最大增益前连续七次修订各记录一个被反驳的假设 | §5.3 "Revision sustains progress" |
| 读法边界 1 · 额外算力未核算 | 高层 agent 修订是基线没有的额外 LLM 调用；无 token / 费用核算；无等量反思对照；委托执行 8.7% 与消融为作者反驳 | L2 biggest_gap + §4.3 / §5.3（原文未给核算） |
| 读法边界 2 · 预期定性非校准；信念质量依赖模型；总体 +0.018 | "expected outcomes are qualitative rather than calibrated"；"Belief quality depends on the underlying language model"；IQM 0.445→0.463 即 +0.018；收益集中 MLE-bench | §6、§5.2 |
| 读法边界 3 · 单次 run | "Extending the recursion across runs, tasks, and domains is a natural next step" | §6 |
| 读法边界 4 · 协议与方差 | MLGym 报 Best Attempt；MLE-bench 报 best-validation 候选 private-test；Tables 1–3 三种子；Figure 3 单种子 | §5.1 Evaluation、§5.3 |
| 读法边界 5 · 缓存为节选 | Appendix A、§5.5 以后不在缓存；K 等符号丢失 | 原文核对记录 |
| 读法边界 6 · 与 ready 池关系 | SkillPlumber（指令级覆盖）/ GEPA-Curator（可学任务筛选）与本篇三分失败 + 预算分配的差异 | 本期编辑判断（selection-027） |

## 海报中的示意元素
- 信念槽 × 搜索树示意图（节点 / 边 / 有界分支折线 / 委托虚线 / 槽内计数）为示意，按 §4.1–4.3 的规则绘制；槽内"执行 5 · 改进 2 · 累计 +0.11"等为虚构占位，不对应原文数据。
- 消融表的数值为原文 Table 4 的转述（百分比 = 损失占对 AB-MCTS-A 增益的比例）。
- "与 ready 池的关系"为本期编辑判断，不是原文主张。

## 未上海报但核对过的相关数
- §1：16 of 41 improving branches succeed only after a failed first execution（与 §5.3 一致）。
- §5.2：Mesh 在 MLE-bench 的中位归一分 0.259；AB-MCTS-A 是 Prisoner's Dilemma、jigsaw-toxic、kuzushiji 上最弱基线而 Mesh 最强。
- §5.3：AB-MCTS-A 在三个赛题上第 18 次执行后停止改进；Mesh 在三个赛题上过中点后反超最强基线。
- §5.4：Battle of the Sexes 各臂相差 0.003。
