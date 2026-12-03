# 2612.02442 · Freehand: The Bitter Lesson Comes to Agent Harnesses — 数字与主张对照表

- 论文：Freehand: The Bitter Lesson Comes to Agent Harnesses（arXiv 2612.02442v1，2026-12-01）
- 全文材料：research/fulltext/2612.02442.txt（**节选缓存**，仅本地：摘要、Introduction、How Harnesses Shape Agents、Freehand、Experiments、Ablations and Mechanism Analysis（scale comparison 段截断）、Conclusion、Impact Statement 可见；§5.4 超时例子只在引言转述；Appendix A–H 不在缓存；Pi 的阈值压缩数值等行内符号丢失；无 .full.txt）
- 初筛记录：batches/inc-l2-36#2612.02442（L2：P3 / confirmed / to_l3，F1/F5，judgment；search_agent_architecture + diagnose_self_improvement 锚点；q1 measured_own、q2 challenges_barrier、q4 fits；B 类 harness 评测/设计审计，按方法与结论留范围）
- 海报：reel/2612.02442/poster.html（1600×1800 深炭底竖版，"八家预设清点表 · 三个杠杆 · 同回路消融象限图 · 11 设置对照条 · 成本来源 · 读法边界"）

## 海报逐项对照

| 海报位置 | 内容 | 来源 |
|---|---|---|
| 导语 · 三类预设 | A1 提示规定方法；A2 工具套件与超时固定行为；A3 阈值压缩决定记住什么；对弱模型是拐杖、对前沿模型是牢笼 | 摘要、Introduction |
| 导语 · 一条规则 | shell + 可编辑 transcript.json + 每轮一行资源仪表 | 摘要、Freehand 节 |
| 导语 · +5.1 / −49% | 11 设置全部高于每家第一方 harness，平均 +5.1 分、成本低 49% | 摘要、Experiments Main Results |
| 导语 · 消融两句 | 去自管理准确率不变、成本 +7% / +19%；装回 Codex 提示 + 工具 −3.8 / −2.5 分、成本 +68% / +53% | Ablations and Mechanism Analysis |
| 清点表 · Codex | 3.3K 词、rg 优先、并行读 / 调用批处理、针对性测试；23 个入口 / 15.1K token；90% 窗口触发自动摘要 | How Harnesses Shape Agents、Table 1 |
| 清点表 · Gemini CLI | 3.9K 词、Research–Strategy–Execution、Plan–Act–Validate、第 30 轮起 LLM 循环检查器；16 工具 / 9.5K；阈值压缩 + 256 KiB 以上历史工具响应掩蔽 | 同上 |
| 清点表 · Claude Code | 先读后改、优先专用工具、子代理委派标准、system-reminder；22 工具 / 8.5K；接近上限自动摘要 + 历史工具输出清理 | 同上 |
| 清点表 · DeepSeek Harness | 并发子代理 / fork、先读后改、3 / 5 / 8 次相同调用后提醒；34 工具（含 7 个编排）/ 6.5K；工具输出 >8,192 字符剪中段、80% 压力触发摘要留 16% 尾 | 同上 |
| 清点表 · OpenCode | 1.5K 词、优先专用工具、apply_patch、改后验证；10 工具 / 5.2K；输入溢出时摘要留尾 | 同上 |
| 清点表 · Pi | read / edit / write 用法规定；4 工具 / 1.2K；阈值触发自动摘要（数值丢失） | 同上 |
| 清点表 · Freehand | 200 词描述性提示；1 个 bash(command, timeout_s?) / 0.35K；历史为可编辑 transcript.json | Freehand 节 |
| 清点表注 · 334 次轮询 | 30 秒固定超时使一次 TB4 运行把一次等待变成 334 次轮询，成本十倍于自设超时的代理 | Introduction（转述 §5.4） |
| 清点表注 · Copilot CLI / Aider | 受检但细节在 Appendix A | How Harnesses Shape Agents（Appendix A 不在缓存） |
| 杠杆 A1 | 只描述运行循环、接口、上下文编辑能力与仪表字段；不注入运行时提醒 | Freehand 节 Descriptive 200-word prompt |
| 杠杆 A2 | 单一 bash 原语，模型自设每条命令时长，写脚本 / 自建工具 | Freehand 节 Single bash primitive |
| 杠杆 A3 | transcript.json 用供应商原生消息格式；可 base64 插入截图看图；每轮后一行状态：轮次、上下文大小、累计 token 与费用、用时 | Freehand 节 Direct context self-management |
| 象限图 · 四个点 | 去自管理：ALE +0.2 pp / +19%，TB4 −0.3 pp / +7%；装回 Codex 提示 + 工具：ALE −3.8 pp / +68%，TB4 −2.5 pp / +53% | Ablations, Figure 4, Appendix E |
| 象限图注 | 点位置按原文百分比线性映射（示意）；两轴零点 = Freehand | 原文数值 + 本张映射 |
| 图下读法 | ALE 67.5→67.7、TB4 57.1→56.8，成本 $1.92→$2.28 / $3.12→$3.35；装回 Codex：ALE 67.5→63.7、TB4 57.1→54.6；能力增益来自策略 + 执行自由，自管理只在长任务省成本；A1 / A2 未分开 | Ablations（原文口径：w/o Self-Management 67.7 vs 67.5、56.8 vs 57.1；成本 $2.28 vs $1.92、$3.35 vs $3.12） |
| 11 设置对照条 · 设置 | TB4 63 任务、TB-Science 70、ALE 105、OSWorld 2.1 108、AutomationBench 600；Gemini 4 Carbon 只跑 TB4；钉最新默认版、同容器与官方验证器；191 轮（2–5 轮 / 基准），Freehand 轮间 SD 0.2–4.0 | Experiments Experimental Setup |
| 对照条数值 | 十设置均值：Freehand 63.2% / $3.23 / 31.7 min；Pi 59.3 / $4.49 / 36.5；第一方 58.4 / $6.70 / 33.0；DeepSeek Harness 57.4 / $12.76 / 35.1；OpenCode 56.8 / $5.16 / 32.0 | Experiments Main Results, Figure 3, Table 2 |
| 对照条注 | 条长 = 准确率占 Freehand 的比例；成本为统一目录价每任务；时间为归一化净运行时 | 原文 + 本张映射 |
| 对三家第一方 | +5.1 分、−49%（$3.73 vs $7.34，每设置 30–74%）；最大 +7.9 / +7.6 / +7.0；OSWorld 2.1 无 GUI 工具：Astra 76.2% / $3.96 / 12.0 分，Opus 80.1% / $2.09 / 15.5 分 | Experiments Main Results |
| 对第三方与 bash-only | vs Pi：TB4 +6.0 / +4.8、成本低 20–35%、十设置均值低 28%；vs DeepSeek Harness：+2.3–+10.9（均 +5.8）、成本低 18–86%；vs mini-swe-agent：TB4 +3.5、成本低 26%（$3.12 vs $4.21）；配对置换检验与两级聚类 bootstrap 显著（Appendix G） | 同上 |
| 成本来源 · 静态前缀 | 5.2K–15.1K → 0.35K（93–98%）；累计输入 −44%–−91%：OSWorld Astra 12.66M→1.11M、ALE Astra 2.70M→0.59M、TB4 Astra 3.32M→0.99M | Ablations Sources of Cost Reduction, Table 1 / 5 |
| 成本来源 · 自管理按长度 | AutomationBench（14 轮）99.8% 任务不动历史、零管理开销、token −51–67%；TB-Science Opus 24.54M→8.92M（−64%） | 同上 |
| 读法边界 1 · 低阶模型反转 | "with lower-tier models the first-party harnesses win again"；交叉点位置为第一条未来工作；scale comparison 段截断 | 摘要、Conclusion、Ablations |
| 读法边界 2 · 三个前沿家族、高努力；A1/A2 捆绑；2–5 轮 | 同海报 | Experiments、Ablations |
| 读法边界 3 · 无跨任务闭环 | 记忆是会话内 transcript.json；安全边界留给环境 | Freehand 节、Impact Statement、L2 范围核对 |
| 读法边界 4 · 比较口径 | 第一方钉最新默认版；统一目录价；归一化净运行时（Appendix H 5 路 lockstep） | Experiments Experimental Setup |
| 读法边界 5 · 缓存与 L2 记法 | Appendix A–H 不在缓存；L2 facts 把十设置均值（63.2 vs 58.4，$3.23 vs $6.70）与十一设置对第一方（+5.1，$3.73 vs $7.34）并写成一句 | 原文核对记录 |
| 读法边界 6 · 与 ready 池关系 | MetaAct（typed guard 才归零）、Measure Then Revise（路由器 ≈ 统一 medium）、冻结条款；"预设 × 模型强度"轴池内无同类 | 本期编辑判断（selection-027） |

## 海报中的示意元素
- 象限图为示意：横纵坐标按原文百分比线性映射（8 px / 1% 成本；28 px / 1 pp），四个点为原文数值；象限底色与"更贵，且不变好 / 又贵又差"为本张标注。
- 对照条长度按原文准确率占 Freehead 的比例映射；成本与时间为原文数值。
- "与 ready 池的关系"为本期编辑判断，不是原文主张。

## 未上海报但核对过的相关数
- Experiments：对 DeepSeek Harness 的两个例子——TB-Science Astra +10.9 pp（$7.71 vs $56.56）、OSWorld Astra +9.4 pp（$3.96 vs $19.58）。
- Ablations：AutomationBench 2 轮，Freehand +4.7 / +6.5 pp、成本 −30%–−37%（零上下文编辑）。
- Ablations：去自管理后累计输入 +56%（0.92M vs 0.59M）/ +41%（1.40M vs 0.99M）；装回 Codex 后输入 0.59M→1.33M / 0.99M→2.11M。
- 清点：Gemini CLI 的 Plan–Act–Validate 循环；Codex 有状态 exec_command / write_stdin、goal tracking、view_image。
