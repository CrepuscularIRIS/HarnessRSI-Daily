# Selection 032 — 论文雷达日班（RSI 仓）

- 日期：2026-12-08（America/New_York）
- 执行模型：glm-5.4[1m]（会话 agent-132，lead 派发；非 Opus 5.5，未独立探测后端，无图像输入）
- Run：research/scoring/runs/rsi-rolling-20261023-01/
- 上游 commit：c6ae483（12-07 patrol：ingest +10 → corpus 1970→1980，L1 inc-l1-31，L2 inc-l2-41 / inc-l2-42 写入 06756 / 06911 / 07857 三条 P3 / confirmed / to_l3）；其下 c4c2246、ba3e68c、bee8864（selection-031 池子评估）。本班起班时 git status 只有 AGENTS.md 的未提交改动与三个未跟踪失败稿目录；本班期间巡检并发写入的 inbox/ / corpus/ queue/ batches/ materials/ 一律未碰（本期起班后 git status 未见新的并发改动）。
- ready 基数：reel/ 目录 git 已跟踪实数 **89** = reel/README.md 表格行 89 = 根 README 头部 89（三处一致；`git ls-files reel | cut -d/ -f2 | sort -u` 得 90 含 README.md 本身；磁盘上另有未跟踪失败稿目录 2611.33519 / 2611.31475 / 2611.26910，不计）。发布后三处实数 **92**（git add 后 `git ls-files reel` 去掉 README.md 得 92、表格行 92、根 README "= 92 posters"）。
- 本期性质：**正常日班，3 候选 → 终选 3 → 发布 3**（三张各经一次重做通过程序化 QA；0 fail）。

## 候选池（3 篇，均为 12-07 L2 新进；L2 记录 P3 / confirmed / to_l3，批文件 mtime 12-07 在 7 天窗口内，reel/<pid>/ 起班时均不存在）

| pid | 题名 | 最新 L2 记录 | 批文件 mtime | 本地缓存 | corpus 版本 |
|---|---|---|---|---|---|
| 2612.06756 | CoEvo-RSI: A Recursive Self-Improvement Framework for Long-Horizon Model–Harness Co-Evolution | inc-l2-41.jsonl 第 4 行（supersedes inc-l1-31#2612.06756） | 2026-12-07 09:26 | 节选 24,549 字符（.txt）：摘要、§1、§2.1–2.5、§3.1–3.4（§3.4 末截断）、§4；无 .full.txt | v1（published = updated = 2026-12-04） |
| 2612.06911 | What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks | inc-l2-41.jsonl 第 5 行（supersedes inc-l1-31#2612.06911） | 2026-12-07 09:26 | 节选 25,153 字符：摘要、§1–§4.6（§4.6 末截断）、§6、Limitations、Ethics；无 .full.txt | v1（2026-12-04） |
| 2612.07857 | Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents | inc-l2-42.jsonl 第 3 行（supersedes inc-l1-31#2612.07857） | 2026-12-07 09:21 | 节选 27,268 字符：摘要、§1–§5.1（截断）、§7（截断）、§9（截断）；无 .full.txt | v1（2026-12-04；cs.CR，comment 记 30 页 21 表与代码链接——未访问） |

- L2 记录核对（三篇）：06756 P3 / confirmed / to_l3 / high，q1 measured_own、q2 challenges_barrier、q3 capability、q4 fits，F1/F2，主卡 couple_context_and_weight_updates + diagnose_self_improvement（L2 把 L1 的 amortize_improver_into_trained_policy 撤下，理由：GRPO 训的是任务模型，路由器与 evolver 固定）；06911 P3 / confirmed / to_l3，q1 measured_own、q2 new_bottleneck、q3 judgment、q4 fits，F1/F2，主卡 diagnose_self_improvement + attribute_and_patch_incumbent；07857 P3 / confirmed / to_l3，q1 measured_own、q2 challenges_barrier、q3 capability、q4 fits，F3/F4，主卡 index_experience_for_reuse + diagnose_self_improvement。三篇自 12-07 起无修订记录，corpus 仍记 v1。
- 当日池脚本实数 = 3，与 lead 一致。老积压 45 篇按 lead 口径默认不纳入（本席未逐篇对账，沿用 031 备注）。今日 Grok collect 新候选仍在巡检入库流程里，不在本班池内。
- 2611.33519 PRECEPT / 2611.31475 SpatialCraft / 2611.26910 AstronautBench：往期 QA fail、0 发布、失败稿在本地（未跟踪），本期不动、不提交。

## L2 核对与 correction

- 三篇逐篇通读节选缓存（python 整行读；均无 .full.txt，不联网补抓），并把 L2 两条 facts 与海报拟用的字符串逐个在缓存里程序化定位（空白不敏感、大小写回退）：
  - **06756**：34 / 34 命中。核对项：23.8→35.4 / 40.8 / 44.6（rounds 0 / 13 / 26 / 40）、M13 配 H26 / H40 → 34.6 / 33.0、M26 配 H40 → 39.6、M40 配 H0 34.2 → H40 44.6、失配缺口 5.2→13.6、HASE 同向差距更小、B0–B6 七条规则清单、B1 / B3 先升后降、B5 若干轮后下降、熵采样最强替代、五个种子 / 附录三个、Qwen3.5-35B-A3B 三职、提交门五项、四基准留出划分、SIA / Self-Harness 丢回早期增益、三个基准收于峰值、Table 1 的定性陈述。
  - **06911**：62 / 62 命中。核对项：19 项 / 七类、11 模型 / 五家族、形似工具 30% / 5.8–9.1pp / 24.3pp / 16.9pp / 40% / 0–11%、填空 94–100% / 10–14%、错误 vs 空白 17–73pp / 标签 ≤2.4pp、报告探针 72–99% vs 1–44%、"Are you sure?" 13.6pp vs 0.4pp、20–40% / 17–31 点 / 64.4→45.1%、单字段 7.6–15.2pp / 陈旧值 43–88% / not-found 12–36pp、重查规则 57–70%、放弃 39–75% / 16–25%、18 / 19、1,938 任务 / 12 of 14 SOPs、温度、重跑带 / TOST / BH / Holm / 置换 / V-envelope、哈希选故障 / 干净孪生 / 重放分叉、四基准、37% vs 1.0%、编码器 / 三核心模型 / oracle。
  - **07857**：73 项中 72 命中（余 1 项为重复检查片段，其完整句已命中）。核对项：1.7–3.2、59%–79%、3,672、过滤关掉增量回来、30% / 64%、两项注册研究 1,280 谱系、2–8 点、安全完成率持平或更好、策略键三要素、交集 / 先过滤再排序、诊所轨迹、困惑的代理人 / 环境权限、1.403→2.516 / 0.306→0.582、1.8 / 1.9 / 1.7 / 1.8 / 2.3 / 3.2、160 / 192、48 条历史 × 3 模型、59 / 74 / 79%、Rule 1–3、假设 1–4、"符合性检查非经验发现"、标签内不设界 / 目的为声明 / 完整记录在 prompt、四领域、4-bit 贪心 220 token、每代 6 任务 / 3 episode、第 2 / 4 / 6 代合并、11,520 条全部解析、U/C × G/P、C-G 空标签、同一库对照、随机选择对照、99 探针 / 27 键外、检测器定义、H1–H4、3 点裕度未达到、MIMIC-IV / PKDD'99 三中二、96 条补跑、准入前测试有残留、跟随过滤器不跟随库、键的粒度、CaMeL / FIDES / Progent、单作者盲标。
- **Correction 条目：0 条（C-032-N 无记录）**——未发现改变 q1 / q3 / q4 / 档位的实质错误。
- 阅读备注（不改档位、不改记录；Sol 日后修订时可顺带确认）：
  1. 06756：L2 sub/H32 Tactical 一项括注"（熵采样两处数字）"——当前缓存 §3.4 内所有读数（含熵采样两处、CoEvo 两处与后期优势两点）均为被剥离的数学元素（本期正则核对 §3.4 内只剩 B0–B6 标签与 "Terminal-Bench 2" 的 "2"），该括注不能从本缓存核对；不影响任何字段。
  2. 06756：L2 sub/H28 Tactical 写"Behavioral-Change 每状态只抽少量 rollout"——§2.3 的 rollout 数被剥离，"少量"是按 §3.1 "measurement rollouts per state 固定" 的读法，缓存里无数字。
  3. 06911：§4.6 末句 "leaving the error little to […]" 在缓存处截断，海报只写"余量很小"并注明截断。
- 缓存限制如实记录（非 L2 错误）：三篇的表格 / 图读数与附录都不在缓存。06756 的 Table 1 / Figure 3 读数全是数学元素，海报只能以 §3.2 的检查点读数为主图；06911 的 Table 2 逐格裁定不可见，海报只写裁定规则与正文数字；07857 的 same-library 对照幅度、"低 2–8 点"的正文数字被剥离（摘要给区间），海报只写方向并注明。

## 终选 3 篇（机制 / 覆盖面优先，非数值排名）

三篇都是 12-07 新进、L2 已确认、互不同轴，且各自在 ready 池里没有同轴的成品；本席逐篇做过"最强让位理由"的压力测试，结论是都站得住，不为凑数也没有凑数——三席各自独立成立。

**与现有 89 张 ready 的机制重复压力（逐篇）**：

| 候选 | 它的轴 | ready 池最近的张 | 区别（为什么不重复） |
|---|---|---|---|
| 2612.06756 CoEvo-RSI | 模型–harness **耦合环里的分配问题**：同一份证据该驱动哪个更新；全给双方会崩、固定规则会失配；失配有方向 | 2611.15268 Knowledge in the Harness（两层交叉）、2610.31401 HERD（harness 挑要学的再蒸进权重）、2612.06167 Gödel（分离编辑者 / 目标）、2611.40416 TAME、2611.39968 Measure Then Revise、2611.39595 六级量表、2612.04951 Economics of Program Search | 15268 / HERD 是单向或终态交叉，没有多轮耦合与分配；Gödel 的跨检查点做法同族，但读到的是"编辑者没变强"，这里读到的是"后期 harness 让早期模型退步、后期模型在早期 harness 下更好"的**单向失配**（5.2→13.6）。与 **TAME**（接受规则 = 容差 / 锚 / margin / 评估数据）不同轴：TAME 管"一次改动接不接受"，CoEvo 管"一条轨迹给哪个更新"。与 **Measure Then Revise / 六级量表**不同：那两张是 harness-only 演化（权重冻结），本文权重在训、harness 在改。与 **Economics of Program Search** 表面都叫"分配"，但那边分的是**算力预算**（提案模型 / 搜索方法 / 尝试次数，结论"模型优先"），这边分的是**证据**（轨迹），rollout 上限两边都固定 |
| 2612.06911 HSA | **一个 TSR 本身藏了什么**：逐设置 × 逐模型对重跑带裁定；四个行为维度 + 观察条件金标；效应因模型而异 | 2612.00693 榜单审计（027）、2612.02442 Freehand、2610.37255 Your Policy Is Secretly a Harness、2611.20655 MetaAct、2611.29807 盲于所能修 | lead 点名的三张审计轴不同：**027** 问"某 harness 对某模型更有利"的差中之差在榜单上有没有干净的 2×2 方格——答一个都没有，是**比较设计**的审计；**Freehand** 问 harness 预设（方法规定 / 工具套件 / 阈值）是不是前沿模型的牢笼——同回路拆掉再加回，是**约束**的审计；**HSA** 问一个成功率**度量**藏了什么——"对但没数据"的幸运成功（按 agent 所见重算金标）、空结果 vs 显式错误的写回决定重查（17–73pp）、效应 18/19 因模型而异，都是前两张没有的。与 MetaAct"知道 ≠ 做到"同向，这里量到 72–99% 说缺数据、1–44% 照此行动 |
| 2612.07857 Ambient Authority | 学到的工件是**环境权限**：良性学习自己漂向别的授权上下文；修复在选择器的结构作用域（标签交集 + 先过滤再排序），不在奖励或内容审计 | 2610.39122 Appreciation Teaches Unauthorized Execution、2611.10439 Who Remembers What?、2611.18883 冻结条款保住文本不保行为、2601.05504 记忆投毒防御、2610.38392 Masked Erosion | 39122 也要注入触发、修法是奖励塑形（只奖励"没被要求就不做"）；本篇**没有任何攻击者**，修法是结构强制。10439 问记忆归谁（用户轴 × 代理轴）；本篇问学到的行为**可以在哪里起作用**。18883 说文本不变 ≠ 行为安全；本篇给出"控制用在哪里"这一结构层。时间定位（第 2 代首次 consolidate 已出现 59–79%）与"冻结库 × 过滤开关"的同库对照都是新的 |

**各自最强的让位理由与本席的权衡**：
- 06756：头条 SOTA 读数在缓存被剥离、没有同循环仅权重臂、judge = 执行器 = evolver。权衡：分配问题在 ready 池是空白，§3.2 的检查点矩阵是有完整对照条件且带数字的结果，7 条规则的受控比较是真实设计（数值不在缓存就只写定性）；海报以"为什么必须看对方"为主图、不以 SOTA 为主张。入选。
- 06911：审计类在 ready 池已多（027 / Freehand / 分辨率假说 / Gödel / AskALCF …）、主基准单一、剂量刻意加重。权衡：SELECTION.md 明文"审计论文不因类型被排除"；"幸运成功"与"写回格式决定重查"是池里没有的度量，数字充足，修复对得上故障可直接搬用。入选。
- 07857：F4 安全 / 隐私向，容易读成"不是 RSI"。权衡：被改的是 harness 选择器（非权重组件），改动留存并按构造生效，L2 以 index_experience_for_reuse + diagnose_self_improvement 建卡，与 39122 同属"良性自演化的副作用"；结构修复是池里没有的轴。入选。

## 落选 0 篇

池内无落选。未纳入本期的：老积压 45 篇（默认不纳入，无新理由）；QA fail 三篇（按 lead 指示留给用户决定）。

## Reel 制作与 QA（3 入选 / 3 发布 / 0 fail）

| pid | 版式 | 渲染迭代 | QA 状态 |
|---|---|---|---|
| 2612.06756 | 1800×1320 左深藏青通栏（604px）两车道循环 + 分配器 + 两个信号 ｜ 右浅纸面 4×4 跨检查点热格 + 失配缺口条 · 三卡 · 七条规则阶梯（折线示意）+ 读数卡 · 边界 / 对本仓读者 | v1 判 fail（SVG 越出 viewBox 8 + 度量盒相交 1 + 条形压字）→ 一次重做内 4 次渲染通过 | PASS（程序化实检；pending_visual_qa） |
| 2612.06911 | 1500×1680 淡赭纸面竖版 裁定门流程（两方框 → Effect / Equivalent / Inconclusive）+ 配对设计 · TSR 分解条（64.4 : 45.1 成比例，斜线幸运段 20–40%）+ 观察条件金标 · 四行为四栏 · 修复对得上故障 2×2 · SOP-Bench 之外四格 · 边界 / 对本仓读者 | v1 判 fail（裁定格行距 14 < em 盒 3 处 + 右栏越出 viewBox 1 + 长注越线压字 3 + h1 高亮片段交叠 1）→ 一次重做内 3 次渲染通过（中途补一排 §4.6、画布 1780→1680）；提交前事实措辞修正（19 项改动的类别表在 Table 1、不在缓存）再渲染 1 次 | PASS（程序化实检；pending_visual_qa） |
| 2612.07857 | 1800×1300 深紫底横版 诊所轨迹五格 ｜ 三条规则标签流 · 六模型比值条（浅段 1.0 + 深段超出，成比例）+ 第一项注册研究 · 代际时间线（第 2 代三根份额条成比例，第 1 / 3–5 代占位）· 四组对照 2×2 ｜ 代价与边界 · 对本仓读者 | v1 判 fail（⑤ 面板压缩 354 > 323 + 规则末行越出 viewBox + 长注越线 + 代际标签相交）→ 一次重做内 7 次渲染通过（第 4 / 5 次渲染是像素实检查出的本席作图错误：比值条不等比、代际条叠放不成比，已如实记入 QA.md）；提交前事实修正（合成领域数"六个"→原文"四个"）再渲染 1 次 | PASS（程序化实检；pending_visual_qa） |

- 渲染链沿用仓库既有工具链（poster.html → make_font.py 子集 Noto Sans CJK SC → Playwright chromium_headless_shell-1248 → render_poster.js → poster.png / poster.pdf），不加载外部字体。三张均通过：qa-geo 溢出 0 / 叶文本裁切 0 / 面板压缩 0 / DOM 文字重叠 0 / SVG 度量盒与墨迹盒相交 0 / 线穿墨迹 0 / 缺字 0 / 空带 0 / PDF 单页且尺寸 = 画布 / 中文文本层可读 / DOM 对比度最低 4.5 / 4.82 / 5.91 / SVG 文本像素实检全部有墨迹。本期新增三个审计脚本：qa_split.py（分栏版式：左右分区量边距与行间一致性）、qa_bands.py（文本落在着色方框上时的逐行一致性空带）、两份 qa_bars.py（条形长度 / 高度按期望成比例、箭头像素）。细节见各 reel/<pid>/QA.md。
- 版式查重：与 029（冷白灰蓝横版谱系分叉 + 编辑者交换交叉点阵；暖米纸竖版双谱系括线 + 嵌套包络 + 等价带区间图）、030（深墨绿横版七行分段条 + 两列斜线交叉）、031（无发布）均不同；本期三张之间在方向（横 / 竖 / 横）、底色（分栏 / 淡赭 / 深紫）、主图类型（热格矩阵 / TSR 分解条 / 叙事链 + 比值条）上都不同。
- 人工目验：本席无图像输入，三张均标 pending_visual_qa。

## 账目

- 候选 3 → 入选 3 → 发布 3，fail 0，退回修订 0。
- Correction：0 条（另有 3 条阅读备注与 1 段缓存限制记录，见"L2 核对与 correction"）。
- ready：89 → **92**。reel/README.md 头部总数 89→92、表格 +3 行（按新到旧插在表首）、版式句与 selection 链接各补一段；根 README.md 头部 "= 89 posters" → "= 92 posters"、两处 89 篇 → 92 篇、英文刊头 Eighty-nine → Ninety-two、selection 31 / 32 链接。写新值前先核对三处实数（git 已跟踪目录 89 = 表格行 89 = 根 README 89），git add 后再核对（92 = 92 = 92）。
- 本期产出与提交：reel/2612.06756/、reel/2612.06911/、reel/2612.07857/（各含 poster.html / poster.pdf / poster.png / SOURCE.md / QA.md / assets/；assets/render-check.json 被 .gitignore 的 *.json 规则忽略，与往期一致，仅留本地）、reel/README.md、README.md、本文件。单条 commit。
- 未触碰：batches/（含 inc-l2-41 / 42）、l1_inputs.jsonl、l2-queue*、research/corpus.jsonl / hf_meta.jsonl、research/queue/、materials/、inbox/、AGENTS.md 未提交改动、research/fulltext/（本地缓存，git 忽略）、reel/2611.33519/、reel/2611.31475/、reel/2611.26910/。不 pull / push / rebase / stash；不派生 Subagent；不运行论文代码（07857 的 GitHub 链接未访问）；不联网。

## 下期备选

1. 2611.39847 演化环失败模式——031 建议 park，回池触发 = 本地出现 .full.txt（由 Sol 落笔；本席未改批文件）。
2. 2611.35455 FINDER——031 建议 park，回池触发 = v2+ 且带多种子 / 第二基准 / 三要素逐项消融。
3. 2612.06334（P3 / pending_material / to_l2，选择集 = 报告集，Appendix A.2 未缓存）——补齐材料后由 Sol 单篇 L2；若转 confirmed/to_l3 进池。
4. 2612.06387 UPO（P2 / pending_experiment / park）、2612.07398 SkillRSI / 2612.07455（P2 / incremental / park）——按 park 处理。
5. 2611.33519 PRECEPT / 2611.31475 SpatialCraft / 2611.26910 AstronautBench——往期 QA fail，仍留给用户决定是否重做。
6. 老积压 45 篇——默认不纳入；如需纳入须在下期 selection 写明理由。
7. 今日（12-08）Grok collect 新候选——待巡检入库与 L1 / L2；下期池若非空主要来自这里。
8. 030 遗留：2612.04951 的 B 类范围裁定仍待 lead 复核（沿用 031 第 3 条）。

## 请 lead 复核的三件事

1. **三张的 pending_visual_qa**：本席无图像输入，请用 PNG 快速目验三张（尤其 06756 的左通栏 + 右热格、07857 的深紫底对比度）。
2. **06756 的收录口径**：边界型（harness 自改是承载部分、权重侧是标准 GRPO）按 L2 的边界型判定收录；若 lead 采用"被演化对象须参与 agent 任务决策回路"的严格口径，本篇仍满足（harness 决定模型观察什么、动作如何执行）。
3. **06756 L2 括注**："（熵采样两处数字）"在当前缓存不可核对，是否请 Sol 顺手修订该括注（不改档位）。
