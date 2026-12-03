# 2612.00693 · poster QA 记录

- 版式：1600×1600 浅灰蓝底（剪贴板纸面）方版"2×2 方格示意图 · 覆盖审计条 · 补齐定价 · 配对不确定度 · 对闭环的用法 · 读法边界"（顶：标题 + 导语；行 A：左 2×2 方格 SVG（四格 + 差中之差公式 + 干净方格定义）｜ 右 覆盖审计四组对照条 + 完整≠干净卡 + 随时间回放卡；行 B：补齐两设计 + 谁来做 ｜ 配对不确定度两卡 + 能查到的对比卡；行 C：对闭环的用法三条 ｜ 读法边界五条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）

## 检查项与结果（对实际渲染产物，终版 = v2b）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1600 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 容器底部余量 | .panel / .kv 内最底子元素底边到容器底边 | 六个 panel 余量 36.6（SVG 面板，图下留白）/ 13 × 5 px；卡片类最小 9px（padding），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（v1 有 1 条，见迭代） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/圆穿文本墨迹 | 墨迹盒两两相交 0 处（v1 有 1 处 1.9×1px）；线段/圆穿文本墨迹 0 处（32 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：墨迹盒映射到 2× PNG，盒内墨迹像素；同列相邻文本行间全空白设备行 | 32 条文本全部有墨迹；6 对相邻行全部有空白行，最少 6 设备行（= 3 CSS px，右栏行距 16px 的两行） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：539 字形（138,880 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条（v1 有 1 条 52.5px，见迭代） |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 40 / 右 50.5 / 下 52.5，墨迹行占比 89.1% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,175 字符，其中中文 1,756 字，可读；1 页，1200×1200 pt = 1600×1600 px |
| 版式查重 | 与 024–026 已发布版式对比 | "浅灰蓝方版 2×2 方格示意图（四格卡片 + 公式）+ 新旧条目对照条 + 定价卡"为 027 新版式；与 026 浅冷横版三锚坐标图、025 浅底竖版两泳道、024 深蓝竖版账本区间图均不同（本张为方版、以 2×2 方格为主图，不用坐标折线、泳道或区间条） |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 面板压缩 0 / 缺字 0；**SVG 度量盒 1 条 + 墨迹盒相交 1 条**（方格下方"↑ 四格都在（complete square），但每一格来自不同的协议——mixed"一行右端 471.9 与右栏"提交者的 best-of-several…"左端 470 接触）；**空带 52.5px**（标题一行却按两行预留 88px）。判 fail → 一次重做。
- v2（一次重做，渲染 1，终版）：方格下注记缩短为"↑ 四格都在（complete square），但协议各异——mixed"（右端 405.9）；h1 min-height 88→44（标题在 35px 字号下一行约 1,200px < 1,500px 画布宽，按一行预算）；省出的 44px 分给三行（rA 540→556 并把 SVG 高 426→440、viewBox 700×414→700×428；rB 400→416；rC 330→342）。结果：全部检查项 0，**通过**。
- v2b（通过后的非修复渲染）：示意方格左上格的占位分数 84.7% 与原文真实榜首分数偶然相同，改为 84.1%，使"格内分数为示意、不对应真实条目"的注记严格成立；全部检查项重跑干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后，另 1 次通过后的非修复渲染）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
