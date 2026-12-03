# 2612.00733 · poster QA 记录

- 版式：1800×1350 暖纸底（米色纸面）横版"信念槽 × 搜索树示意图 · 三种失败读法 · 同预算对照 · 递归账 · 消融表 · 读法边界"（顶：标题 + 导语；行 1：左 SVG 示意图（三个信念槽 + 搜索树 + 有界分支折线 + 委托虚线 + 图例）+ 读法 ｜ 右 三种失败读法 + 预算卡；行 2：同预算对照两卡 ｜ 递归账两卡；行 3：消融表 + aptos2019 卡 ｜ 读法边界六条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）

## 检查项与结果（对实际渲染产物，终版 = v2c）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1350 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 容器底部余量 | .panel / .gc / .kv 内最底子元素底边到容器底边 | 六个 panel 余量均 13px；卡片类容器最小 8px（padding），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（v1 有 12 条注记，见迭代） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox 得每条文本实际墨迹盒，两两相交（>0.5px）；线段与圆是否穿过文本墨迹盒 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处（31 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：按 svg 几何把墨迹盒映射到 2× PNG，统计盒内墨迹像素；同列相邻文本行间全空白设备行 | 31 条文本全部有墨迹；3 对相邻行全部有空白行，最少 18 设备行（= 9 CSS px） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：549 字形（135,640 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 40 / 右 50.5 / 下 60.5，墨迹行占比 87.3% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 3,697 字符，其中中文 1,684 字，可读；1 页，1800×1350 px |
| 版式查重 | 与 024–026 已发布版式对比 | "暖纸底横版信念槽 + 搜索树 SVG（节点 / 有界分支折线 / 委托虚线）+ 三种失败读法卡 + 消融表"为 027 新版式；与 026 浅冷横版三锚坐标示意图（折线 / 锚线 / 容差带）、025 浅底竖版两泳道回放、024 深底竖版账本区间图均不同（本张主图为树 + 槽卡，不用坐标折线、泳道或区间条） |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 面板压缩 0 / 缺字 0 / 墨迹相交 0；**SVG 度量盒注记 12 条**（六个二层节点下方标签与 e1 / e2 / e3 / f1 四个标签的 em 盒与节点圆接触，墨迹盒不相交；B1 分支注记一行右越 viewBox 87.9；e3 标签 em 盒被分支折线穿过）；**像素下边距 156.5px**（内容止于 1193，底部空白带过大）。判 fail → 一次重做。
- v2（一次重做，渲染 1）：行高 412→440 / 284→318（×2）、SVG 高 300→326、正文字号 +0.4–0.6；节点下标签下移 3px；e3 标签改右置短句；B1 注记拆两行置于分支下方；修订注记缩短。结果：SVG 度量盒剩 1 条（两行注记 em 盒纵向接触 2px）；下边距 60.5。
- v2b（一次重做，渲染 2）：两行注记基线 178 / 192 → 173 / 193。结果：全部检查项 0，**通过**。
- v2c（通过后的留白再平衡，非修复；渲染 3）：消融面板底部余量 103.7px（表格行距偏小、说明贴顶）→ 表格行距 6→8 + 增补 aptos2019 修订支撑卡、说明改为贴底；六个面板余量均 13px；全部检查项重跑干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做，重做内 2 次渲染 + 通过后 1 次留白再平衡）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
