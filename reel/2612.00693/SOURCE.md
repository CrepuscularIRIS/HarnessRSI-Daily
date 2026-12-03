# 2612.00693 · Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? — 数字与主张对照表

- 论文：Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench（arXiv 2612.00693v1，2026-12-01）
- 全文材料：research/fulltext/2612.00693.txt（**节选缓存**，仅本地，全文短：摘要、§1、§3–§7 可见；§2 不在缓存；Appendix A / B / C 不在缓存；三个 EPAM 对比的分值等行内数值丢失；无 .full.txt）
- 初筛记录：batches/inc-l2-36#2612.00693（L2：P3 / confirmed / to_l3，F1/F3，judgment；diagnose_self_improvement + search_agent_architecture 锚点；q1 measured_own、q2 open_failure、q4 fits；B 类审计方法留范围）
- 海报：reel/2612.00693/poster.html（1600×1600 浅灰蓝方版，"2×2 方格示意图 · 覆盖审计条 · 补齐定价 · 配对不确定度 · 对闭环的用法 · 读法边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 差中之差 | 两模型各跑两 harness、四格可比 | 摘要、§1、§3 |
| 导语 · 两个快照 | TB 2.0（2026-08-26，142 行）、SWE-bench Verified（2026-10-13，180 行） | §4 Data |
| 导语 · 9/17、8/13 | 前 20 单模型条目中处于完整方格的 | 摘要、§4、Table 1 |
| 导语 · 没有一条目干净 | 四格同时满足 30 天内且 harness 版本一致：无；能查到的逐任务对比全部混合协议 | 摘要、§4 |
| 导语 · 0/6 vs 9/11 | TB 最近 30 天的 6 个单模型条目 0/6 有方格，旧条目 9/11 | 摘要、§4 |
| 导语 · 5 / 6 / 3 / 28 / 20 | 复用：TB 5 次（严格供应商约束 6 次）、SWE-bench 3 次；干净：28 与 20 次 | 摘要、§5 |
| 方格示意图 · 四格 | 分数与注释（检查点 / 努力 / commit / best-of / 14 个月）为**示意**，不对应真实条目 | **示意**：按 §3 clean square 定义绘制 |
| 方格示意图 · 差中之差公式 | Δ = [A,1] − [A,2] − [B,1] + [B,2]；消去加性模型与 harness 效应；参考对的选择进入 Δ；一个条目可在多个方格里 | §3（公式 (1) 的文字形式） |
| 方格示意图 · 干净方格 | 一个协议钉住模型检查点与 harness 版本，固定任务、预算规则、试验选择策略；需要协议元数据；best-of-several 抬高单元 | §3 Run conditions |
| 方格示意图 · 覆盖检查 | 只需模型与 harness 标签；可用于 web / tool-use / research agent 榜单；缺失配对与不精确比较分开 | §6、§1 Contribution |
| 覆盖审计条 · 四行 | TB 30 天 0/6 vs 9/11；14 天 0/5 vs 9/12；60 天 0/6 vs 9/11；SWE-bench 1/4 vs 7/9（三窗口同） | §4 The gaps are in the newest entries |
| 覆盖审计条注 | 两个榜单在快照前数月无新条目 | §4 |
| 完整 ≠ 干净卡 | TB 9/17、SWE-bench 8/13；无一干净；版本当不同 harness TB 9→5；多模型条目 TB 3 / SWE-bench 7（排名 3–18、74.4–78.8%，前 20 范围 74.4–79.2%） | §4、Table 1 |
| 随时间回放卡 | 登顶即有方格 TB ≤6/16、SWE-bench ≤4/19；后来补齐的中位等待 3 / 71 天；SWE-bench 69 个单模型 top-10 里 35 个有方格 | §4 Over time、Table 2 |
| 补齐 · 设计一 | TB 5 次（严格锁定 6 次：Codelia×GPT-5-mini、Meta-Harness 与 NexAU-AHE×Claude Opus 4.7 / 4.6、Simple Codex×GPT-5.5 / GPT-5-Codex、WOZCODE×Claude Opus 4.6）；SWE-bench 3 次；补出的方格仍混协议 | §5 Closing the gap、Table 3 |
| 补齐 · 设计二 | 全新单一协议 28 / 20（两种锁定同）；"一次运行"定义；前提配置还能跑 | §5、§6 |
| 谁来做、记什么 | 维护者发布公共协议、提交时接受第二模型运行；提交者给钉定容器；记录检查点 / harness commit / 预算 / 任务级分数 / 全部试验；私有或停用配置标 unevaluated | §5 Who should run them |
| 配对不确定度卡 | 单试验中位 SE 独立 9.8 vs 配对 6.0；最多五试验 8.4 vs 4.0；任务抽样下限 ≈3.4；80% 功效 MDE ≈9.5；4 个归档 TB 块 88–89 任务 | §5 What a completed square can detect |
| 预测与观察卡 | 预测三试验 SE 4.43 vs 观察 4.38；SWE-bench 单次运行 80% 功效阈值 5–6 分，超过所有相邻前 20 分差；报告估计量、重复次数、配对不确定度 | §5 |
| 能查到的对比卡 | 三个 SWE-bench 前沿方格差中之差在零点 1.6 分内（配对 SE 1.7–2.1）但混努力 / 检查点；三个 EPAM AI/Run 对比跨 14 个月；HAL 七基准 304 对中 66 对跨 scaffold 反转（引用）；SE 不含协议偏差 | §3（HAL）、§4 What the available contrasts show |
| 对闭环的用法 · 三条 | 改了 harness 只在一个模型上涨分不是证据；覆盖检查零成本；与金融榜单抽奖 / 分辨率假说的层次差异 | **本期编辑判断**（§6 的建议用于闭环） |
| 读法边界 1 | 干净方格没有真的跑；28 / 20 未执行；阈值只在 TB 归档块拟合 | §5、§7 |
| 读法边界 2 | 两个榜单、单一时点；近期组小（6 与 4）；TB 日期按批次（19 条同为 5 月 14 日） | §7、§4 |
| 读法边界 3 | 标签匹配依赖 Appendix A 显式表；记录可能漏已删提交、协议细节、未披露路由 | §7、§4 Data |
| 读法边界 4 | 干净方格仍混合 harness 设计与 vendor 调优；阈值依赖任务数 / 组合 / 方差；对数尺度对比可能不同 | §7、§3 |
| 读法边界 5 | 缓存为节选；Appendix A / B / C 不在缓存；9/17、8/13 逐条目不可复核 | 原文核对记录 |

## 海报中的示意元素
- 2×2 方格示意图（四格分数、协议注释、"mixed"注记）为示意，按 §3 的 clean square 定义绘制；不对应任何真实条目。
- 覆盖审计条的长度按"有方格的条目占比"映射（0% / 25% / 75% / 77.8% / 81.8%），分数为原文。
- "对 harness 自改进闭环的用法"与"与 ready 池的关系"为本期编辑判断，不是原文主张。

## 未上海报但核对过的相关数
- §1：快照里 TB 2.0 榜首为 NexAU-AHE 跑 GPT-5.5，84.7%；十个最新的单模型 top-20 条目里九个连混合对比都没有。
- §3：更长的环（cycles）也给对比但涉及更多配对，作者单独计数。
- §4：TB 四个有方格条目共享 TongAgents 与 Terminus-KIRA 构成的同一个方格；九个都不需要 Terminus 2 运行；SWE-bench 八个里六个需要 mini-SWE-agent 运行；三个 mini-SWE-agent 单模型条目没有第二 harness。
- §5：TB 单次运行前沿估计的 80% 功效阈值 5–6 分为 SWE-bench；"For a claim restricted to these exact tasks, additional trials reduce rerun uncertainty without a task-sampling floor."
