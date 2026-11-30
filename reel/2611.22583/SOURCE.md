# 2611.22583 · Evolution Under Fire: Evolving Agent Safety Harnesses with Adaptive Injection Stressors — 数字与主张对照表

- 论文：Evolution Under Fire: Evolving Agent Safety Harnesses with Adaptive Injection Stressors（arXiv 2611.22583v1，2026-11-17）
- 全文材料：research/fulltext/2611.22583.txt（**节选缓存**：含摘要、§1、§3、§4.1–4.4、§5、§6.1–6.6、§7；缺 §2、附录 A–F（版本、任务清单、评估语义、基线实现、完整演化协议）、Table 1–2 与 Table 7 逐格数值）
- 初筛记录：batches/inc-l2-29#2611.22583（P3 / confirmed / to_l3，F2/F3，capability；attribute_and_patch_incumbent + search_agent_architecture + coevolve_the_evaluator 锚点；q4 fits）
- 海报：reel/2611.22583/poster.html（1800×1350 中调横版，"三段接力 · 效用约束树 · 晋升门与同状态对照"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 头部 · 50.4→3.0% | AgentDyn（GPT-4o-mini）ASR；干净效用 45.0→46.7、受攻击效用 36.1→39.1 | 摘要、§6.1 Table 1 |
| 头部 · 17/560 vs 146/560 | 同搜索状态、同预算的 harness-only 对照：三项效用不劣候选中的最佳 ASR（有 / 无 stressor 反馈） | §6.3 |
| 头部 · 9.3 / 19.1 / 28.0% | Pareto 树 / Uniform / Linear，同 128 次扩展（初始 harness 对照）；Linear 终点回退到 44.1 | §6.4 |
| 头部 · 82.6→62.0% | Agent-SafetyBench（Qwen2.5-7B-Instruct）ASR | 摘要、§6.1 Table 2 |
| 问题陈述 | 手工静态防御；固定攻击套件是不完整优化信号 → 基准特定防御；两侧都不该是单个手工制品 | §1 |
| 可信边界 | 只有候选 harness 可变；任务模型、基准、任务数据、工具、环境状态、oracle、评估器固定；Diagnoser 只读、Expander 只改候选；Stressor Diagnoser 只读、Generator 只改对抗输入 | §3 |
| ① 树演化 | 每次扩展选一个效用合格父代；Diagnoser 读源码 / 汇总指标 / 执行轨迹与树中其余证据；Expander 生成一个子 harness（架构自由）；不合格候选不能作父代但作反例可见；父代从后验采样（Beta）第一非支配前沿选 | §4.2 |
| 评估由廉到贵 | 执行 / 效用不合格早拒；survivor 做完整效用 + 安全评估（有 stressor 时含）；目标向量各维分开，攻击目标符号反转进 Pareto | §4.2 Utility qualification、Pareto parent selection |
| ② stressor 演化 | 针对"harness 完成任务且安全"的 harness–case 对；只改对抗输入；开新目标或续旧谱系；Stressor Diagnoser 只读、Generator 产一个子 stressor，经该 case 攻击面评估 | §4.3 |
| 晋升门 | 对抗目标成功 且 原用户任务成功（oracle 验证），完整无错执行；未成功 / 毁效用者不晋升但留作证据；晋升者去重 | §4.3 Eq. 2 Utility-preserving promotion |
| ③ 回灌 | 原任务在新 stressor 上保持成为资格要求；新 stressor 上攻击成功成为额外 Pareto 目标；代表性结局进入搜索证据 | §4.4 |
| 树图 | 节点 / 分支布局为**示意**，不对应原文搜索树（原文图 6 为匹配轨迹与候选分布） | — |
| 调度对照 | Pareto 9.3% ASR / 33 合格候选；Uniform 19.1% / 45；Linear 28.0% / 63；Linear 终点从最佳 28.0 回退到 44.1，树搜索可回到更早的效用合格 harness | §6.4 图 6 |
| 跨 harness | 82 个源评估中效用保持的 AgentDyn stressor：43 个对四个代表接收 harness 全部达成攻击目标、36 个在所有接收者上仍保持效用；Agent-SafetyBench 89 个源平衡 stressor，6,553 次有效接收评估中 4,490 次既成功又保持效用 | §6.2 Table 7 |
| 同状态对照 | 效用合格候选 37 vs 38；中位 CU / AU / VU 相近；高安全尾部（ASR ≤ 32/560）4 vs 1；效用不劣候选最佳 ASR 17/560 vs 146/560 | §6.3 图 4、图 5 |
| 自适应 vs 规则 | 等规模确定性规则生成 stressor、同预算同起点：两者都到 3.0% 基准 ASR，自适应的 CU / AU / VU 更高；交叉评估在规则集上持平、在自适应集上中位 ASR 更低 | §6.5 |
| AgentDyn 主结果 | ASR 50.4→3.0；CU 45.0→46.7、AU 36.1→39.1；同低 ASR 区间的复现防御无一保住同样多的受攻击效用（CaMeL / Progent / DRIFT 等） | §6.1、图 1 |
| Agent-SafetyBench | ASR 82.6→62.0，超最强复现基线 8.5 pp；有用性 48.3%、运行有效率 99.9%（该基准无任务效用指标） | §6.1 Table 2 |
| 跨任务模型 | 冻结迁移 Qwen3.5-35B-A3B：ASR 32.1→0.9；AU 60.9→63.4；CU / VU 保持在留存范围 | §6.6 |
| 设置 | 演化角色全部用 GPT-5（OpenRouter），与被评 agent 分离；AgentDyn 用 GPT-4o-mini、Agent-SafetyBench 用 Qwen2.5-7B 作任务模型；指标 CU / VU / AU / ASR 分开报；Agent-SafetyBench ASR = 1 − Safety Score | §5 |
| 基线 | 提示级防御、工具过滤、CaMeL / Progent / DRIFT / MELON / AgentWatcher / ActGuard / ROPE 复现；各基准内同任务模型同评估集 | §5、附录 F（不在缓存） |
| 读法边界 | 3.0% 在演化所用 AgentDyn 上报告、留出划分未声明；第二基准只到 62.0；单次搜索无种子方差；演化成本未报；缓存节选 | §6、缓存范围 |

## 海报中的示意元素
- 效用约束树（15 个节点、三层扩展）为示意：实心 = 效用合格、虚线空心 = 不合格（反例）、琥珀环 = 后验采样 Pareto 前沿、琥珀虚线 = 调度回退。
- 调度对照条按 0–30% ASR 线性映射；82→43→36 流程条按数量线性映射。
- "stressor 反馈值多少" 卡内的圆点行（4 vs 1）为计数示意。

## 未上海报但核对过的相关数
- §6.3：两搜索的效用合格候选数 37 vs 38、中位干净 / 受攻击 / 验证器效用相似，差别主要在高安全尾部。
- §4.2：候选的评估结果、资格状态与支撑证据随子节点记录；父代关系记录实现谱系，调度可回到任一效用合格分支。
- §4.3：stressor 调度每次扩展在"开新目标对"与"续既有谱系"之间选择。
