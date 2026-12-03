# 2612.02442 · poster QA 记录

- 版式：1600×1800 深炭底（炭绿纸面、琥珀 / 薄荷强调）竖版"八家预设清点表 · 三个杠杆 · 同回路消融象限图 · 11 设置对照条 · 成本来源 · 读法边界"（顶：标题两行 + 导语；行 A：八家 harness × A1 / A2 / A3 清点表 + 334 次轮询例；行 B：三个杠杆卡（交还 A1 / A2 / A3）；行 C：同回路消融象限图 SVG + 读法 ｜ 11 设置对照条 + 对第一方 / 对第三方两卡；行 D：成本来源两卡 ｜ 读法边界六条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）+ assets/qa_lever_slack.js（三个杠杆卡的底部余量，render_poster.js 的选择器不含 .lever）

## 检查项与结果（对实际渲染产物，终版 = v2c）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1800 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 容器底部余量 | .panel / .kv 内最底子元素底边到容器底边；.lever 另用 qa_lever_slack.js | 五个 panel 余量均 13px；三个杠杆卡 39 / 21.5 / 21.5px；卡片类最小 9px（padding），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（v1 有 8 条，v2 有 2 条，见迭代） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/圆穿文本墨迹 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处（18 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：墨迹盒映射到 2× PNG，盒内墨迹像素；同列相邻文本行间全空白设备行 | 18 条文本全部有墨迹；4 对相邻行全部有空白行，最少 18 设备行（= 9 CSS px） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：575 字形（150,016 字节），缺字 0（v1 的 U+21A9 "↩" 缺字 1 → 改为文字标签） |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素（阈值 24：卡片底 #222c29 与页面底 #1a2220 差 27，计为墨迹），墨迹包围盒内部 ≥24px 空带 | 0 条（v1 有 1 条 59.5px：标题一行却按两行预留 90px，见迭代） |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 49.5 / 上 44 / 右 50.5 / 下 60.5，墨迹行占比 88.1% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,858 字符，其中中文 1,608 字，可读；1 页，1200×1350 pt = 1600×1800 px |
| 版式查重 | 与 024–026 已发布版式对比 | "深炭底竖版清点表 + 三杠杆卡 + 象限散点图（Δ成本 × Δ准确率）+ 对照条"为 027 新版式；与 024 深蓝竖版账本区间图（横向区间条）、025 浅底竖版两泳道回放 + 漏斗、026 深底横版预算地图散点 + 柱图均不同（本张主图为四象限 Δ 图，不用区间条、泳道或预算地图） |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 面板压缩 0；**缺字 1**（U+21A9 "↩" 不在 Noto CJK 子集）；**SVG 度量盒 8 条 + 墨迹盒相交 3 条 + 圆穿墨迹 2 条**（象限图原点附近两个"去自管理"标签与"Freehand 所在"互相重叠，"装回 Codex"两行标签右越 viewBox 36 / 24px 且行距过密）；**空带 59.5px**（标题一行却按两行预留 90px）；SVG 文本像素实检 3 对相邻行无空白（右下象限底色 .18 透明度像素差 82 > 阈值 80 被判为墨迹）。判 fail → 一次重做。
- v2（一次重做，渲染 1）："↩" 改为"交还 A1 / A2 / A3"文字标签；标题加 <br> 成两行；象限图重排（viewBox 700→760 宽，x 轴刻度标签移到底部，原点标签左置，"去自管理"两标签一上一下分开，"装回 Codex"两行标签拆两行并左右分置）；右下象限底色 .18→.14（像素差 74 < 80）。结果：svgIssues 2（"又贵又差" em 盒与"装回 Codex 提示 + 工具"接触 2px；该标签两行行距 14px em 盒重叠 3px）；空带 0；缺字 0。
- v2b（一次重做，渲染 2）："又贵又差" y 215→205；"装回 Codex · TB4"两行 230 / 244 → 226 / 246。结果：全部检查项 0，**通过**。
- v2c（通过后的留白再平衡，非修复；渲染 3）：三个杠杆卡底部余量 86–105px（行 B 206px 对内容过高）→ 行 B 206→132、行 A 414→444（表格行距 6→8）、行 C 452→496（SVG 330→372 并按 28 px/pp 重标 y 轴；对照条 16→20px、行距 7→9）；杠杆卡余量 39 / 21.5 / 21.5px；全部检查项重跑干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做，重做内 2 次渲染 + 通过后 1 次留白再平衡）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
