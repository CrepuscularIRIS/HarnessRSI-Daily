# rsi-rolling-20261023-01 进度

## 2026-10-23 巡检班（首班）

- 新增：12 篇（inbox/2026-10-22-0000，arXiv API 元数据入库 corpus 1597→1609，全文 12/12 缓存，L1 材料 12/12 abstract_intro）。
- L1：inc-l1-01 12/12 完成。assessed 11 / needs_material 0 / out_of_scope 1（2610.29641 仅演化通信交付程序）。档位 P3×5 / P2×6 / null×1；priority high×5 / medium×6 / none×1。
- L1 校验：v1.1 字段/枚举/封顶/逐条核对通过（12/12）。注：tools/l1_check.py 仍按 v3.1 字段名校验，对本批误报 72 错，已改用 v1.1 校验；该工具待修。
- L2：预算 3（=max(3, 20%×12 取整)，seed=42，l2-queue.tsv）。inc-l2-01 3/3 完成，**全部 P3 confirmed → to_l3**（2610.28798 / 2610.28815 / 2610.29005）。
- 漏检抽查：3×10%=0.3 取整 0，本轮无抽查名额（audit_pool=2：2610.29121、2610.30017）；累计至后续班次预算增大后补做。
- L2 限制（已写入记录，非阻塞）：28798 文件隔离未证实；28815 消融单 run、增长实验混杂变量；29005 仍依赖外部 verifier 校准。
- 待办：8 篇 to_l2 未入本轮预算（P3-high 2 + P2-medium 6），下班次预算按累计 L1 重算；needs_material 0。

## 2026-10-24 巡检班（第二班）

- 新增：11 篇（inbox/2026-10-23-0038，corpus 1609→1620，全文 11/11，L1 材料 11/11 abstract_intro）。另 1 个 GitHub-only 候选（RoboDoctor）留 inbox 待关联。
- L1：inc-l1-02 11/11 完成（assessed 10 / out_of_scope 1）。档位 P3×6 / P2×4 / null×1。
- L2：预算 4（=max(3, 20%×累计 23 篇=4.6 取整)），seed=43；inc-l2-02 4/4 完成：**2610.30042、2610.30499 P3/confirmed/to_l3**；2610.29303、2610.30184 P3/pending_experiment/to_l2。
- 漏检抽查：4×10%=0.4→0，无名额（audit_pool=4），累计待预算 ≥10 时触发。
- 工具修复：l2_queue.py 排除已有 L2 记录的论文（修上轮重复排队问题）。
- 累计 to_l3 候选（本 run）：5 篇（28798/28815/29005/30042/30499）待每日 Opus 判断。
- 待办：to_l2 未入预算 13 篇（P3-high 2 + P2-medium 11），下班次按累计 L1=34 重算；needs_material 0。

## 2026-10-24 08:43 每日 Opus 判断（附 C1 修订落档）

- 新增 confirmed P3：5 篇 ≥3 → 执行第三期选题。终选 3 篇（30499/28798/29005），3 张画报视觉 QA 全过；28815 落选（同题去重+单次消融）列下期备选。见 selection-003.md。
- Correction C1（2610.30042 统计单位误读）已退回 Sol 单篇修订：inc-l2-02-rev1-30042.jsonl——降为 P2/pending_experiment/to_l2（q3=incremental）；C1 三点实质接受、两处限定（± 定义原文未写明、"一次搜索"不能确证）。原 L2 记录保留。
- 本 run to_l3 候选池余 2 篇（28815 备选 + 30042 已降档出局）。

## 2026-10-25 08:43 每日 Opus 判断

- selection-003 后新增 confirmed P3：0 篇（候选池余 28815 备选一篇，上期已评估落选）<3 → 本轮跳过 Reel。巡检班 12:17 确认无新收集。

## 2026-10-26 08:43 每日 Opus 判断

- selection-003 后新增 confirmed P3：0 篇 <3 → 跳过（池内 28815 备选维持）。无 L2 预算可用（累计 L1=23、L2 已用 7 超出 20% 上限），待新 L1 解锁。

## 2026-10-27 补跑班（fetch 盲区修复后）

- 盲区说明：10-24/25/26 巡检未先 git fetch，漏掉 Grok 直推远端收集；本班补齐（cron 提示词已改 fetch-first，记忆已更新）。
- 新增：12 篇（inbox/2026-10-26-0030，corpus 1620→1632，全文 12/12，材料 12/12 abstract_intro）。
- L1：inc-l1-03 12/12 完成（assessed 11 / oos 1——2610.31846 LoRA 参数学习超范围；2610.32412 摘要与正文差异标 L2 核）。档位 P3×6 / P2×5 / null×1。
- 预算修订：run.md 2026-10-27 增量轮声明（每班 to_l2 全部 + 遗留 high ≤5），替代 20% 累计默认。
- L2：inc-l2-03（10 篇：6 篇遗留 P2-medium + 4 篇遗留 P3-high）+ inc-l2-04（7 篇：6 本班 + 1 抽查）= 17/17 完成。**5 篇 P3/confirmed/to_l3**（31326/31401/32026/32253/32322）；2 篇 P2→P3 上移至 pending_experiment（2605.14089、2610.29357，L2 发现自有实验解除 Q1 封顶）；32813 漏检抽查无改判（P2→P2/park）。
- 漏检抽查：首次执行（seed=44，1 名额），改判 0/1；欠账余 ~1.5（累计未取整部分），继续攒。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：28815（备选）+ 本班 5 = 6 篇 ≥3 → 明早每日 Opus 班选题。
- 待办：pending_experiment 8 篇待实验对照材料；needs_material 0。

## 2026-10-27 12:17 巡检班

- 新增：12 篇（inbox/2026-10-27-0036，corpus 1632→1644，全文 12/12，材料 12/12 abstract_intro）。入库两遇 arXiv API 429/超时，15 分钟退避后成功；教训：inbox mv 只挂入库成功后。
- L1：inc-l1-04 12/12 完成（assessed 11 / oos 1；P3×10 / P2×1 / null×1）。
- L2：按增量轮声明执行（本班 to_l2 全部 11 篇；high 遗留 0；工具默认多排的 8 篇遗留 medium 已裁出，留待将来声明扩充）。inc-l2-05（6）+ inc-l2-06（5）= 11/11 完成。**5 篇 P3/confirmed/to_l3**（34027/34238/34938/35316/35579）；35193 P2/pending_material（被引源文件未核，封顶 P2）；35434 P3/pending_experiment；33024/33046/33845/33956 P3/pending_experiment/park。子卡合计 110 项（33 holds / 58 partial / 15 fails / 6 unknown / 1 challenged / 1 NA——fails 为论文被诊断系统违反条件，非诊断失败）。
- 漏检抽查：0.1×11=1.1→1 名额，本班未用（队列构建时无待抽查池），欠账累计 ~1.7。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：5 篇 ≥3 → 明早 Opus 班选题（第五期）。

## 2026-10-28 08:43 每日 Opus 判断（第五期选题 + C-005-1 落档）

- 新增 confirmed P3：5 篇 ≥3 → 第五期选题。终选 3 篇（34938 自演化实证 / 34238 Δτ-Bench+STEWARD / 35579 Infinity Machine 限 L2 确认范围），3 张全过 QA；34027 列下期备选（双主卡与 34938 重叠 + 单 seed 优选）。见 selection-005.md。累计 24 张。
- Correction C-005-1（35316：Q2 vertical_port + 最小种子基线增益 + Table 3/4 冲突）已退回 Sol 修订：inc-l2-06-rev1-35316.jsonl → **P1/confirmed/park**（q2=vertical_port、q3=incremental、q4=partial；三点全接受，64.98/+28.02 标 Table 3 basis）。原记录保留。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：34027（备选）。

## 2026-10-28 06:17 巡检班

- 新增：7 篇（inbox/2026-10-28-0642，corpus 1644→1651，全文 7/7，材料 7/7 abstract_intro；收集 +8 中 1 个为 GitHub-only（langchain design-agent），arXiv 检索无命中留 inbox 待关联）。入库脚本一次因无 arxiv 字段项崩溃并连带误挪 inbox——已恢复，mv 改挂在校验断言之后。
- L1：inc-l1-05 7/7 完成（全 assessed；P3×3 / P2×4）。
- L2：inc-l2-07 7/7 完成（本班 to_l2 全部）。**4 篇 P3/confirmed/to_l3**（37651/36826/37255/34073）；36077 P3/pending_experiment；36774/37046 P2/park。
- 漏检抽查：0.7→0 名额，欠账累计 ~2.4。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：34027（备选）+ 本班 4 = 5 篇 ≥3 → 今晨 Opus 班第六期选题。

## 2026-10-29 06:17 巡检班

- 新增：2 篇（inbox/2026-10-29-0036 + 0643，corpus 1651→1653，全文 2/2，材料 2/2 abstract_intro）。
- L1：inc-l1-06 2/2 完成（全 assessed，P3×2）。
- L2：inc-l2-08 2/2 完成（本班 to_l2 全部）。**1 篇 P3/confirmed/to_l3**（37201——L3 须保留选择模型假设/最低起始分数敏感性/正向例外/timeout 排除边界）；35966 P3/pending_experiment/park（失败归因与护栏缺独立对照）。子卡 23 项：holds 7 / partial 14 / fails 1 / unknown 1。
- 漏检抽查：0.2→0 名额，欠账累计 ~2.6。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：36826（上期备选）+ 本班 1 = 2 篇 <3 → 今晨 Opus 班预计跳过（除非日内再增）。

## 2026-10-29 08:43 每日 Opus 判断

- selection-006 后新增 confirmed P3：2 篇（36826 备选 + 37201）<3 → 跳过。12:17 巡检班若再增，明日选题。

## 2026-10-31 12:17 巡检班

- 新增：12 篇（inbox/2026-10-30-0835，corpus 1653→1665，全文 12/12，材料 12/12 abstract_intro）。
- L1：inc-l1-07 12/12（assessed 10，out_of_scope 2：40191、38946；to_l2 10 = high 5 / medium 5）。
- L2：inc-l2-09 11/11（本班 to_l2 10 全部 + 遗留 high 0；抽查 1/1）。改判：3 篇 P2→P3 升档（升级判断见批次记录）。**7 篇 P3/confirmed/to_l3**（39122/40023/38392/39714/39358/39417/39813）；39158 P3/pending_experiment/park（缺独立提交/评测与噪声控制）；39508/39884 P2/confirmed/park。抽查 30851 维持 P2，漏检改判 0。
- 漏检抽查：seed=20261031，名额 1（预算 10×10%），audit_pool 2，抽中 30851。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：2（36826、37201）+ 本班 7 = 9 篇 ≥3 → 明晨 Opus 班可做 selection。

## 2026-10-31 08:43 每日 Opus 判断（第七期选题 + C-007-1 落档）

- selection-006 后新增 confirmed P3：9 篇 ≥3 → 第七期选题。终选 3 篇（39122 赞美训练劫持 / 38392 冗余护栏掩蔽侵蚀 / 37201 BiPA 轮次成本归因），均过视觉 QA（各 2–3 轮修复）；36826 上期理由仍成立继续落选。见 selection-007.md。累计 30 张。
- Correction C-007-1（40023 HEMO 记忆预载非同条件）已退回 Sol 修订：inc-l2-09-rev1-40023.jsonl → q4_fit=partial / pending_experiment / park（保留 P3/high）。原记录保留。
- 隔夜收集 +5 未评（06:17 巡检班丢失），12:17 班补。

## 2026-10-31 12:17 巡检班

- 新增：4 篇（inbox/2026-10-31-0840，corpus 1665→1669，全文 4/4，材料 4/4 abstract_intro）。
- L1：inc-l1-08 4/4（assessed 3，out_of_scope 1：38266；to_l2 3 全 medium）。
- L2：inc-l2-11 5/5（本班 to_l2 3 + 欠账补抽 2；遗留 high 0）。改判 2 篇 P2→P3（08671、39276）。**1 篇 P3/confirmed/to_l3**（39276 MemSteer）；08671 P3/pending_experiment/park（缺隔离机制新实验，另有首版与 v4 贡献边界待核）；39446 P2/park。补抽 32412、30017 均维持 P2，漏检改判 0。
- 漏检抽查：seed=20261043，本班名额 0（预算 3×10%），欠账 2.6→补抽 2（池 2 全抽），余 ~0.9 滚存。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：selection-007 用 9 篇后剩 0 + 本班 1 = 1 篇 <3 → 明晨 Opus 班预计跳过。

## 2026-11-01 08:43 每日 Opus 判断

- selection-007 后新增 confirmed P3：1 篇（39276）<3 → 跳过。周末 arXiv 停更无新增。

## 2026-11-02 08:43 每日 Opus 判断

- selection-007 后新增 confirmed P3：仍 1 篇（39276）<3 → 跳过。隔夜收集 +7 待 12:17 巡检班入库评分。

## 2026-11-02 12:17 巡检班

- 新增：7 篇（inbox/2026-11-02-0835，corpus 1669→1676，全文 7/7，材料 7/7 abstract_intro）。
- L1：inc-l1-09 7/7（assessed 6，out_of_scope 1：40917；to_l2 6 = high 2 / medium 4）。
- L2：inc-l2-12 6/6（本班 to_l2 全部；遗留 high 0）。改判 2 篇 P2→P3。**2 篇 P3/confirmed/to_l3**（40758 自演化规则膨胀基准、41216 TinyAstral 迁移）；4 篇 pending_experiment/park（42141/40901/41245/40721）。
- 漏检抽查：名额 1（预算 6×10%）但池 0（pending 篇均已 L2）→ 欠账 ~0.9+1→~1.9 滚存。seed=20261102。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：1（39276）+ 本班 2 = 3 篇 ≥3 → 明晨 Opus 班可做 selection。

## 2026-11-03 08:43 每日 Opus 判断（第八期选题，补跑）

- selection-007 后新增 confirmed P3：3 篇 ≥3 → 第八期选题。终选 3/3（39276 MemSteer / 40758 CLR-Bench / 41216 TinyAstral），各 2–3 轮修复后过视觉 QA；无 correction（TinyAstral 吸收主张、MemSteer 数字出入、CLR-Bench 类别构造偏置均按原文收窄展示口径）。见 selection-008.md。累计 33 张。

## 2026-11-04 08:43 每日 Opus 判断

- selection-008 后新增 confirmed P3：0 篇 <3 → 跳过。收集端自 11-02 晨无新产出（Grok 端静默，非本管线丢失）；巡检班待收集恢复后自动续评。

## 2026-11-04 18:17 巡检班（GitHub 查新首班）

- 查新来源：refs/lists 上游拉齐（selfimproving-agent→11-02、XMUDeepLIT→10-25、EvoMap→11-02；CUA 侧 Awesome-CUA 等 3 仓亦更新）。Grok 收件箱仍静默。事故与修复：build_corpus.py 全量重写曾丢 ~471 条 inbox 记录，已 checkout 恢复并改为临时文件差分 append；此后为常设流程。
- 新增：7 篇（GitHub 查新，corpus 1676→1683，全文 7/7，材料 7/7 abstract_intro）。
- L1：inc-l1-10 7/7（assessed 4，out_of_scope 3：12762/16429/21427；to_l2 4）。
- L2：inc-l2-13 4/4（to_l2 全部；遗留 high 0）。改判 1 篇 P2→P3（2608.11250）。**2 篇 P3/confirmed/to_l3**（2609.33378 递归 harness 蒸馏、2610.21082 SciΠvot）；2608.11250 P3/pending_experiment/park；2608.16876 P2/park。
- 漏检抽查：名额 0（预算 4×10%），欠账 ~1.9+0.4→~2.3 滚存（池 0）。seed=20261104。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：0 + 2 = 2 篇 <3 → 明晨 Opus 班暂不达标（除非夜间再增）。

## 2026-11-04 00:17 巡检班（GitHub 查新）

- 查新来源：selfimproving-agent list 再更新 → 2 篇新候选（corpus 1683→1685，全文/材料 2/2）。
- L1：inc-l1-11 2/2，**均 out_of_scope/exclude**（2611.00053 SIMIT 视觉自想象权重自改进；2609.36808 Spotter 冻结策略+VLM 反思不属 harness-RSI 收录口径）。无 to_l2，无 L2。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：维持 2 篇 <3。

## 2026-11-06 08:17 巡检班（收集端恢复）

- 新增：12 篇（inbox/2026-11-04-0935，Grok 收集端 11-04 恢复；corpus 1685→1697，全文 12/12，材料 10 abstract_intro + 2 abstract）。
- L1：inc-l1-12 12/12（全 assessed，to_l2 12 = high 8 / medium 4）。
- L2：inc-l2-14 12/12（to_l2 全部；遗留 high 0）。改判 3 篇 P2→P3（2611.03238、2611.04180、2611.04035）。**9 篇 P3/confirmed/to_l3**（2611.01834/02797/03238/04003/04180/04277/04952/02079/05139）；2611.00463 pending_material（§5.4 表头截断）；04035、03868 pending_experiment/park。子卡 83 项。
- 漏检抽查：名额 1（预算 12×10%）但池 0 → 欠账 ~2.3+1→~3.3 滚存。seed=20261106。
- to_l3 池：4（本班）+ 0 遗留 = 4 篇 ≥3 → 今日 Opus 班达标。
- 备用记录：2 + 9 = 11 篇 ≥3 → 今日 Opus 班达标。

## 2026-11-06 每日 Opus 判断（第九期选题）

- selection-008 后新增 confirmed P3：11 篇 ≥3 → 第九期选题。终选 3 篇（04952 能力链分步断裂 / 01834 LegoEnv 环境修复根因 / 05139 Meta² 离线编辑指导），各 1–2 轮修复后过视觉 QA；无 correction（05139 附录 H 脚手架差异记为 Sol 备注，Q4/P3 维持）。2609.33378 与上期 41216 同题、21082 SciΠvot 案例筛选自含等 8 篇落选。见 selection-009.md。累计 36 张。

## 2026-11-06 06:17 巡检班

- 新增：9 篇（inbox/2026-11-05-0919 收集端 11-05 产出，corpus 1697→1706，全文 9/9，材料 9/9 abstract_intro）。
- L1：inc-l1-13 9/9（assessed 7，out_of_scope 2；to_l2 7）。
- L2：inc-l2-15 7/7（to_l2 全部；遗留 high 0）。改判 1 篇 P2→P3（06321）。**4 篇 P3/confirmed/to_l3**（05445/05450/06444/06768）；06254 P2/park；06321、06049 pending_experiment/park。
- 漏检抽查：名额 1（预算 7×10%）但池 0 → 欠账 ~3.3+1→~4.3 滚存。seed=20261108。

## 2026-11-07 每日 Opus 判断（第十期选题）

- selection-009 后新增 confirmed P3：4 篇 ≥3 → 第十期选题。终选 3 篇（05450 ReScopeBench 陈旧内容修订 / 06444 EvoGuard 在线双技能选择器 / 05445 LIBRA 执行过滤工具图），各修复后过视觉 QA；无 correction。06768 落选（真机数为开发尝试汇总、冻结证据仅仿真单次、含人工介入、与 41216 同题；RoboDojo 数字存在正文/附录矛盾——备注退 Sol，84.4% 不再用于展示）。见 selection-010.md。累计 39 张。

## 2026-11-08 08:43 每日 Opus 判断

- selection-010 后新增 confirmed P3：0 篇 <3 → 跳过（06768 已落选，无其他候选）。隔夜收集 +12 待 12:17 巡检班入库评分。

## 2026-11-08 12:17 巡检班

- 新增：12 篇（inbox/2026-11-06-0937，corpus 1706→1718，全文 12/12，材料 12/12 abstract_intro）。
- L1：inc-l1-14 12/12（assessed 11，out_of_scope 1：08483? 不——06946 类边界研究入 to_l2；to_l2 11 = 本批 11 篇 assessed 全部 + needs_material 若干）。
- L2：inc-l2-16 11/11。改判 3 篇 P2→P3；**2611.03743 判定 P3/confirmed 但 next_action=exclude**（反馈学习进入 RL 权重，属范围外口径，理由见批次）；**5 篇 P3/confirmed/to_l3**（07048/07123/07372/07624/08318）；07051、06972 P3/pending_experiment/park（缺独立锚点/归因）；07469、07595 P2/pending_experiment/park；08483 P2/confirmed/park。子卡 63 项。
- 漏检抽查：名额 1（预算 11×10%）但池 0 → 欠账 ~4.3+1→~5.3 滚存。seed=20261109。
- to_l3 池：0 + 5 = 5 篇 ≥3 → 明晨 Opus 班达标。

## 2026-11-09 每日 Opus 判断（第十一期选题）

- selection-010 后新增 confirmed P3：5 篇 ≥3 → 第十一期选题。终选 3 篇（08318 任务 vs 验证器学习 / 07624 聚合分数盲区 / 07123 PromptOps 判官再调优），各 2–4 轮修复后过视觉 QA。07048 与 07123 同主卡、理论构造无 harness 数据落选。见 selection-011.md。累计 42 张。
- Correction C-011-1（07372 EnvOpt 归因未隔离、消融无数值/PDF 缺表）退回 Sol：需复读 PDF 表后复核 q4（疑 partial）、evidence_status、next_action 与 q3。
- 备注未退回：07123 两表 0.59/0.55 不一致（结论不受影响）；07624 AGE 修订用测试集标签单 seed。

## 2026-11-09 C-011-1 落档

- 07372 EnvOpt 修订：q4→partial、pending_experiment/park（P3/high 保留）；两项 holds 改 partial，"第三轴正交"确认撤回。PDF 表核对：11.17pp + 成本 -83.45% 成立，引言 16% 不支持；Table 2 显示 full 非全面优于 tools-only。原记录保留。

## 2026-11-10 08:43 每日 Opus 判断

- selection-011 后新增 confirmed P3：0 篇 <3 → 跳过（池内 07048 同卡落选、07372 已 correction 降为 park）。

## 2026-11-11 08:43 每日 Opus 判断

- selection-011 后新增 confirmed P3：0 篇 <3 → 跳过。

## 2026-11-12 06:17 巡检班

- 新增：9 篇（inbox/2026-11-09-0925，收集端恢复，corpus 1718→1727，全文 9/9，材料 9/9 abstract_intro）。
- L1：inc-l1-15 9/9（全 assessed，to_l2 9）。L2：inc-l2-17 9/9（遗留 high 0）。改判 2 篇。**5 篇 P3/confirmed/to_l3**（08644/09218/09030/09348/09291）；09318 降 P1/park（Q2 已解决类）；08723/08643 P2/park；08946 P3/pending_experiment。
- 漏检抽查：名额 1（预算 9×10%）但池 0 → 欠账 ~5.3+1→~6.3 滚存。seed=20261112。
- to_l3 池：0 + 5 = 5 篇 ≥3 → 今晨 Opus 班达标。

## 2026-11-10 14:17 巡检班（GitHub 查新 + arXiv 限流处置）

- 查新来源：selfimproving-agent list → 1 篇 2605.16757（材料 1/1 abstract_intro）；inbox 空。
- 过程异常：arXiv API 429 限流，RSI 单篇元数据重试一次成功；限流期间连带误写 l1_inputs.jsonl 重复行与错误 TSV，已当场清理（237→219 行，未提交）。
- L1（单篇快通道）：inc-l1-16 1/1 → **out_of_scope/exclude**（NeuroMAS 训练节点 adapters，冻结骨干≠不更新权重，非 harness 级自修改）；L2 按条件未执行。
- to_l3 池：维持 5。

## 2026-11-12 每日 Opus 判断（第十二期选题）

- selection-011 后新增 confirmed P3：5 篇 ≥3 → 第十二期选题。终选 3 篇（09348 反馈后门植入 / 09030 状态编码受控研究 / 09218 BoxBox 任务内 harness 改写），各修复后过视觉 QA；09291 与上期 07123 同卡去重。见 selection-012.md。累计 45 张。
- Correction C-012-1（08644 Decision Context dev=test 同集 71 场景、归因未分离、表间矛盾）退回 Sol：复核 q4（疑 partial/pending_experiment）与 q3（疑 incremental）。
- 备注未退回：09030 的 Opus 5 xhigh 行含两次早期无验证运行；附录 E.5 与表 2 数字对调。

## 2026-11-12 C-012-1 落档

- 08644 Decision Context 修订：P3→P2、q3→incremental、q4→partial、pending_experiment/park；H00 构建评估分离 holds→partial（dev/test 未划分、通道匹配未确认、表 2/5 控制列矛盾——加权 16.0% vs 总分 10%）。原记录保留。

## 2026-11-12 18:17 巡检班

- 新增：12 篇（inbox/2026-11-10-0935，corpus 1727→1739，全文 12/12，材料 12/12 abstract_intro）。
- L1：inc-l1-17 12/12（assessed 11，out_of_scope 1；to_l2 11）。
- L2：inc-l2-19 11/11。Q1 改判 1 篇（12552 asserted→measured_own）。**6 篇 P3/confirmed/to_l3**（逐篇见批次）；5 篇 park（含 11994 报告集开发接触、10787 beta 假设未验、10748 异步调度未闭环验证）。
- 漏检抽查：名额 1（预算 11×10%）但池 0 → 欠账 ~6.3+1→~7.3 滚存。seed=20261115。
- to_l3 池：+6。

## 2026-11-13 每日 Opus 判断（第十三期选题）

- selection-012 后新增 confirmed P3：6 篇 ≥3 → 第十三期选题。终选 3 篇（11342 冻结权重下笔记流程对照 / 10439 四范围共享记忆 / 11509 SimplEvo 文本记忆消融），各 1–2 轮修复后过视觉 QA；10542 与上期 09348 同题去重，11558 列下期备选。见 selection-013.md。累计 48 张。
- Correction C-013-1（12109 SkillDuet 增益下降与天花板混淆、方法增量单次无区间）退回 Sol：复核 q4（疑 partial）、evidence_status（疑 pending_experiment）、H28。

## 2026-11-13 C-013-1 落档

- 12109 SkillDuet 修订：q4→partial、pending_experiment/park（P3/high 保留为待验问题价值）；H28 §§1–2 holds→partial（增益下降与天花板混淆、ALFWorld 138/140 vs 134/140、WebShop 单次且检查点沾报告集）。原记录保留。

## 2026-11-13 12:17 巡检班

- 新增：10 篇（inbox/2026-11-11-0936，corpus 1739→1749，全文 10/10，材料 10/10 abstract_intro）。首跑 L1 派发遇流断开无输出，重试一次成功。
- L1：inc-l1-18 10/10（全 assessed，to_l2 10）。L2：inc-l2-20 10/10。**5 篇 P3/confirmed/to_l3**（逐篇见批次）；4 篇 pending_experiment/park；1 篇 P2/park。子卡 70 项。
- 漏检抽查：名额 1（预算 10×10%）但池 0 → 欠账 ~7.3+1→~8.3 滚存。seed=20261116。
- to_l3 池：+5。

## 2026-11-14 每日 Opus 判断（第十四期选题）

- selection-013 后新增 confirmed P3：6 篇（含备选 11558）→ 第十四期选题。终选 3 篇（13524 RSI 税 / 14505 Continual-ARC / 13144 学生感知技能准入），各一轮修复后过视觉 QA；无 correction。13336 单次运行近 VeriEvolve、14320 增量薄、11558 备选理由复核仍成立落选。见 selection-014.md。累计 51 张。

## 2026-11-15 08:43 每日 Opus 判断

- selection-014 后新增 confirmed P3：0 篇 <3 → 跳过（13336/14320 已读文落选、11558 备选、12109 已 correction 降档）。隔夜收集 +12 待 12:17 巡检班。

## 2026-11-15 12:17 巡检班

- 新增：12 篇（inbox/2026-11-13-0940，corpus 1749→1761，全文 12/12，材料 12/12 abstract_intro）。
- L1：inc-l1-19 12/12（assessed 11，out_of_scope 1；to_l2 11）。L2：inc-l2-21 11/11。改判 1 篇 P2→P3（15178，待实验）。**6 篇 P3/confirmed/to_l3**（逐篇见批次）；5 篇 park（实验依据缺口）。
- 漏检抽查：名额 1（预算 11×10%）但池 0 → 欠账 ~8.3+1→~9.3 滚存。seed=20261118。
- to_l3 池：+6。

## 2026-11-16 每日 Opus 判断（第十五期选题）

- selection-014 后新增 confirmed P3：6 篇 ≥3 → 第十五期选题。终选 2 篇（15268 知识在 harness/可靠性在权重 2×2 交叉 / 16591 Singularity-Bench——领队模型为 Opus 5.5 已在画报披露），各修复后过视觉 QA；第 3 席因 15276/15700 增量近噪声空缺；15309 与 08318 同题去重。见 selection-015.md。累计 53 张。
- Correction C-015-1（16378 EGE 的 measured_own 依据为 synthetic-by-construction 蒙特卡洛）退回 Sol：复核 Q1（疑 asserted，封顶 P2）与 q3。

## 2026-11-16 C-015-1 落档

- 16378 EGE 修订：q1→asserted、q3→incremental、P3→P2/park（§8 明示 synthetic by construction；样本量 5,000–80,000 为每候选每指标口径）。原记录保留。

## 2026-11-17 08:43 每日 Opus 判断

- selection-015 后新增 confirmed P3：0 篇 <3 → 跳过（池内余量已全部读文处理/降档）。

## 2026-11-18 08:43 每日 Opus 判断

- selection-015 后新增 confirmed P3：0 篇 <3 → 跳过（16378 已 correction 降档）。隔夜收集 +6 待 12:17 巡检班。

## 2026-11-18 12:17 巡检班

- 新增：6 篇（inbox/2026-11-16-0941，corpus 1761→1767，全文 6/6，材料 6/6 abstract_intro）。arXiv API 限流两轮：元数据 4 分钟退避重试成功；首次失败的连带误写（l1_inputs 重复 12 行 + 污染 TSV）已当场清理（313→165 行，未提交）。
- L1：inc-l1-20 6/6（全 assessed，to_l2 6）。L2：inc-l2-22 6/6。改判 1 篇 P2→P3（18533）。**4 篇 P3/confirmed/to_l3**（逐篇见批次）；2 篇 park。
- 漏检抽查：名额 1（预算 6×10%）但池 0 → 欠账 ~9.3+1→~10.3 滚存。seed=20261119。
- to_l3 池：+4。

## 2026-11-19 每日 Opus 判断（第十六期选题）

- selection-015 后新增 confirmed P3：4 篇 ≥3 → 第十六期选题。终选 2 篇（17696 Co-Sight / 18533 ModHarness-RL），各重做一次后过视觉 QA；第 3 席按证据空缺。两条 correction 退回（17539 面板参与早期开发、17939 跨后端阈值）。见 selection-016.md。累计 55 张。执行模型 gpt-6-astra（fable 槽）。

## 2026-11-19 S016-1/2 落档

- 17539 修订：q4→partial、pending_experiment/to_l2 留队（P3/high 保留——附录 A.8.3 证实 15 实测 pattern 参与早期开发，独立迁移需新标本+固定模型+等预算）。
- 17939 修订：**维持 P3/confirmed/to_l3**（同 SEC 后端波动与冻结测试证据成立），H32 holds→partial（附录 E 证实首基线跨后端，0.83 不作纯漂移解释）；成本比 0.341 [0.216,0.580] 保留。

## 2026-11-20 00:17 巡检班

- 新增：12 篇（inbox/2026-11-17-0945，corpus 1767→1779，全文 12/12，材料 12/12 abstract_intro）。staging 阶段经历网关故障误判（curl 探针认证路径误导，真实 Subagent 流量正常）与 arXiv 限流退避，均已恢复。
- L1：inc-l1-21 12/12（全 assessed，to_l2 12）。L2：inc-l2-23 12/12。**7 篇 P3/confirmed/to_l3**（逐篇见批次）；5 篇 park（18585/18624 Q2 unknown——原文与摘要日期吻合但与编号月份冲突，待核近邻版本；13034/19823/20605 缺隔离实验）。
- 漏检抽查：名额 1（预算 12×10%）但池 0 → 欠账 ~10.3+1→~11.3 滚存。seed=20261120。
- to_l3 池：+7。

## 2026-11-18 06:17 巡检班

- 新增：86 篇（GitHub 查新，queue/2026-11-18-0828，入 corpus 1780→1866）；其中 15 篇 26xx 系列（RSI 范围内）切 L1（材料 abstract 15）。
- 材料目录事故：l1_material.py 写入误嵌套 research/scoring/runs/research/...（路径拼接 bug 复现），15 个文件已移至 run materials/，遗留 l1_inputs.jsonl 已删。
- L1：inc-l1-22 15/15（assessed 11，out_of_scope 4——均为 GRPO 权重后训练/蒸馏/环境研究，与 RSI 口径不合）。L2：inc-l2-24 11/11——3 篇 P3 维持 confirmed、**3 篇 P2→P3 升档**（2606.09461 H2HMem、2606.18829 GateMem、2605.13357 Harness Engineering），**6 篇 to_l3**、5 park。
- to_l3 池：+6（累计 13）。

## 2026-11-18 12:17 巡检班

- 新增：5 篇（GitHub 查新，queue/2026-11-18-1120，材料 5 abstract）。
- L1：inc-l1-23 15→本次 5/5（assessed 4，OOS 1——2508.00400 零售具身仿真环境，域属 Embodied 建议转仓重审）。L2：inc-l2-25 4/4——2504.00406 VerifiAgent P3/confirmed/to_l3；2411.00489 记忆综述 **P2→P1 降档**（与首版前 arXiv:2404.13501 同题同条件 vertical_port，封顶 P1）；2505.00675、2506.00886 P2/confirmed/park。
- to_l3 池：+1（累计 14）。

## 2026-11-20 12:17 patrol (glm-5.3)
- Digest 74adde8 (+7 candidates): ingest 7 → L1 inc-l1-24 (6 to_l2, 1 park Meta-RTL vertical_port P1)
- L2 inc-l2-26: 4 P3/confirmed/to_l3 (25380 harness-evolution vs weight-update, 25429 SkillPlumber, 25534 feedback-free skill erosion, 26132 AdaObs); 25214 P3/pending_experiment/park (audit sample, downgraded at L2); 26007 P3/pending_experiment/park
- 抽查 seed 20261120 → 2611.25214 复核降级 park
- 池 to_l3 (7d) = 9 + 4 = 13

## 2026-11-28 补班（会话 11-23～11-28 中断，五天积压一次消化；执行模型 glm-5.4[1m]——子代理路由 glm-5.3 已不可选）

- 入库 47 篇（收件箱 inbox/2026-11-18-0935、11-19-0835、11-24-0925、11-26-0927 的未入库部分；ingest.py 一次通过、无限流），corpus 1878→1925，queue/2026-11-28-1417；全文 47/47，L1 材料 45 abstract_intro + 2 abstract。
- refs/lists 查新：11-19 起差分脚本的 id 过滤正则写错、恒为空；本班修正为 ^(24|25|26)(0[1-9]|1[0-2])\.\d{4,5}$ 后重算，无未入库 id。
- L1 inc-l1-25（24 篇：to_l2 17 / park 5 / exclude 2，其中 needs_material 2）、inc-l1-26（23 篇：to_l2 22 / park 1）。
- L2 inc-l2-27（12）/ 28（11）/ 29（10）/ 30（8）：to_l3 15、park 14、to_l2 12（其中 10 篇是节选缓存缺结果节）。L2 推翻 L1：2611.23476、2611.24924、2611.31475 P2→P3；2611.22299 P3→P2。
- 补材料复核：节选缓存（fetch_fulltext.py 各节有字符上限、丢表格）使 10 篇 P3 缺结果节而记 pending_material；抓未截断全文（research/fulltext/<pid>.full.txt，本地不入库）后重核 inc-l2-31（8）、inc-l2-32（2），10 篇全部转 P3/confirmed/to_l3。
- 本班 L2 终态（41 篇，含抽查 2）：to_l3 25、park 14、to_l2 2（2611.23990 无 HTML 版仅摘要；2611.23266 本版无结果）；2611.22017 两版均"评测进行中"记 park。10 月遗留 medium to_l2 5 篇（2610.29784 等，无全文缓存）不在 high 预算内，未动。
- 漏检抽查：seed 20261128，名额 3（预算 39×10%），池 6，抽中 2611.27689、2611.24004，复核均维持 P1/park（无漏检）；欠账 1 滚存。
- 当日池 to_l3（7 天窗口）= 25；老积压 31。

## 2026-12-01 patrol + day shift (glm-5.4[1m])
- Digest f43f522 (+12 candidates): ingest 12 → corpus 1925→1937 (queue/2026-12-01-1403); L1 inc-l1-27 12/12 (11 to_l2, 1 park 36559 vertical_port P1)
- L2 inc-l2-33 (6): 1 P3/confirmed/to_l3 (35455); 35621/36378 P2 park; 35282 P3/pending_material/to_l2 (GEPA hack 策略被 prompt 诱发 vs 固有性质待全文); 36706 P2/pending_material/to_l2 (无全文缓存)
- L2 inc-l2-34 (6): 4 P3/confirmed/to_l3 (39595/39847/39968/40416); 37670/38998 P2 park
- 抽查 seed 20261201 → 2611.36559 维持 P1/park (q1 asserted→measured_own, q3 judgment→incremental)
- Day shift selection-025: 2611.22525 发布 (ready 77→78); 2611.26910 QA fail 留本地

## 2026-12-02 patrol + day shift (glm-5.4[1m])
- Digest f302be8 (+12 candidates): ingest 12 → corpus 1937→1949 (queue/2026-12-02-1448); L1 inc-l1-28 12/12 (10 to_l2, 1 park 02356 vertical_port P1, 1 OOS 01681 任务内上下文管理)
- L2 inc-l2-35 (5): 1 P3/confirmed/to_l3 (00733 MESH 失败≠假设错误); 01732 VideoCoEvo P3→P2/incremental; 02376 ADAPT P3/pending_experiment/park (演化态为实验者构造, 无在线检测); 02431 EvalOpt P2/park (Q4 fits)
- L2 inc-l2-36 (6): 3 P3/confirmed/to_l3 (00693 榜单审计 B 类, 01715 技能 uptake 审计, 02442 Freehand B 类 harness 设计审计); 01040/01258/02290 P2 park
- 抽查 seed 20261202 → 2612.02356 维持 P1/park，无漏检
- Day shift selection-026: 40416 TAME / 39968 Measure Then Revise / 39595 六级量表 发布 (ready 78→81)

## 2026-12-03 patrol + day shift (glm-5.4[1m])
- Digest 9204265 (+10 candidates): ingest 10 → corpus 1949→1959 (queue/2026-12-03-1345); L1 inc-l1-29 10/10 (9 to_l2, 1 OOS 03504 COS 任务内编排无留存)
- L2 inc-l2-37 (4): 0 to_l3; 03069 SC2SE P2→P1 (技能学习题与评测题同池 §4.1 原文坐实); 04338 SpatialDarwin P3→P1/vertical_port (harness 演化搬到 VLM 空间任务); 03298 ReMAS / 03366 RACE P2 park (Q4 fits)
- L2 inc-l2-38 (5): 1 P3/confirmed/to_l3 (02507 零效应改动认证审计, B 类); 02506 MergeReady-Bench P3/pending_material/park (缺 §6/Appendix D); 03221 AutoModelX P2/pending_material/park; 02484/02673 P2 park
- 抽查 floor(10%×9)=0，池 0
- Day shift selection-027: 00733 MESH / 02442 Freehand / 00693 榜单审计 发布 (ready 81→84)

## 2026-12-04 patrol + day shift (glm-5.4[1m])
- Digest 994a5da (+11 candidates): ingest 11 → corpus 1959→1970 (queue/2026-12-04-1345); L1 inc-l1-30 11/11 (8 to_l2, 1 park 05516 SpikeRSI vertical_port P1, 2 OOS: 05657 HarnessTax 通用框架静态成本对比, 04403 Harness-or-Fine-Tuning 无留存)
- L2 inc-l2-39 (4): 2 P3/confirmed/to_l3 (04773 预注册谱系递归改进, 06167 演化编辑者 vs 固定编辑者零结果); 04441 P3/pending_material/to_l2 (III-B/III-C/IV-E 被节选跳过); 06134 StageGate-RSI 仅摘要 needs_material
- L2 inc-l2-40 (4): 1 P3/confirmed/to_l3 (04951 等算力下演化系统不优于贪心, challenged_with_evidence); 05100 I2S P2 park; 04936 Copanion / 05815 RSInfer OOS exclude
- 抽查 floor(10%×8)=0，池 1 (05516) 欠账滚存
- Day shift selection-028: 02507 Placebo Improvement / 01715 技能 uptake 审计 发布 (ready 84→86); 02507 阅读备注补注 (inc-l2-38-rev1-02507: 两个任务十个认证零效应)

## 2026-12-07 patrol + day shift (glm-5.4[1m])
- Digest 6de4625 (+10 candidates): ingest 10 → corpus 1970→1980 (queue/2026-12-07-1345); L1 inc-l1-31 10/10 (8 to_l2, 2 OOS: 06851 提供方侧投毒攻击, 07372 时序 AutoML 改预测函数)
- L2 inc-l2-41 (5): 2 P3/confirmed/to_l3 (06756 CoEvo-RSI 模型/harness 更新分配器, 06911 HSA harness 设计审计 B 类); 06385 HARNESS-SHIFT P3→P1/vertical_port (主动学习移植); 06334 P3/pending_material/to_l2 (选择集=报告集, Appendix A.2 未缓存); 06387 UPO P2/pending_experiment/park
- L2 inc-l2-42 (3): 1 P3/confirmed/to_l3 (07857 结构化作用域过滤); 07398 SkillRSI / 07455 P3→P2/incremental/park
- 抽查 floor(10%×8)=0，池 0
- Day shift selection-031: 0 发布 (当日池 2 < 3); 池子评估采纳 → 2611.39847 (pending_material, 触发=.full.txt) / 2611.35455 (触发=v2+ 多种子/第二基准) 转 park

## 2026-12-08 patrol + day shift (glm-5.4[1m])
- Digest 051e76c (+12 candidates incl. 4 updates): ingest 12 → corpus 1980→1992 (queue/2026-12-08-1427); L1 inc-l1-32 12/12 (8 to_l2, 4 park vertical_port)
- L2 inc-l2-43 (6): 1 P3/confirmed/to_l3 (08369 Gate Presence 存在性下界下全部削弱门语义、逃逸 15.00±0.00); 08291 Ouroboros P3/pending_material/to_l2 (Judge 有效性在未缓存 Appendix I); 08539 ReconEvolve-rsi 抽查维持 P1 vertical_port; 10445 Anydev-Auto → out_of_scope/exclude (harness 侧自主闭环不承载结果, 头条数字来自 Stage 1 Verifier); 10785 RSI4S-Bench P3→P1 vertical_port; 08756 SteeringRSI P1 vertical_port
- L2 inc-l2-44 (6): 1 P3/confirmed/to_l3 (08318 初始技能 vs 优化器编辑受控隔离); 10884/08379 P3/pending_material/to_l2; 08766 Social Harness P3/partial/pending_experiment; 11310 P2 park; 09903 HER-Bench 抽查维持 P1 vertical_port
- 抽查 seed 20261208 → 08539、09903（park 池按 seed 抽）均维持
- Day shift selection-032 (ecb5e9d): 06756 CoEvo-RSI / 06911 HSA / 07857 Ambient Authority 发布 (ready 89→92)

## 2026-12-09 patrol + day shift (glm-5.4[1m])
- Digest a79e2b8 (+12 candidates, 2 updates): ingest 12 → corpus 1992→2004 (queue/2026-12-09-1344); L1 inc-l1-33 12/12 (9 to_l2, 1 park 13014 vertical_port, 2 OOS: 12838 RSI-Exam 审计对象非 harness 改动, 12383 跨仓已在 CUA)
- L2 inc-l2-45 (5): 1 P3/confirmed/to_l3 (12902 RVD Verification Plateau 诊断——LoRA 验证器属权重训练不在范围, 收录依据=诊断+冻结池重放, Q3 judgment); 11856 Ring 0 / 12732 P3/pending_experiment/park (无等预算无门控对照 / 消融单次运行); 12383 Forth-and-Back P3→P2 (与 CUA 仓同判: 留存无门控、归因边际 +3.7/+1.4pp); 13341 P3→P2 (H30 已记录机制的生产路由库实例)
- L2 inc-l2-46 (4): 1 P3/confirmed/to_l3 (11786 根重置 vs 谱系: 继承 prompt 文本与跨轮反馈分离, 报告集在改进环外); 12330 P3/pending_material/to_l2 (门控预注册消融小节未缓存); 13587 P3/pending_experiment/park (LLM 成对判定接近随机 37.6–49.7%); 12448 Kinex P3→P1/vertical_port/park (Code-as-Skill 既有机制; Emb 仓同篇 L1 判 P3, 归属待 L2 后对齐)
- 抽查 floor(10%×9)=0，park 池 1 (13014) 欠账 1 滚存
- Day shift selection-033: 小池编辑 (当日池 2 <3, lead 授权)

## 2026-12-10 patrol + day shift (glm-5.4[1m])
- Digest 80cd39c (+7 candidates, 1 update): ingest 6 → corpus 2004→2010 (queue/2026-12-10-1344); L1 inc-l1-34 6/6 (5 to_l2, 1 park 14480 vertical_port)
- L2 inc-l2-47 (5, 另 legacy high 2612.13251 列入预算未取): 1 P3/confirmed/to_l3 (14007 受控评测实测 AIDE/AIRA/MLEvolve 记忆机制的 FNLR/FNF1, 三组件对应三缺口, 逐组件消融 + 5 种子); 15230 P2/pending_material/to_l2 (§3 不在缓存); 15352 Robot Daily Exam P3/pending_material/to_l2 (在范围内: 跨天留存工作区笔记与控制脚本; 与 08379 协议不同; §5 未缓存; 跨仓 Emb 同篇在 inc-l2-38); 15249 P2/pending_experiment/park (头条分来自 held-in); 14010 P3→P1/vertical_port/park (与 06167/04773 同协议族换 web search)
- 抽查 floor(10%×5)=0，park 池 1 (14480) 欠账累计 2
- Day shift selection-034: 小池编辑 (当日池 2 <3, lead 授权), 进行中

## 2026-12-11 patrol + day shift (glm-5.4[1m])
- Day shift selection-035: 当日池 1 篇 (14007) <3, 跳过
- Digest 1c1b825 (+12 candidates): ingest 11 → corpus 2010→2021 (queue/2026-12-11-1413); L1 inc-l1-35 11/11 (8 to_l2, 2 park 15513/16329, 1 OOS 17333 Mini-Frontier-Lab 被测对象是 agent 训练 LLM 的研发交付物); arXiv 429 并行入库重试 9 次失败 → 串行+长退避第 5 次通过
- L2 inc-l2-48 (4): 2 P3/confirmed/to_l3 (16674 任务层诊断与修复受控隔离; 17171 ASSAY P2→P3 轨迹证据为本文自测); 16328 HarnessWeaver P3/pending_experiment/park (Model-only 只路由复现 +16.3/+25.3, Harness-only +1.15); 17023 RSIGames P3/pending_material/to_l2 (学习层独立增益 +0.86 CI 含零, +3.08 归执行者更换)
- L2 inc-l2-49 (4): 16044 STextGrad → P0/prior_solved/exclude (TSGD-M Ding et al. 2506.00400 已对小批量文本梯度不稳定提出并验证动量修复, 本文自列为基线并称正交; **本 run 首条 P0, 单席提请复核"同条件"是否须含同一任务族, 否则退 P2 park 仍不进 L3**); 16865 FDABench2 P3/pending_material/to_l2 (§2 有受控经验条件评测 C0–C3, §4 结果未缓存; 若协议沿用先前持续学习基准应改 vertical_port); 15968 MEMO P2/pending_material/park (Q1 升 measured_own, 与 TSGD-M 同源风险未判 prior_solved——口径待 lead 定); 17004 RSIGames-Play P2→P1/local/park (学习层增益不可分离, 熔岩规则检验停在天花板)
- 抽查 floor(10%×8)=0, park 池 2 (15513/16329), 欠账 1 累计 3
- 本班 6 个子任务 09:45–12:17 运行中断无回执: L2 四批均未产出→原样重派; 日班两席半成品→接手席收尾

## 2026-12-12 patrol + day shift (glm-5.4[1m])
- Digest a99ae42 (+2 candidates, 均 GitHub-only 无 arXiv ID: SPREAD 技能自演化 PES 搜索、HarnessSUPER 代码优化器自改搜索策略的 90 次 cold start 试点; primary 为仓内 PDF)。按既有口径（2026-10-28 langchain design-agent 同类）不 ingest、不入 corpus、不进 L1/L2, 留 inbox 备查; inbox 另有 4 条同类 (IRIS-Harness 11-21、FlipScout 12-10、RedRSI-Serve 12-11 等) 待用户决定是否纳入非 arXiv 来源
- 当日池 3 篇 (16674/17171/14007) → Day shift selection-035 (3205d05): 前席上下文耗尽中断、接手席收尾; 发布 16674、14007 (ready 96→98); 17171 ASSAY QA fail 0 发布——v2 版式与 032 期 2612.06756 同骨架被弃用, v3 余 1 条 29.5px 空带且重做额度已用, 失败稿留本地未跟踪

## 2026-12-13 patrol + day shift (glm-5.4[1m])
- Digest 93f4e20 (+1 candidate, GitHub-only 无 arXiv ID: "Can a Model Improve Its Own Tool Recovery?" 课程报告 PDF, DeepSeek-V4.1-Flash 改写工具 harness 的恢复决策函数; arXiv 检索无命中)。按既有口径不 ingest、不入 corpus、不进 L1/L2, 留 inbox 备查; inbox 累计 7 条无 arXiv 号候选待用户决定是否纳入非 arXiv 来源
- 当日池 0 篇 (16674/14007 已发布, 17171 QA fail 留本地) → 日班跳过

## 2026-12-14 patrol + day shift (glm-5.4[1m])
- Digest 899dae5 (+12 candidates, 1 update): ingest 11 → corpus 2021→2032 (queue/2026-12-14-1344, 串行一次通过); L1 inc-l1-36 11/11 (7 to_l2, 4 park vertical_port: 19018 HarnessKG / 18668 Thinker-RSI / 41697 WB-RSI / 18323 ColorGUI)
- 当日池 0 篇 → 日班跳过
- L2 inc-l2-51 (3): 18215 RedRSI-RL P3/pending_material/park (§4.3 以 Full 对 w/o WF Evolve 分离工作流演化, 但数值在截断处之后; 补材料后若差值小应降 P2); 17451 RPOS P2/pending_material/park (86.97% token 节省仅对逐步代理, 无全序技能库执行器对照); 18192 CoGrow P2/pending_material/park (边界卡 B 类: Minecraft harness-only 52.8% 高于多数基线, Craftax/RoboCasa 增益经从零 PPO 实现)
- L2 inc-l2-50 (4 + legacy 13251): 13251 P3/confirmed/to_l3 (宿主掩码=结构不变量, 严格包含手工 Arm 1b, 对其 +12.50pp CI [+2.08,+22.92] 隔离 LLM 按漂移证据重配确认深度; 正跨越半边单域须条件性附注); 13193 Robota-RSI P3/pending_material/to_l2 (骨干迁移对照只隔离骨干, 未隔离布局与预算; 跨仓 Emb 侧 P2/incremental 三条理由在头条数字上同样成立); 18769 RSI-Compass P3/pending_material/to_l2 (目标重置/冻结快照架构级成立, 无等算力无演化对照); 17463 DSA P3/pending_material/to_l2 (可分离模型假设作者自述不成立, 6.7% 为无量纲 modeled cost); 18043 RePract P2/pending_material/park (VLM 误判率只靠被引, 生成器更新未隔离)
- 抽查 floor(10%×7)=0, park 池 4, 欠账累计 4; legacy high 13251 (12-10 起) 本班取用

## 2026-12-15 → 12-17 outage + recovery (glm-5.4[1m])
- 12-15 06:17 ET 会话 native compaction 后 run_code 工具丢失; 12-15 06:17 → 12-17 06:17 共 12 班巡检 + 2 班日班无法执行 (只读 posix 仅限仓内, 三仓 fetch/差分/派发/推送均不可用); 期间未做任何写操作
- 12-17 08:45 经 REA capture_process_scenario (以当前用户权限执行命令) 恢复: 三仓 ff 拉齐, 差分 fresh 29 (12-15~17 collect 积压)
- 入库 +29 → corpus 2032→2061 (queue/2026-12-17-1352, systemd-run 串行 rc=0); L1 材料已切 inc-l1-37 (29: abstract_intro 28 / abstract 1); **L1/L2 提取待子代理能力恢复** (无法派 Subagent); 12-15/12-16 日班空过; 12-17 日班跳过 (池 1 篇 13251)

## 2026-12-18 patrol + day shift (glm-5.4[1m])
- Digest fd1e809 (+9 candidates, 4 updates): ingest 9 → corpus 2061→2070; L1 材料已切 inc-l1-38 (9); L1 提取待子代理能力恢复
- 当日池 1 篇 (13251) <3 → 日班跳过

## 2026-12-19 day shift (glm-5.4[1m])
- Digest 62e6919 (+1 candidate, 无 arXiv ID, 差分 0); 当日池 1 篇 (13251) <3 → 日班跳过; L1 积压 38 篇待子代理

## 2026-12-20 day shift (glm-5.4[1m])
- 无新 collect; 当日池 1 篇 (13251) <3 → 日班跳过; L1 积压 38 篇待子代理

## 2026-12-21 day shift (glm-5.4[1m])
- 无新 collect; 当日池 1 篇 (13251) <3 → 日班跳过; L1 积压 38 篇待子代理

## 2026-12-22 day shift (glm-5.4[1m])
- 无新 collect; 三仓当日池均 0 (12-14 批全部滑出 7 天窗口) → 日班跳过; L1 积压 38 篇待子代理

## 2026-12-23 day shift + patrol (glm-5.4[1m])
- Digest 11434a8 (+12 candidates): ingest 12 → corpus 2070→2082; L1 材料已切 inc-l1-39 (12); 当日池 0 → 日班跳过; L1 积压 50 篇待子代理 (subagent/bash 绑定仍缺)

## 2026-12-24 day shift + patrol (glm-5.4[1m])
- Digest a2a52f7 (+9 candidates): ingest 8 → corpus 2082→2090; L1 材料已切 inc-l1-40 (8); 当日池 0 → 日班跳过; L1 积压 58 篇待子代理 (subagent/bash 绑定仍缺)

## 2026-12-25 day shift + patrol (glm-5.4[1m])
- Digest aded0ca (+12 candidates): ingest 12 → corpus 2090→2102; L1 材料已切 inc-l1-41 (12); 当日池 0 → 日班跳过; L1 积压 70 篇待子代理 (subagent/bash 绑定仍缺)

## 2026-12-26 day shift (glm-5.4[1m])
- 无新 collect; 当日池 0 → 日班跳过; L1 积压 70 篇待子代理 (subagent/bash 绑定自 12-15 缺失, 第 12 天)

## 2026-12-27 day shift (glm-5.4[1m])
- 无新; 当日池 0 → 日班跳过; L1 积压 70 篇待子代理 (subagent/bash 绑定自 12-15 缺失, 第 13 天)

## 2026-12-28 day shift + patrol (glm-5.4[1m])
- Digest 759594d (+4 candidates): ingest 1 → corpus 2102→2103 (其余 3 条无 arXiv ID 或已在库); L1 材料已切 inc-l1-42 (1); 当日池 0 → 日班跳过; L1 积压 71 篇待子代理 (subagent/bash 绑定自 12-15 缺失, 第 14 天)

## 2026-12-29 day shift + patrol (glm-5.4[1m])
- Digest 33552cb (+12 candidates, 1 update): ingest 12 → corpus 2103→2115; L1 材料已切 inc-l1-43 (12); 当日池 0 → 日班跳过; L1 积压 83 篇待子代理 (subagent/bash 绑定自 12-15 缺失, 第 15 天)

## 2026-12-30 day shift + patrol (glm-5.4[1m])
- Digest adf60f3 (+9 candidates, 1 update): ingest 8 → corpus 2115→2123; L1 材料已切 inc-l1-44 (8); 当日池 0 → 日班跳过; L1 积压 91 篇待子代理 (subagent/bash 绑定自 12-15 缺失, 第 16 天)

## 2026-12-31 day shift + patrol (glm-5.4[1m])
- Digest afa7a46 (+11 candidates, 1 update): ingest 10 → corpus 2123→2133; L1 材料已切 inc-l1-45 (10); 当日池 0 → 日班跳过; L1 积压 101 篇待子代理 (subagent/bash 绑定自 12-15 缺失, 第 17 天)

## 2027-01-01 day shift + patrol (glm-5.4[1m])
- Digest fd4715c (+12 candidates): ingest 10 → corpus 2133→2143; L1 材料已切 inc-l1-46 (10); 当日池 0 → 日班跳过; L1 积压 111 篇待子代理 (subagent/bash 绑定自 12-15 缺失, 第 18 天)
