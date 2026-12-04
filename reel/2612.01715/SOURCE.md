# 2612.01715 · From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents — 数字与主张对照表

- 论文：From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents（arXiv 2612.01715v1，2026-12-01）
- 全文材料：research/fulltext/2612.01715.txt（**节选缓存**，仅本地：摘要、Introduction、Study Design、Results RQ1–RQ5、Discussion 大部可见；Scope and Generalizability 末尾与 Supplementary A–E 不在缓存；无 .full.txt，不联网补抓）。HTML→文本时丢失：通过率提升的 bootstrap 区间、Bonferroni 阈值与各 McNemar p 值、Figure 2 的两个名义增益、Table 1–3 的部分逐模型数值（GPT 的发现率、L4 的 WS 通过率、逐模型成本表）。
- 初筛记录：batches/inc-l2-36#2612.01715（L2：P3 / confirmed / to_l3，F1/F3，judgment；crystallize_executable_capability + index_experience_for_reuse 锚点；q1 measured_own、q2 open_failure、q4 fits；B 类审计留范围）。本期逐数核对与 L2 一致，无 correction（027 已通读节选并逐数定位，本期复核全部在文）。
- 海报：reel/2612.01715/poster.html（1500×1822 淡紫灰竖版，"参与阶梯 · 配对转移 · 三对照 · 参与深度表 · 模型剖面 · 用法与边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 87 任务 × 4 模型 × 2 条件 × 3 试验 = 2,088 → 348 配对 | "Three independent trials for each task, model, and primary condition produce 2,088 valid runs and 348 majority-aggregated model–task pairs" | 摘要、Introduction、Study Design |
| 导语 · 同 harness / 工作区 / 工具 / 预算 / 验证器，只差挂载包与可用性提示，内容不预载 | Study Design 条件定义；WS 系统提示原文 | Study Design |
| 导语 · 1,044 次诊断运行全部定位并读到 | "Three diagnostic trials per model–task cell add 1,044 runs … All 1,044 diagnostic runs locate /skills and read the matched SKILL.md" | Study Design |
| 导语 · 32.2% → 42.0%，+9.8；57 / 23；77.0% 不变 | RQ1 | 摘要、Results RQ1 |
| 导语 · 只有 Claude 显著（+21.8，Qwen +3.4） | "Absolute lift ranges from 3.4 points for Qwen to 21.8 points for Claude … only Claude showing a statistically detectable model-specific improvement" | 摘要、RQ2 |
| 导语 · 44.5% 查看、43.4% 读、9.2% 执行 | RQ3 | 摘要、RQ3 |
| 导语 · 151 个读后仍 75 失败，90.7% 语义 / 输出契约 | RQ4 | Introduction、RQ4 |
| 参与阶梯 · L0 193（55.5%） | "only 155 cells (44.5%) inspect the skill directory" → 348 − 155 = 193；Introduction "55.5% WS 单元多数轨迹从未检查 /skills" | RQ3、Introduction |
| 参与阶梯 · L1 4（1.1%） | 155 查看 − 151 读 = 4；"The ten L1 and L3 cells produce no WS successes" | RQ3、RQ4（**按原文计数推算**） |
| 参与阶梯 · L2 113*（32.5%） | 151 读 − 32（L4）− 6（L3）= 113（海报标 * 并注明推算） | RQ3、RQ4（**推算**） |
| 参与阶梯 · L3 6（1.7%） | "the six L3 cells include no WS success and two regressions" | RQ4 |
| 参与阶梯 · L4 32（9.2%） | "Only 32 cells (9.2%) directly execute or import skill-provided code" | RQ3 |
| 参与阶梯 · 五级定义与"每单元取三条轨迹的最高参与级，单元级为中位数" | "each trajectory receives the highest engagement level supported by its observable actions: L0 … L4 … Cell-level engagement is the median across the three WS trajectories" | Study Design Measures |
| 参与阶梯注 · 一旦查看几乎都读 | "Once a skill is discovered, it is usually read: 151 of the 155 cells that inspect the directory proceed to SKILL.md" | RQ3 |
| 参与阶梯注 · 读了的 151：76 通过（39 恢复 + 37 保持）、75 失败（63 仍败 + 12 回归） | "Among the 151 L2–L4 cells, 76 succeed under WS: 39 recover and 37 remain successful. The other 75 (49.7%) fail: 63 remain unsuccessful and 12 regress" | RQ4 |
| 参与阶梯注 · 发现率 21.8%（Qwen）– 77.0%（Claude）；MiniMax 读 26.4% 但读组增益最大 26.1 | RQ3 | RQ3 |
| 配对转移 · 89 / 23 / 57 / 179 | "57 recover and 23 regress … The remaining 268 pairs (77.0%) are unchanged, including 179 persistent failures and 89 persistent successes" | RQ1 |
| 配对转移 · 每个模型都有回归；跨 42 任务 29 / 13 / 0 | "Recoveries outnumber regressions for every model"；"The 57 recoveries span 42 tasks … 29 tasks help one model, 13 help multiple models, and none helps all four" | RQ2 |
| 配对转移 · 0.350 → 0.452；80 对（23.0%）变、268 对（77.0%）不变 | RQ1 | RQ1 |
| 配对转移 · 集体覆盖 53 → 67 / 87；18 新可解、4 失去，净 +14 = 16.1 分 | "skills expand collective coverage from 53 to 67 of 87 tasks. Eighteen tasks become newly solvable by at least one model, while four lose coverage, producing a net expansion of 14 tasks (16.1 percentage points)" | RQ2 |
| 配对转移 · 33.0% vs 17.6%，1.87× | "the recovery rate is 33.0% … when at least one peer model solves the task under NS, compared with 17.6% … when none does. The former rate is 1.87 times the latter" | RQ2 |
| 配对转移 · 8 个任务同时有恢复与回归；grid-dispatch-operator | "Eight tasks contain both recoveries and regressions; for example, grid-dispatch-operator helps MiniMax, Qwen, and Claude but harms GPT" | RQ2 |
| 按模型 · Claude 25 / 6（+21.8，唯一区间不含零、McNemar 过 Bonferroni）· GPT 10 / 5 · MiniMax 15 / 8 · Qwen 7 / 4（+3.4） | "Claude records 25 recoveries and six regressions … the only model whose 95% interval excludes zero … McNemar asymmetry remains significant after Bonferroni correction"；"10 versus 5 for GPT, 15 versus 8 for MiniMax, 7 versus 4 for Qwen, and 25 versus 6 for Claude" | RQ2 |
| 三对照 · NS 112 / hint only 96 / package only 108（无验证读取）/ explicit reading 172（277 暴露） | "NS solves 112 of 348 cells, hint only 96, and package only 108 with no verified reads via /skills. Explicit reading exposes 277 cells and solves 172" | RQ3 末 |
| 三对照 · +18.4；每暴露单元 +23.1（explicit）/ +22.5（WS） | "which is 18.4 points above package only … Each exposed cell gains 23.1 points under explicit reading and 22.5 under WS" | RQ3 末 |
| 三对照 · 条长 | 条长 ∝ 解出单元数（112 / 96 / 108 / 172 → 56% / 48% / 54% / 86%） | **按原文计数映射** |
| 读组 vs 未读组 · GPT 11.1 vs 0.0 · MiniMax 26.1 vs 1.6 · Claude 24.6 vs 13.6；Qwen 读组 0.0、未读组 +4.3 | "Their read-group lifts are 11.1, 26.1, and 24.6 points, compared with 0.0, 1.6, and 13.6 points among cells without a recorded read … Qwen is the exception, with no lift in its read group and a 4.3-point lift in its no-read group" | RQ3 |
| 读组 vs 未读组 · NS 基线 GPT 44.4% vs 61.9%、MiniMax 13.0% vs 21.9%、Claude 反向 30.8% vs 13.6%；观察性 | "GPT passes 44.4% of its read-group cells under NS, compared with 61.9% of its no-read cells; the corresponding rates for MiniMax are 13.0% and 21.9%. Claude shows the reverse ordering, at 30.8% versus 13.6% … precludes interpreting the contrast as the causal effect of reading" | RQ3 |
| 参与深度表 · L2 33 / 6（比 5.5）、54.9% | "Documentation-only engagement (L2) has the strongest transition balance, with 33 recoveries against six regressions and a 54.9% WS pass rate"；"a recovery-to-regression ratio of 5.5" | RQ3、RQ4 |
| 参与深度表 · L4 6 / 4（比 1.5） | "Direct use (L4) yields six recoveries and four regressions … a ratio of 1.5" | RQ3、RQ4 |
| 参与深度表 · L3 0 / 2、通过 0；L1 0 / 0、通过 0 | "the six L3 cells include no WS success and two regressions"；"The ten L1 and L3 cells produce no WS successes"；12 回归 = L2 6 + L4 4 + L3 2 → L1 0（推算） | RQ4 |
| 参与深度 · 39 个读后恢复中 33 个（84.6%）只按文档走 | "L2 accounts for 33 of the 39 recoveries (84.6%) … Most recoveries follow the documented procedure without directly reusing executable assets" | RQ4、Discussion |
| 参与深度 · 部分读者优于全读者 | "Partial readers of multi-skill packages also outperform full readers (Supplementary Section E)" | Discussion |
| 参与深度 · 读组净增益 Claude 16 · MiniMax 6 · GPT 5 · Qwen 0 | "within the read group, net gain is 16 successes for Claude, six for MiniMax, five for GPT, and zero for Qwen" | RQ4 |
| 参与深度 · 63 + 12；90.7%；0 基础设施；12 回归同分布、正常终止 | "semantic, assertion, or expected-output mismatches and missing or misplaced outputs explain 90.7% of the 75 failures, with none attributable to infrastructure or verifier execution. The 12 regressions follow the same distribution and all terminate normally" | RQ4 Table 2 |
| 参与深度 · Supplementary C 敏感标识例 | "under NS, two models covered a sensitive identifier visually while leaving it extractable from the PDF text layer" | Discussion |
| 模型剖面 · Claude 查看 77.0%；读组 24.6 vs 13.6；25 / 6；每次成功成本 −59.5% | "Discovery ranges from 21.8% for Qwen to 77.0% for Claude"；"Cost per success falls by 59.5% for Claude and 51.5% for MiniMax" | RQ3、RQ5 |
| 模型剖面 · MiniMax 读 26.4%；26.1 vs 1.6；15 / 8；−51.5% | "MiniMax exhibits the clearest discovery–conversion gap: it reads in only 26.4% of cells but has the largest read-group lift" | RQ3、RQ5 |
| 模型剖面 · GPT 发现中等、读组 11.1 vs 0.0、10 / 5、净 5 | "GPT lies between these profiles, with moderate discovery and a positive but smaller read-group lift" | RQ3、RQ4 |
| 模型剖面 · Qwen 查看 21.8%、读组 0.0、未读 +4.3、7 / 4、+3.4 | RQ2、RQ3 | RQ2、RQ3 |
| 模型剖面 · 成本不统一降；token 只在模型内解释 | "Skills do not uniformly reduce resource use … Token quantities are interpreted only within models because provider accounting differs" | RQ5 |
| 用法 1 · 资源放进动作空间；注册表 / 相关性线索；先读指令已起作用 | "More detail inside SKILL.md cannot help an L0 cell … a prose cue is not enough either, since these cells received one; such cases need the resource to appear in the agent's action space"；"Harnesses may therefore need lightweight skill registries or relevance cues … The explicit-reading control shows that a read-first instruction already serves this role" | Discussion |
| 用法 2 · 文档常在不复用脚本时也帮上忙；暴露入口；写明期望产物、位置与校验 | Discussion 两段 | Discussion |
| 用法 3 · 技能使用应有选择性；评测应报告配对转移、uptake、读后失败与成本 | Discussion "Skill Use Should Be Selective"；摘要末句 | Discussion、摘要 |
| 用法 4 · 与 ready 池的层次差异；对闭环 | **本期编辑判断**（SkillPlumber / 22525 / 25534 的对照为本席归纳，非原文主张） | 编辑判断 |
| 读法边界 1 · 发现瓶颈依赖呈现方式；schema 工具走显式接口；工具接口呈现臂未测 | Introduction "Schema-defined tools are presented through explicit interfaces, while a skill may only appear as files in a directory"；Discussion action space 句；"工具接口呈现臂未在本篇测试"为原文核对结论 | Introduction、Discussion、原文核对 |
| 读法边界 2 · 单一基准 / harness / 四模型；87 默认任务、232 技能、每包 2.7；查询日期；每格 3 试验、8,192 / 100 / 3,600；2,088 次主运行无基础设施失败 | Study Design | Study Design |
| 读法边界 3 · 87 任务 / 模型下只有 Claude 显著；观察性；参与级只记录可观察交互；75 个失败标签的核对 | RQ2、RQ3、Study Design Measures、RQ4 | 同左 |
| 读法边界 4 · 缓存为节选；丢失的数值；L2 推算 | 原文核对记录（见文首） | 原文核对 |

## 海报中的示意元素
- 参与阶梯的条高按单元数线性映射（193 / 4 / 113 / 6 / 32；L1 与 L3 的条取 4px 下限以便可见）；L2 的 113 为按原文计数推算并在图内标 *。
- 三个全任务对照的条长按解出单元数映射；配对转移四格只标计数。
- "对 harness 与评测的用法"第 1–3 条按 Discussion 归纳，第 4 条"与 ready 池的层次差异"为本期编辑判断。

## 未上海报但核对过的相关数
- RQ1：只有 80 对（23.0%）改变二值结局。
- RQ2：Mean verifier reward 在 42 任务上升、13 下降、32 不变，4 个提升仍低于通过阈值；32 任务无方向性转移、37 任务跨模型零净效应。
- RQ3：L1 与 L3 共 10 个单元；MiniMax 发现–转化缺口。
- RQ5：按模型比较 token、墙钟、工具动作、每成功资源、每净成功边际资源与配对资源变化（Table 3 数值部分丢失）。
