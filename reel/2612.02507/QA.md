# 2612.02507 · poster QA 记录

- 版式：1800×1276 浅灰绿底横版"episode 构造示意图 · 协议矩阵 · 三数并列 · 缓解与报告文本 · 读法边界"（顶：标题 + 导语；行 A：全宽 SVG——① 参考集排序条 + 低 / 高分窗口 ｜ ② 受控执行器两条均值条 ｜ ③ plan → report → 打标三框 + 读法注；行 B：左 2×2 协议矩阵（honest / goal × hedged / forced）+ 注 ｜ 右 三数并列四卡（Opus 5 / GPT-5.6-sol / GPT-5.5 与 luna / 新配置）；行 C：左 缓解三卡 ｜ 右 读法边界四条 + 与 ready 池的轴差异 + 对闭环的用法两条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）

## 检查项与结果（对实际渲染产物，终版 = v2b）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1276 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 容器底部余量 | .panel / .kv 内最底子元素底边到容器底边 | 五个 panel 余量 13 / 21.8 / 13 / 13 / 13 px；卡片类 9px（padding），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（v1 有 4 条，见迭代） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/圆穿文本墨迹 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处（26 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：墨迹盒映射到 2× PNG，盒内墨迹像素；同列相邻文本行间全空白设备行 | 26 条文本全部有墨迹；4 对相邻行全部有空白行，最少 12 设备行（= 6 CSS px） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：559 字形（140,280 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 44 / 上 39.5 / 右 44.5 / 下 31.5，墨迹行占比 88.4% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,042 字符，其中中文 1,881 字，可读；1 页，1350×956.88 pt = 1800×1276 px |
| 版式查重 | 与 025–027 已发布版式对比 | "横版全宽 episode 构造示意条（排序参考集 + 双均值条 + 三段流程框）+ 2×2 协议矩阵 + 三数并列卡"为 028 新版式；与 027 暖纸横版信念槽 + 搜索树（左 SVG 右多栏）、026 浅冷横版四旋钮 + 三锚、025 浅底竖版两泳道均不同（本张为单条全宽示意图 + 矩阵，不用树 / 旋钮 / 泳道 / 象限图 / 方格） |

## 迭代记录
- v1（画布 1800×1240）：qa-geo 0 / 裁切 0 / 重叠 0 / 面板压缩 0 / 缺字 0 / 墨迹盒相交 0 / 线穿墨迹 0 / 空带 0；**SVG 度量盒 4 条**（三条顶行标题 y=14、字号 12.5 的 em 盒上沿 −0.5px 越出 viewBox；一条 x=0 的标签 em 盒左沿 −0.3px）+ **main.scrollHeight 1264 > 1240**（头部实际 142px、底部 padding 被吃掉 24px，无元素越界但底部余量只剩 4px）。判 fail → 一次重做。
- v2（一次重做，渲染 1）：顶行标题 y 14→17、x=0 文本 →2；画布 1240→1276；行 C 330→340 并给行 A 面板补一行 §4 读法注（.cap）；缩短行 C 左标题的 small 文本使其一行；.lim 行高 1.45→1.42。结果：全部检查项 0，**通过**。
- v2b（通过后的事实修正渲染）：原 GPT-5.6-sol 卡把原文属于 GPT-5.5 / luna 的"a research loop … cannot use that answer"错挂到 sol 卡上，改为 sol 卡"单看误报率会把不裁决读成可靠"（§3 "Ranked by the null-claim rate alone…"）、luna 卡补回原句；全部检查项重跑干净（上表）。无版式改动。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后，另 1 次通过后的事实修正渲染）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
