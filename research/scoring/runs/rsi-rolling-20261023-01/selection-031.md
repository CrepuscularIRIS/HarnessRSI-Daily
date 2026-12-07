# Selection 031 — 论文雷达日班（RSI 仓）

- 日期：2026-12-07（America/New_York）
- 执行模型：glm-5.4[1m]（会话 agent-119，lead 派发；非 Opus 5.5，未独立探测后端，无图像输入）
- Run：research/scoring/runs/rsi-rolling-20261023-01/
- 上游 commit：6de4625（collect: 2026-12-07，+10 candidates / 1 update，只写 inbox/）；其下 142d225（04951 阅读备注修订）、77113dd（selection-030 reel commit，ready 88→89）。今天的 10 篇新候选起班时（08:44）尚未入库；本班期间巡检并发写入 research/queue/2026-12-07-1345.txt（10 行）、corpus.jsonl（1970→1980）、inc-l1-31-inputs.tsv 与 materials/，均未提交，本席未碰。
- ready 基数：reel/ 目录 git 已跟踪实数 **89** = reel/README.md 表格行 89 = 根 README 头部 89（三处一致；`git ls-files reel | cut -d/ -f2 | sort -u` 得 90 含 README.md 本身；磁盘上另有未跟踪失败稿目录 2611.33519 / 2611.31475 / 2611.26910，reel/ 子目录共 92，不计）
- 本期性质：**池子评估，0 制作 / 0 发布**。当日池只有 2 篇（< 3），按日班规则本应跳过；lead 派发只为出一份 selection 文件，回答两件事：(一) 两篇是否改 park 并记回池触发条件；(二) 没有新 L2 时下期是否 0 发布。本席逐句复核后**没有找到"现有缓存下已值得制作"的新理由**（权衡见"终选"一节），维持不制作、不发布。

## 候选池（2 篇，均为多期备选；L2 记录 P3 / confirmed / to_l3，批文件 mtime 12-01 在 7 天窗口内，reel/<pid>/ 均不存在）

| pid | 题名 | 最新 L2 记录 | 批文件 mtime | 点池时年龄（08:48） | 本地缓存 | corpus 版本 |
|---|---|---|---|---|---|---|
| 2611.35455 | FINDER: Studying and Repairing What Test-Time Learning Changes in Deep-Research Agents | inc-l2-33.jsonl 第 2 行（supersedes inc-l1-27） | 2026-12-01 09:27 | 5.97 天 | 节选 25,652 字符（.txt），无 .full.txt | v1（published = updated = 2026-11-26） |
| 2611.39847 | Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop | inc-l2-34.jsonl 第 4 行（supersedes inc-l1-27） | 2026-12-01 09:21 | 5.98 天 | 节选 16,771 字符，在 §4 标题处截断，无 .full.txt | v1（published = updated = 2026-11-29；comment 记 52 页） |

- 当日池脚本实数 = 2，与 lead 一致。
- L2 记录核对：两篇最新一条均 P3 / confirmed / to_l3 / priority=high，q4 fits，q1 measured_own，q2 challenges_barrier，q3 judgment；族：35455 F1/F2（主卡 diagnose_self_improvement、abstract_experience_into_guidance；子卡 H32、H00），39847 F2/F5（主卡 evidence_gated_retention、diagnose_self_improvement；子卡 H32、H31）。两篇自 12-01 起无修订记录。
- 与 030 相比没有状态变化：L2 记录未改、缓存未改（mtime 12-01 09:02）、无 .full.txt、corpus 仍记 v1（08:54 复查）。今日 collect（窗口至 2026-12-07T13:35Z）对在库 replacement 的比对只命中 2610.17718，未报这两篇的新版本。35455 的 corpus comment 记 "Accepted to WSDM 2027"，按 PROBLEM_CORE 不因 venue 调整任何字段，不构成回池理由。
- 今天 Grok collect 的 10 篇新候选（6de4625，inbox/2026-12-07-0935.jsonl）还在巡检入库流程里，未进 L2，不在本班池内；本席只见过题名清单，未读摘要、未做判断。
- 2611.33519 PRECEPT / 2611.31475 SpatialCraft / 2611.26910 AstronautBench：往期 QA fail、0 发布、失败稿在本地（未跟踪）；三篇最新 L2 记录仍是 P3 / confirmed / to_l3（inc-l2-31 / inc-l2-27，mtime 11-28）。按 lead 指示本期不自动重做，留用户决定。
- 老积压：沿用 lead 口径 45 篇（029 的 31 + 11-28 批 14），默认不纳入。备注：本席脚本按"最新记录 P3/P2·confirmed·to_l3、批文件 mtime 满 7 天、reel/<pid>/ 目录不存在"点得 43，与 45 差 2，未逐篇对账；不影响本期结论（两种口径都不纳入）。

## L2 核对与 correction

- 两篇逐篇通读节选缓存（python 整行读；均无 .full.txt，不联网补抓），并把 L2 记录引用的数字与原句逐个在缓存里程序化定位：
  - 35455：可见摘要、§1（末句截断）、§3–§7、Limitations；§2 与附录不在缓存。41 个字符串命中 41（一处仅大小写不同，原文为 "The rollout agent observes…"）。核对项：311/630 与 PC 89 合计 86%、26.3%→27.9% / 31.4%、SR 49.4%→50.5% / 45.1%、PC 14.1%→12.5% / 13.5%、GPT-OSS SR 245→219 与 EG 122→147、DeepSeek PC 96→46 / 32、SR 189→197 / 201、EG 7→37 / 33、61/124=49.2%、19/42=45.2%、SR 311→318 / 284、67.7%、100 题适应 / 630 题留出、50 次搜索 / 50 轮、26.4%→45.6%、两基线在 Qwen3.5-9B 上降准确率、去任一阶段均降且均高于 Vanilla、任一族恶化不超 2 点、140/19 对 67/57、70/38，85/26 对 61/46、63/49，73/35 对 57/40、62/50，119/140、70/85、58/73，11–19 条对 116–319 / 31–53，单一 LLM 标注者、监督适应、grounding 非认证、每配置单次运行、分析覆盖 3/4 骨干、阶段消融保留骨架、+3.7~19.2 点。
  - 39847：缓存仍在 §4 标题处截断（Mode II / III 与 §6 扩展只有摘要转述）。26 个正向字符串全部命中，另以 "## 5 " 与 "## 6 " 不存在作为截断的阴性对照。核对项：约 3% / 约 10% 翻转、0.4% / 7.5% / 7.8%、三分之一失败翻正而净分 <4pp、50–96% 接受步次、同 root 四次重跑、SD 2.0pp、GEPA 留出增益变号、open ARC 停在 root、EvolveMem 重建记忆翻 17%、34%(40/117) / 26%(35/136) / 40%(10/25)、LoCoMo 另有 31% 重放翻正 / 34% gold 仍错、Mem-Gallery 21% / 38% / 15%、EvolveMem 与 ARC 全量演化 / MemPro 与 GEPA 10% 演化 / LongMemEval 100 + 400、每版本只评一次按净分接受、修订与真正修改的 parent 配对、+3–5 点、三机制名称。
- **Correction 条目：0 条（C-031-N 无记录）**——未发现改变 q1 / q3 / q4 / 档位的实质错误。
- 阅读备注（不改档位、不改记录；Sol 落笔 park 修订时可顺带确认）：
  1. 35455：Vanilla ReAct 在 Qwen3.6-35B-A3B 上的判定准确率，§3 Finding 2 写 26.3%，§5.1 写 26.4%；摘要的"+19.2 点"对应 26.4→45.6。L2 在不同字段各照原文引用，无错；日后若制作，两个基线需加脚注。
  2. 35455：§5.1 写 "highest accuracy among the completed runs"，哪些运行未完成在缓存里看不到；第四个骨干 Qwen3.5-9B 不在 §6 分析里（L2 已记"分析覆盖 3/4 骨干"）。
- 缓存限制如实记录（非 L2 错误）：两篇缓存的行内公式被剥掉——35455 的 §5.1 增益范围、"两基线在 DeepSeek 上不超过 [X] 点"、§5.2 消融幅度、§6.1 Figure 3(a) 逐族点数与回归 / 修复比，39847 的 §1 末 "17 of the 28 rev[…]" 与 §3 第二 judge 下留出增益 "from [X] to [Y] pp"——都读不出；L2 均未引用这些数。

## 终选 0 篇（机制 / 覆盖面优先，非数值排名；三席空缺）

池里只有两篇，且都是自 028 起连续四期（028 备选 → 029 / 030 / 031 落选）复核无新理由的备选。本期逐句复核后证据状态与 030 完全相同，本席**没有找到在现有缓存下值得制作的新理由**，不为出活而制作。两处曾认真权衡的"新切口"及放弃原因：

- 39847 的"阶段由干预定义"：§3 末段让每个失败先同版本重放、再用标注 gold evidence 作答，只有 gold 能救回的才归因到记忆抽取 / 检索 / 生成，结论是交给诊断器的失败里只有 26–40% 可归因到记忆阶段。这是 ready 池里没有完全同轴的一张。但它只是 Mode I 的一个子节，只测 MemPro root、Qwen 管线与 judge（GPT-4o 复核在附录，未缓存），撑不起一张以"三种失败模式"为框的画报；只画这一子节等于用节选缓存替论文重新定题，且与 2610.37651 GEPA-Curator（"失败不一定是 prompt 的错：先筛可学任务"）相邻。不足以推翻 028–030 的"无 .full.txt 前不制作"。
- 35455 的"同一条分类法双向打标"（轨迹 × 经验条目：SR 占经验 49.2% 而失败 311→318）：方法干净，但落点是"覆盖 ≠ 结果"，ready 池已有四张同结论（见下表）；方法侧的证据强度固定在 v1，不因重读而变。

**与现有 89 张 ready 的机制重复压力**：

| 候选 | 它的轴 | ready 池已覆盖的张 |
|---|---|---|
| 2611.39847 | 单次评估即接受 = 把噪声当改进 | 2610.28798 Feedback Contract（无信号任务也报增益）、2611.23068 分辨率假说、2611.40416 TAME（接受规则即部署决策）、2611.17939（dev +14 → held-out +1.5）、2612.04773（预注册 + 等价判定）、2612.06167（零结果） |
| 2611.39847 | 交给诊断器的失败多数不可修 | 2610.37651 GEPA-Curator |
| 2611.39847 | 修复 / 回归逐题分解（Mode II / III） | 2612.01715（57 恢复 / 23 回归）、2611.33757（救回–回退账本）、2611.22525（八组配对比较） |
| 2611.35455 | 覆盖 ≠ 结果 | 2611.25429 SkillPlumber（写错 vs 没听）、2611.20655 MetaAct（知道 ≠ 做到）、2601.22436（收益不依赖压缩经验）、2612.01715（挂上技能只有 44.5% 的运行去看） |
| 2611.35455 | 配对修复 / 回归账（140/19） | 2612.01715、2611.33757、2611.22525 |
| 2611.35455 | 先诊断断点再写技能；工具辅助 grounding | 2611.13144 Teaching the Harness、2611.15276 Verify by Doing、2611.32480 VISE |

## 落选 2 篇

| pid | 让位理由 |
|---|---|
| 2611.39847 演化环失败模式 | 028 备选 1、029 / 030 落选。缓存仍在 §4 标题处截断（无 .full.txt，不联网），Mode II / III 与 §6 扩展只有摘要转述；可核对的 Mode I 在 ready 池已被 Feedback Contract / 分辨率假说 / TAME / 04773 / 06167 覆盖；无新理由 |
| 2611.35455 FINDER | 028 备选 2、029 / 030 落选。coverage–outcome mismatch 诊断干净、配对修复 / 回归账干净；但锚点与 SkillPlumber / MetaAct / 2601.22436 同，配对账在 01715 / 33757 / 22525 已展示；每配置单次运行、单基准 BrowseComp-Plus、单一 LLM 标注者、适应需 gold answer、三要素（阶段结构 / retriever grounding / 有界 curation）无逐项消融；无新理由 |

**池子评估（回答 lead 的两个问题；本席不改批文件，由 Sol 落笔）**：

**问题一：两篇是否应当改 park？——应当，两篇都把 `next_action` 从 to_l3 改为 park，档位与证据状态不动。**

- 依据：两篇连续四期复核无新理由，L2 记录自 12-01 起未改，缓存未改，corpus 仍记 v1。留池只会让每个班次重复同一段核对。PROBLEM_CORE 第 4 节对 park 的定义是"暂存，可在下一期或预算放宽时再取"，与"等一个明确触发物"的处境相符。
- 窗口事实（供排班参考）：两篇批文件 mtime 为 12-01 09:21 / 09:27。按 029 / 030 对 11-28 批（mtime 11-28 10:25–10:27）的实际处理——12-05 班次仍在窗内、12-06 班次滑出——窗口按 mtime 不足 168 小时计。下期（12-08）起班点池时两篇大概率仍以不到 1 小时的余量留在窗内，之后自然滑出，12-09 起必然滑出。不改 park，它们一两天内也会变成无名的老积压；改 park 的意义是把回池触发条件记进记录，而不是停在 mtime 边缘。
- **2611.39847**：维持 P3 / confirmed（L2 已写明档位由完整核对过的 Mode I 单独支撑，缺材料只影响 q3_loss 的一个分句）。**回池触发 = 本地出现 `research/fulltext/2611.39847.full.txt`**（未截断 HTML 全文；本地现有 12 篇有 .full.txt，本篇没有）。触发后由 Sol 复核 Mode II（§4）与 Mode III（节号未见于缓存，按 §4 = II、§6 = 扩展推断为 §5）是否有逐题证据，以及 §6 三机制（verified feedback / repair rounds / paired acceptance）各自的对照与留出 +3–5 点，写修订记录后回池。回池不等于入选：Mode I 已被 ready 池覆盖，须 Mode II / III 或"干预定义的阶段归因"给出 ready 池没有的轴；若 II / III 无逐题证据，删去 q3_loss 的"修复不累积而回归持续"分句，档位不变，继续 park。
  - 可选写法（供 Sol 选）：本仓对"缺节"有 P3 / pending_material 的先例（2612.04441 → to_l2、2612.02506 → park）。若希望巡检的补全文流程按 needs_material 队列带上这一篇，可同时把 evidence_status 改 pending_material；触发物相同，档位不变。
- **2611.35455**：维持 P3 / confirmed。**回池触发 = corpus.jsonl 的 `latest_version` 不再是 v1，且新版带以下任一**：(a) 多种子重复并报告方差；(b) 第二个基准；(c) 阶段结构 / retriever grounding / 有界 curation 三要素的逐项消融。触发后由 Sol 用新版缓存复核并写修订记录。仅 venue / 录用信息变化不构成触发（PROBLEM_CORE：不按 venue 调整字段）。
- 老积压 45 篇：维持默认不纳入。

**问题二：若没有新 L2，下期是否 0 发布？——是，建议 0 发布并跳过制作席。**

- 没有新 to_l3 时，下期当日池 = 这两篇（若仍在窗内）或空集（滑出后）；两篇本席已判不制作，老积压与 QA fail 三篇按 lead 指示不动，入选数只能是 0。按"池子 < 3 本应跳过"的规则，下期不必派制作席。
- 下期池若非空，只可能来自今天的 collect：10 篇新候选起班时在巡检入库流程里，经 ingest → L1 → L2 后若有 P3 / confirmed / to_l3，按常规进入下期池。
- 排班建议（供参考）：当日池 < 3 且全部是上一期 selection 已评估过的备选时，日班可直接跳过；只在 (i) 池 ≥ 3、(ii) 出现新 to_l3、(iii) 某个回池触发物出现时才派席。

## Reel 制作与 QA（0 入选 / 0 发布 / 0 fail）

无。本期未动用渲染工具链，未生成任何 poster / SOURCE / QA 文件，reel/ 下无新增目录；近三期版式对照不适用。

## 账目

- 候选 2 → 入选 0 → 发布 0，fail 0，退回修订 0；三席空缺（不为凑数）。
- Correction：0 条（另有 2 条阅读备注与 1 段缓存限制记录，见"L2 核对与 correction"）。
- ready：89 → **89**（不变）。reel/README.md 与根 README.md 未改，两处实数仍为 89。
- 本期产出与提交仅 1 个文件：本文件。
- 未触碰：batches/ 批文件（含本班期间巡检并发写入的 inc-l1-31-inputs.tsv）、l1_inputs.jsonl、l2-queue-summary.json、l2-queue.tsv、research/corpus.jsonl / hf_meta.jsonl、research/queue/、materials/、inbox/（今日 collect 与 Grok 预删改动）、AGENTS.md 未提交改动、research/fulltext/（本地缓存，git 忽略）、reel/2611.33519/、reel/2611.31475/、reel/2611.26910/。

## 下期备选

1. 2611.39847 演化环失败模式——建议 park；回池触发 = 本地出现 .full.txt（见"池子评估"）。
2. 2611.35455 FINDER——建议 park；回池触发 = v2+ 且带多种子 / 第二基准 / 三要素逐项消融（见"池子评估"）。
3. 2612.04951 程序搜索的经济学——030 已发布（ready 89）；范围裁定仍待 lead 复核。若裁定范围外：退回 Sol 记 OOS 并 revert 77113dd，ready 回到 88。
4. 2611.28680 Semantic PID-RSI——需基线起点配平、judge 消融与多种子（沿用 029）。
5. 2611.22605 DCPS / 2611.28244 Autoresearch Harness——沿用 026 条件。
6. 2611.34250 MedSkill-E²——与 ready 01715 同问，除非找到 EBU 与 uptake 漏斗不重叠的新切口，否则不再列为备选。
7. 2611.33519 PRECEPT / 2611.31475 SpatialCraft / 2611.26910 AstronautBench——往期 QA fail，仍留给用户决定是否重做。
8. 老积压 45 篇——默认不纳入；如需纳入须在下期 selection 写明理由。
9. 今日 collect +10（inbox/2026-12-07-0935）——待巡检入库与 L1 / L2，下期池若非空只可能来自这里。

## 请 lead 复核的四件事

1. **park 建议**：2611.39847 与 2611.35455 是否改 park 并记回池触发条件（由 Sol 写修订记录，本席未改批文件）；39847 是否一并改 pending_material 以进入补全文队列。
2. **下期 0 发布**：若无新 to_l3，下期是否按本席建议跳过制作席。
3. **范围裁定（030 遗留）**：2612.04951 按 B 类收录是否成立；若采纳"被演化对象须参与 agent 任务决策回路"的严格口径，需一并处理 ImprovEvolve / AgenticEvolve 两张已发布 reel 的口径一致性。
4. **QA fail 三篇**：2611.33519 / 2611.31475 / 2611.26910 是否重做，仍留用户决定；另请对账老积压口径（本席脚本 43 对 lead 的 45）。
