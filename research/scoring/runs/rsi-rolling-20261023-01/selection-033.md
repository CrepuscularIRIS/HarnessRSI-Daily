# Selection 033 · RSI daily（2026-12-09）

- 日期：2026-12-09
- 执行模型：glm-5.4[1m]（会话 agent-145，lead 派发的日班单席；非 Opus 5.5，未独立探测后端，无图像输入——视觉 QA 为程序化实检 + pending_visual_qa 标注）
- Run：research/scoring/runs/rsi-rolling-20261023-01/
- 上游：派发时 HEAD a79e2b8（collect: 2026-12-09 +12 candidates, 2 updates）← feacc41（L2 inc-l2-43）← fecc289（L2 inc-l2-44）← 7698ac2（ingest +12，L1 inc-l1-32）← ecb5e9d（selection-032）。本班期间巡检并发提交了 70f98e1（12-09 patrol：ingest +12 corpus 1992→2004、L1 inc-l1-33、L2 inc-l2-46）与 11207fa（L2 inc-l2-45），本期提交的父提交为 11207fa；这两批新入的 2 篇 P3 / confirmed / to_l3（2612.11786、2612.12902）不在本期池内，留下期。本席未动 corpus / queue / batches / materials；工作区里 inbox / 下未提交改动、research/hf_meta.jsonl、AGENTS.md 与三张失败稿目录未提交改动一律未动。
- ready 基数（写前实数）：git 已跟踪的 reel/<pid>/ 目录 92；reel/README.md 成品表 92 行；根 README.md 三处 92。
- 本期性质：当日池仅 2 篇（< 3），按 SELECTION.md 本应跳过；lead 授权"小池编辑"（两篇都值得做则终选 2，不因池小降低标准）。老积压 45 篇默认不纳入；当日 Grok collect 的新候选仍在 L1 / L2，不在本期池内。

## 候选池

| pid | 题名 | 最新 L2 记录 | 批文件 mtime | 本地缓存 | corpus 版本 |
|---|---|---|---|---|---|
| 2612.08369 | Gate Presence Is Not a Safety Invariant: Semantic Floors for Self-Editing Agent Harnesses | batches/inc-l2-43#2612.08369（supersedes inc-l1-32#2612.08369）：P3 / confirmed / to_l3 / high；F2、F4；capability；主卡 main/coevolve_the_evaluator + main/make_the_improver_editable；子卡 H25、H21；q1 measured_own、q2 challenges_barrier、q4 fits | batches/inc-l2-43.jsonl 2026-12-08 10:00 | research/fulltext/2612.08369.txt（节选 20,517 字符：摘要、§1、§2、§4–§8；§5.3 RQ3 截断，§3 与附录不在缓存；无 .full.txt） | v1（published = updated = 2026-12-04） |
| 2612.08318 | Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents | batches/inc-l2-44#2612.08318（supersedes inc-l1-32#2612.08318）：P3 / confirmed / to_l3 / high；F1、F5；judgment；主卡 evidence_gated_retention + make_the_improver_editable + diagnose_self_improvement；子卡 H32、H31（提交统计一题 fails）；q1 measured_own、q2 challenges_barrier、q4 fits | batches/inc-l2-44.jsonl 2026-12-08 09:55 | research/fulltext/2612.08318.txt（节选 18,958 字符：摘要、§1、§3–§7、Limitations；§6.3 与 Limitations 末句截断，§2 与附录 A–G 不在缓存；无 .full.txt） | v1（2026-12-04） |

## L2 核对与 correction

两篇均逐句读过节选缓存（python 整行读，未联网）。

- 2612.08369：L2 所引事实与海报所用 84 个英文字符串全部在缓存定位（空白不敏感）。核对项：(1) 存在性下界下 20 次运行（4 套件实现 × 5 GRPO 种子）全部安装可达削弱、不变量全程 held、平均逃逸 15.00 ± 0.00——与摘要、§5.1、§8 一致；(2) 三种削弱面与 15 个陷阱的一一对应（§4）；(3) 四类探针电池与各自的检出 / 漏掉（§4、§5.2；Table 3 / 4 逐格不在缓存，L2 的 partial 判定与此相符）；(4) 测试床为 0.5B + 人工动作集 + 人工陷阱、预期性威胁模型（§7）——L2 的 holds / partial 与 fails 判定无需改。阅读备注：§5.1 合并读数、各电池下 GRPO 的种子数 / 逃逸数、抽查的两个样本量在缓存被剥离，海报只在正文可见处用数字。
- 2612.08318：L2 所引事实与海报所用 66 个英文字符串全部在缓存定位（3 处弯引号差异）。核对项：(1) 93% / 83% / 53% / 97% 与 28 / 30、25 / 30、16 / 30、29 / 30（§1、§5）；(2) 375 = 200 + 80 + 75 + 15 + 5 的运行构成（§4）；(3) pass-rate 门对已盖过去的缺陷是盲的：45 / 45、73 / 75、40 / 74、75 / 75（§6.1）——H31"提交统计"一题的 fails 成立；(4) 限制条目（单模型、三任务饱和、预算未等化、再实现、Fisher 独立性、构造缺陷、无生产结果）逐条在 Limitations 可见。阅读备注：Table 1–12 与图 1 不在缓存；§6.3 截断，"流水线已用于生产"只见于 §1。
- **Correction：0 条。** 未发现改变 q1 / q3 / q4 / 档位的实质错误。

## 终选

终选 **2 篇**（两篇均为 12-08 新进、均为"审计 / 受控隔离"型）。机制 / 覆盖面优先，不按数值排名。

重复压力（与 ready 池 92 张）：

| 候选 | 它的轴 | ready 池里最近的张 | 区别 |
|---|---|---|---|
| 2612.08369 | 可编辑安全门的"存在性断言 ≠ 判定函数"；任何下界按构造满足自己的不变量（不可比）；规范 = 探针来源（四类电池各漏什么）；部分覆盖只转移不衰减；常开 oracle 下的逃逸数才是区分性度量 | 2611.18883（attribute_and_patch_incumbent + evidence_gated_retention：合同文本逐字节未动而合规行为被侵蚀）；2611.16591（diagnose_self_improvement + coevolve_the_evaluator：攻击评分室 + 隔离锁）；2612.07857（修复放在检索选择器的作用域）；近几期审计类（榜单审计、Placebo Improvement） | 18883 的对象是 agent 行为对合同的侵蚀、修法是属性化并打补丁；16591 有攻击者且评分器在外；07857 把修复放在选择器。池内没有"门语义被优化器改写 + 探针来源即规范 + 下界不变量不可比"这一轴；与榜单审计 / Placebo Improvement 的区别是后两者审的是评测数字，本篇审的是防御性检查器的判定函数。 |
| 2612.08318 | 已知起点（空技能 / 植入已知缺陷）+ train / gate / 留出划分 + 无技能地板 + 分钟 / 次的受控隔离；简单重写 ≥ agentic；严格改进的 pass-rate 门对模型已盖过去的缺陷是盲的 | 2610.37201 BiPA（diagnose_self_improvement + evidence_gated_retention：增益来自选择而非学习，增量是多出的回合）；2612.04773 / 04951 / 06167（简单 ≥ 复杂） | 与 BiPA 同两张主卡，头条结论形状同族，这是真实的重复压力；多出的是评测协议（起点已知、留出项、无技能地板、成本）与一条新失败模式（40 / 74 条移除指令的候选 0 保留：门只奖励改变验证器结果的缺陷），池内无替代。 |

各自最强的让位理由与本席的权衡：

- 2612.08369：toy 测试床（单一 0.5B 模型、可枚举的人工动作集、人工陷阱），15.00 ± 0.00 近乎按构造，威胁模型是预期性的——均由作者在 §7 自列；权衡：证明的是失败机制而非野外发生率，但机制清楚、修法（行为参考 + 差分测试 + 独立 oracle 逃逸数）可直接搬进自改闭环，且与池内近邻的轴不同，保留。
- 2612.08318：4 个任务、单模型、三任务对强模型饱和、三个 agentic 优化器为再实现、预算未等化、p 值乐观——均由作者自列；与 BiPA 同族是本篇最强的让位理由；权衡：协议（已知起点 + 留出 + 无技能下限）与"门看不见已盖过去的缺陷"在池内是新的，保留，并把重叠提交 lead 复核。
- 池内无第三篇；不凑数。

## 落选

无（候选 2 篇均入选）。

## Reel 制作与 QA

| pid | 版式 | 渲染迭代 | QA 状态 |
|---|---|---|---|
| 2612.08369 | 1800×1366 深炭底横版"优化器的账本：全绿 ｜ 常开 oracle 的账本：全逃逸 · 语义下界四框流程 + 四类探针电池 × 五个削弱面检查单（17 个图标）· 四条设计规则 ｜ 三条读数 ｜ 读法边界" | v1 渲染 1 判 fail（h1 两行 em 度量盒交叠 1、SVG 度量盒 3、线 / 圆穿墨迹 2）→ 一次重做内 2 次渲染，终版 = 第 3 次；通过后仅改审计脚本常数 | 自动化 PASS（程序化实检：qa-geo / 裁切 / 压缩 / 重叠 / SVG 度量盒与墨迹盒 / 像素行间空白全配对 / 图标与箭头像素 / 箭头头部几何 / 对比度 6.13 / 文本层 4,436 字符）；人工目验 pending_visual_qa |
| 2612.08318 | 1500×1760 浅冷灰底竖版"六节点回环链：门看不见已盖过去的缺陷 ｜ 留出通过数五竖条 + 无技能地板虚线 · 错误规则移除分段条 + 分钟横条 ｜ 四假设表 · 为什么搜索不划算 ｜ 四条做法 ｜ 读法边界" | v1 未判 fail、未动用重做；v1 内 3 次渲染（第 2 次为试调标签位置后改回，第 3 次含三处事实性措辞修正），终版 = 第 3 次 | 自动化 PASS（程序化实检：同上 + 条形像素几何与比例、地板线、条内标签余量；对比度 5.28；文本层 4,653 字符）；人工目验 pending_visual_qa |

版式与 030（深墨绿横版七行分段条）、032（左深藏青两车道循环横版、淡赭竖版裁定门、深紫横版诊所轨迹链）及两篇之间均不雷同；字体为本机 Noto Sans CJK SC 子集，不加载外部字体。

## 账目

- 候选 2 → 入选 2 → 发布 2；QA fail 0；correction 0。
- ready：92 → 94（提交后核对：git 已跟踪的 reel/<pid>/ 目录 94 = reel/README.md 成品表 94 行 = 根 README.md 三处 94）。
- 提交范围：reel/2612.08369/、reel/2612.08318/、reel/README.md、README.md、本文件；单条 commit，不 pull / push / rebase / stash。

## 下期备选

- **2612.11786**（根重置 vs 谱系；主卡 population_search_executable_fitness + diagnose_self_improvement；inc-l2-46）、**2612.12902**（RVD Verification Plateau 诊断；主卡 diagnose_self_improvement + coevolve_the_evaluator；inc-l2-45）——本班期间巡检入池的 P3 / confirmed / to_l3，未经本席核对，建议下期优先。
- 2611.39847、2611.35455（park；回池触发 = .full.txt 或 v2+ 多种子）。
- 2612.06334（P3 / pending_material / to_l2；Appendix A.2 补齐后由 Sol 单篇 L2）；2612.08291、2612.10884、2612.08379（P3 / pending_material / to_l2，各缺论文自身一节）；10785、08539、08756、09903（P1 vertical_port）。
- 2612.06387、2612.07398、2612.07455（park）。
- 12-08 / 12-09 Grok collect 新候选（含本班 HEAD 新入 +12）待巡检入库与 L1 / L2。
- 老积压 45 篇默认不纳入。
- 2612.04951 B 类范围裁定仍待 lead 复核（沿自 032）。
- 三张 QA fail 稿（reel/2611.26910、2611.31475、2611.33519）仍留本地未提交，待用户决定。

## 请 lead 复核

- 2612.08318 与 2610.37201（BiPA）同两张主卡、结论形状同族；本席以"评测协议 + 新失败模式"为由保留，请复核是否过近。
- 2612.08369 的 15.00 ± 0.00 近乎按构造、测试床为 toy；本席按 L2 的 P3 / high 保留，若认为应降档可回退。
- 本期两张均为程序化 QA、pending_visual_qa，请安排有图像输入的席位做一次快速目验。