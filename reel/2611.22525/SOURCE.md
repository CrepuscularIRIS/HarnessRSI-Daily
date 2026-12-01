# 2611.22525 · When Agent Skills Go Stale: Runtime Behavior and Selective Maintenance in Evolving Environments — 数字与主张对照表

- 论文：When Agent Skills Go Stale: Runtime Behavior and Selective Maintenance in Evolving Environments（arXiv 2611.22525v1，2026-11-17）
- 全文材料：research/fulltext/2611.22525.full.txt（**未截断 HTML 全文**，仅本地：含 §1–6、Limitations、Appendix A–E；Table 1–15 按行渲染）
- 初筛记录：batches/inc-l2-31#2611.22525（最新 L2：P3 / confirmed / to_l3，F3/F5，capability；crystallize_executable_capability + diagnose_self_improvement + evidence_gated_retention 锚点；q4 fits）
- 海报：reel/2611.22525/poster.html（1600×1800 浅底竖版，"版本对照账 · 回放检查流程 · 触发器漏斗 · 四策略条 · 成本回本"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 | 八组比较执行节省全部下降、任务贡献七组下降；Opus 三组负迁移 | §3.1、Table 1 |
| 导语 · 机制 | 从成功执行构造检查、复用前回放（零模型调用）、验证差异、只修受影响内容、不过就重建、再不过保留；不给变更说明 | 摘要、§1、§4.1 |
| 头部 · .895→.781 | TB-2 Opus W1 无技能 .895 → 陈旧技能 .781（−11.4pp）；ScienceWorld Opus 1.000→.870、步数 19.3→26.8（−38.9%） | Table 1 |
| 头部 · +67pp / −37% | IRS Haiku 缓存式 .305→.975（+67.0pp）；ScienceWorld 步数 25.6→16.1（−37%） | §4.2 Table 4、Appendix E.1 |
| 头部 · 17/51 · 2/62 | 回放标记 51 个标注冲突中的 34 个、验证支持 28（漏检 17）；62 个等价变化对照标记 7、验证放过 2（不必要修复） | Appendix D.4 Table 12 |
| 头部 · 21–42 次 | 相对退役回本 21.2–41.9 次；相对继续用陈旧态 39–105 次 | Table 5、Appendix E.2 |
| Table 1 八行 | W0 / W1 任务 No→技能（ΔU）、成本节省 S、L_U 全部逐格 | Table 1（cache-heavy） |
| 三个结局 | AppWorld 仍正但节省变小；IRS 省回合却低于无技能；ScienceWorld 两头都坏 | §3.1 |
| 缓存式 vs 程序式 | TB-2 Opus 多丢 +22.9 [+11.0,+36.1]、IRS Opus +18.7 [+10.2,+27.8]；W0 节省 66.5% vs 34.9%；IRS Opus 程序式 +6.2 / 缓存式 −12.5；AppWorld / ScienceWorld 差异消失 | §3.2、Table 2、Table 8 |
| 同一状态两模型 | IRS 缓存式：Opus .856→.731（−12.5；回合 10.3→7.8，24.6%）；Haiku .046→.305（+25.9；回合 12.3→7.0，43.1%）；绝对 73.1% vs 30.5%；Haiku 四基准两写法相对基线全正 | §3.3、Table 1、Table 7 |
| 读了 ≠ 用了 | Opus 7/73（Proc 5/43 · Cache 2/30）vs Haiku 36/80（Proc 14/41 · Cache 22/39）检查后仍写旧字段；表单内配对 ΔAcc +24/+68、ΔTurns +6.2/+10.4（Opus），+9/+3、+7.1/+6.5（Haiku）；无技能旧字段写入 Opus 3/50、Haiku 7/50 | §3.4 Table 3、Appendix C |
| 更省跟着更差 | Opus cache：20 条不检查贡献 −16.7pp / +37.1pp；30 条检查贡献 +4.2 / −12.5；检查跑多 2.2 回合 | Appendix C |
| 流程图 ①–⑧ | 构造（路径 / 命令 / 标识符 + 成功执行操作；W0 复跑去抖；零模型调用）→ 回放得 D_t → 空则原样复用 → 验证（简单冲突 profile 直定位；其余 Opus 3 采样 ≥2）→ 修复（先于重建）→ 验证门（表现 ≥ min(健康,陈旧) 且成本 ≤ 健康；回退门 1 SE 内）→ 替换 → 下次复用前再回放；拒绝 → 重建（不见陈旧态）→ 再过门 → 否则保留 | §4.1、Appendix D.1–D.2、Figure 2 |
| 检查记环境属性 | IRS 用合成占位输入记录写入落点；验证与报告评估不相交，留出只给评估器 | §4.1、Appendix D.1、Table 11 |
| 回放时间 | 中位 0.2–4.3 秒：IRS 1.2s、AppWorld 0.2–0.3s、ScienceWorld 3.6–4.3s；TB-2 未计时 | §4.3、Table 15 |
| 触发器漏斗 | 程序式 22/15/9、缓存式 29/19/19、合计 51→34→28；对照 62/7/2；17 漏检为字节级变化；IRS 验证接受全部 10 个字段冲突、拒绝 4 个字段名未变修订；AppWorld 原环境 51 任务零标记 | Appendix D.4 Table 12 |
| TB-2 收场 | 55 次触发：40 修复 / 9 重建 / 6 保留；IRS 20 组合 17 修复（12 首次即过）、3 重建；ScienceWorld 程序式修复被拒（评估 .561）、重建 1.000 / 16.1 步 | Appendix E.1 |
| 四策略条 | Haiku IRS cache .305/.975/.942/.975；Haiku TB-2 cache .561/.649/.610/.649；Opus IRS cache .731/.981/.987/.981（回合 Rebuild 1.8 vs Selective 3.8）；Haiku AppWorld proc .627/.569/.569/.569，配对区间 [−21.6,+9.8] | Table 13、Table 14 |
| 成本与回本 | K_sel 91.1–151.1K；验证 19–20K；修复 58.6–142.8K vs 重建 133.6–197.9K（1.24–2.28×）；Table 5 四行；18/20 与 15/20 组合省 token；n* = K_sel/(G_∅−G_sel) | §4.3、Table 5、Appendix E.2、Eq. 6 |
| 读法边界 | 单一 Claude 家族（Opus 4.7 构造 / 验证 / 修复 / 重建）；每转换改一处、一次维护事件；IRS / AppWorld / ScienceWorld 每条件一次运行、TB-2 多数一次个别至九次；两次独立 Haiku 修复均值差 .015；无退役分支（AppWorld 程序式三策略 .569）；17/51 盲区与适配器；SkillGuard / Ratchet | Limitations、Appendix A.1、A.3、E.1、§5 |

## 海报中的示意元素
- 流程图（①–⑧ 两泳道 + 底部拒绝分支条）为示意：按 §4.1 / Appendix D 的步骤顺序绘制，不对应原文 Figure 2 的版式。
- 触发器漏斗条与四策略条按各自总数 / 卡内最大值线性映射，长度为示意，数值为原文。
- 同一状态两模型的 .856→.731 / .046→.305 大字来自 Table 1 IRS 行。

## 未上海报但核对过的相关数
- Table 7（程序式）八行：TB-2 Opus W1 .895→.974（+7.9）；ScienceWorld Opus 1.000→.859（−14.1）、步数 −47.7%；AppWorld Haiku +15.7。
- Table 14 其余行：Opus proc Δperf −0.9 [−2.6, 0.0]、成本节省 +26.4 [+2.1,+56.0]；Haiku cache TB-2 +8.8 [+2.6,+17.1]；ScienceWorld 成本 +17.1 / +17.3。
- Table 10 检查率按表单：Opus Cache 8949 表 0/10、W-4 3/10。
- Appendix E.2：ScienceWorld 重建覆盖 30/41 变体（Table 13 § 标注）。
