# 2611.40416 · TAME: A Unified Acceptance Model for Self-Improvement Loops with Statistical Guarantees — 数字与主张对照表

- 论文：TAME: A Unified Acceptance Model for Self-Improvement Loops with Statistical Guarantees（arXiv 2611.40416v1，2026-11-30）
- 全文材料：research/fulltext/2611.40416.txt（**节选缓存**，仅本地：摘要、§1–§5、§7–§8 可见；§4/§5 个别行内数学值在 HTML→文本时丢失；Appendix A–G、§6 不在缓存）
- 初筛记录：batches/inc-l2-34#2611.40416（L2：P3 / confirmed / to_l3，F2/F5，judgment；evidence_gated_retention + make_the_improver_editable 锚点；q1 proof、q4 fits）
- 海报：reel/2611.40416/poster.html（1800×1350 浅冷底横版，"四旋钮 · 三锚示意图 · 失败对照条 · LLM 锚测试 · 读法边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 规则四旋钮 | 容差 · 锚 · margin · 评估数据；对任意提议者、对部署过的每个状态给出保证 | 摘要、§1 Approach、§2 |
| 导语 · 三条保证 | margin 高于噪声 → 平均不回落；start / record 锚 → 每类别整段 ≥ 锚 − (η+ε)；incumbent 锚只约束单次接受、损失累加 | 摘要、§3 T1 / T2 / Proposition 1 |
| 导语 · 608,743 | 定理条件下 608,743 次接受编辑零失败 | 摘要、§4 Certified regime |
| 导语 · 13/30 | 无锚 30 次 LLM 运行 13 次在某部署状态丢类别而均值上升，终态不可见 | 摘要、§5 anchor test、Table 2 |
| 四旋钮 T | η 与 ε 一起进界；start / record 门把整段累计损失压在同一界内 | §2 TAME and its anchor、§3.3 T2 |
| 四旋钮 A | incumbent（会往下走）/ start（不动）/ record（只升不降）；只有不下移的锚给出整段界 | §2 Anchors、§3.3 |
| 四旋钮 M | 接受要求平均增益 ≥ margin 且高于估计误差；认证域 10–20 SE、实践域 1–2 SE | §2、§3.2 T1、§4 "A margin stabilizes" |
| 四旋钮 E | 四个不相交来源 feedback / certification / test / search；certification 只放 accept-reject 位；"An anchor checked on data that the editor can memorize protects nothing" | §2 Estimation and splits、Certification、§4（Appendix E.3 转述） |
| 三锚示意图 | 部署状态类别分逐步下行的折线；incumbent 锚跟随；start 锚水平；record 锚在 t1 上移后水平；容差带；"累计丢失"括号 | **示意**：按 §2 规则与 §3 T2 / Prop 1 的逻辑绘制，不对应原文 Figure 1 的版式与数值 |
| 示意图说明 · t1 创纪录 | t1 抬高平均并创下新纪录 → record 锚上移；之后每次跌幅 < η，incumbent 门一路放行 | §3.3 T2(b)、Proposition 1（示意） |
| 读法（图下） | incumbent 比较"候选 vs 现任"每次在容差内但累加；start / record 比较"候选 vs 不下移的水平" | §3.3、§4 "The incumbent gate checks every category…" |
| T1 卡 | 每次接受抬高真实平均、不回环；认证项重抽时必须有 margin；多数类别 / LLM judge 规则即使评估精确也可能永远循环（Condorcet，Prop 4） | §3.2 Theorem 1 与其后文 |
| T2 卡 | start 锚：每类别每时刻 ≥ 起点 − (η+ε)，不论接受多少次；record 锚：≥ 最佳水平 − (η+ε)；条件：新鲜 i.i.d. 项、被评状态先固定、只放 accept-reject 位；Prop 2 一个 certification 集可复用 | §3.1 Lemma 1、§3.3 Theorem 2、Guantees in brief "Reuse" |
| Prop 1 卡 | 认证 margin、不带锚时仍有类别跌到起点以下 0.60；incumbent 门下 0.50；随接受编辑数增长 | §4 "A certified margin does not replace the anchor" |
| 代价卡 | 增益排序 average > incumbent > start > record（≤0.01；Prop 3）；强冲突下 start 门比 keep-if-better 少 0.13–0.20，三问题里两个 start / record 只接受少数编辑；认证 margin 下 n=100 时 18,000 次运行只接受 1 次编辑 | §4 "Stricter anchors accept fewer updates"、"Certified regime: no failures, at a cost" |
| 失败对照条 | keep-if-better 40–98% 运行丢类别；incumbent 门 20–58% 且随决策数增长；start / record <1%；average 门较少但不是为防它设计 | §4 "Without a fixed anchor, categories are lost during the run"（强冲突） |
| 对照条注 | 条长按区间上限线性映射（示意）；认证域 608,743 次接受编辑无一降低真实平均、无回环、start / record 门无类别超出 T2 界；n 从 100 到 20,000 新鲜项/类别 | §4 Setup、Certified regime |
| 结束时看更安全 | keep-if-better 运行中丢类别最高 67%，终态仍显示至多 5%；start 门"比最佳水平低 0.2 以上"最高 66%，record 门至多 2% | §4 同段 |
| margin 旋钮 | 无 margin：平均回落 >0.02 几乎每次；1 SE：最高 74%；2 SE：至多 5%，同一决策数下增益更少；编辑者能记住的验证集上的锚 protects nothing | §4 "A margin stabilizes the average and slows improvement"（Appendix E.4 / E.3 转述） |
| LLM 设置 | Qwen3-4B 任务模型 = 编辑者；Reasoning Gym 六类；起点 0.15–0.60（均 0.39）；每决策看 12 条 feedback 失败项写一个修订；500 项/类别 test 集；50 决策 × 15 次运行；复用 200 项/类别验证集 vs 认证、margin = 两个配对标准误 | §5 Setup、The anchor test |
| 丢类别 | 无锚（keep-if-better + average 门）13/30；start / record 0/30；incumbent 0/15；每运行约 4 次接受，分不开 incumbent 与 start；100 个提议里 66 个抬高平均同时压低某类别 | §5 Setup、The anchor test、Table 2、Figure 3 |
| 损失出现在均值上涨时 | 13 次里损失首次出现的提示词 test 平均都高于起点；7 次是第一个被接受的编辑；一例平均 0.39→0.61、simple geometry 0.29→0.08；最终提示词 30 次运行 0 次仍显示 | §5 The anchor test |
| 锚的代价 | keep-if-better +0.44；average 门少 0.04；start 门少 0.06（缓存在此截断，record 门数值不可见，未引） | §5 "The anchors cost gain" |
| 读法边界 1 | 保证只覆盖被测类别；无类别度量的行为不受保护；冗余不受测（删掉多道保险之一不改分数） | §8 Limitations、§1 |
| 读法边界 2 | 固定评估器；评估器随系统演化是未来工作；认证项相依时 ε 被低估；verifier 偏差 ≤δ 则界加 δ；LLM judge 偏差未知则保证失效 | §8 Limitations |
| 读法边界 3 | LLM 只在实践域、一个 4B 模型、一个套件、每规则 10–20 次运行；三个实验两个是压力条件；运行太短展示不了 incumbent 锚下的累积 | §8 Limitations、§5 |
| 读法边界 4 | 不是新提议者；不主张按类别门控一定优于按平均门控 | §1 Contributions、§2 |
| 读法边界 5 | 缓存为节选；Appendix C 证明、margin / evaluation test 的 LLM 结果、§6 不在缓存 | 原文核对记录 |
| 读法边界 6 · 与 ready 池关系 | MetaAct replay 验证门 / Masked Erosion 验收门只按成功率 / Feedback Contract 按配对标准误发放分数各是一个旋钮取值；整段运行逐类别的界池内无同类 | 本期编辑判断（selection-026） |

## 海报中的示意元素
- 三锚示意图（折线 / 锚线 / 容差带 / 括号）为示意，按 §2 规则与 §3 定理的逻辑绘制；纵轴无刻度，不对应原文任何实验数据。
- 失败对照条的长度按原文区间上限线性映射，区间文字为原文。
- "与 ready 池的关系"为本期编辑判断，不是原文主张。

## 未上海报但核对过的相关数
- §1：keep-if-better 下被接受的编辑破坏当前版本已解项目的 2.5–43%（Wang et al., 2026 转引）。
- §3.2：缓存分数在一个固定集上且平局拒绝时，缓存平均严格上升、循环不回环，但上升的不是真实分数（§3.4）。
- §4：认证域下 start 门在 n=100 时恢复精确评估增益的 42%、record 门 14%；margin 两个标准误与精确评估相差 ≤0.02。
- §5：起点提示词由 Reasoning Gym 六个生成器（chained sums、products、gcd、lcm、leg counting、simple geometry）构成；答案由 Reasoning Gym 自带程序判分。
