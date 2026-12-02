# 2611.40416 · poster QA 记录

- 版式：1800×1350 浅冷底（蓝灰纸面）横版"四旋钮 · 三锚示意图 · 失败对照条 · LLM 锚测试 · 读法边界"（顶：标题 + 导语；四张 T/A/M/E 旋钮卡；行 1：三锚示意图 SVG + 读法 ｜ T1 / T2 / Prop 1 / 代价四卡；行 2：失败对照条 + 终态更安全 + margin 旋钮 ｜ LLM 锚测试三卡 ｜ 读法边界六条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、**SVG 墨迹盒几何（canvas measureText actualBoundingBox，含 text-anchor 与 preserveAspectRatio 偏移）**、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）

## 检查项与结果（对实际渲染产物，终版 = v2b）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1350 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处（v1 有 1 处，见迭代） |
| qa-extra 容器底部余量 | .panel / .kn / .gc / .kv 内最底子元素底边到容器底边 | 五个 panel 的余量 13 / 13 / 51.7 / 69.9 / 13px（卡片类容器最小 8px），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（v1 有 3 条 em 盒 1.6px 接触注记，见迭代） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox 得每条文本的实际墨迹盒（按 text-anchor 与 preserveAspectRatio 偏移校正），两两相交（>0.5px）；线段（按 2 单位采样）与圆是否穿过文本墨迹盒 | **墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处**（19 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：按 svg 几何把墨迹盒映射到 2× PNG，统计盒内墨迹像素；同列相邻文本行间全空白设备行 | 19 条文本全部有墨迹；7 对相邻行全部有空白行，最少 7 设备行（= 3.5 CSS px） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：532 字形（134,540 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 42 / 右 50.5 / 下 57.5，墨迹行占比 86.2% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,337 字符，其中中文 1,897 字，可读；1 页，1350×1013 pt = 1800×1350 px |
| 版式查重 | 与 023–025 已发布版式对比 | "浅冷底横版四旋钮 + 三锚示意图（折线/锚线/容差带）+ 失败对照条 + LLM 锚测试卡"为 026 新版式；与 025 浅底竖版版本对照账 + 两泳道回放流程 + 触发器漏斗、024 深底竖版账本区间图 / 中调横版三段接力树、023 深色分叉双轨迹三段门 / 竖版源码漏斗区间条均不同（本张为横版、以单张坐标示意图为主图，不用表格、漏斗或泳道） |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 缺字 0 / 墨迹相交 0；**面板压缩 1 处**（行 2 左"失败对照条"面板 scrollHeight 423 > 422，scrollWidth 595 > 585：条右侧 nowrap 的数值列 118px 容不下"40–98% 运行丢类别"，横向溢出 10px 并把面板撑高 1px）；SVG 度量盒 3 条注记（括号右侧四行标签行距 14px、字号 11px，em 盒接触 1.6px，墨迹盒不相交）。
- v2（终版基础，一次重做）：数值列 118→168px、标签列 150→142px；四行标签行距 14→16px；行 2 高 424→436。
- v2b（通过后的留白再平衡，非修复）：行 1 452→482、行 2 436→468，图下读法 margin-top:auto 贴面板底；像素边距下 119.5→57.5。全部检查项重跑干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
