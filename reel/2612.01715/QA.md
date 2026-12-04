# 2612.01715 · poster QA 记录

- 版式：1500×1822 淡紫灰底竖版"参与阶梯 · 配对转移 · 三对照 · 参与深度表 · 模型剖面 · 用法与边界"（顶：标题 + 导语；行 A：全宽 SVG 参与阶梯——L0–L4 五根条（高 ∝ 单元数）+ 两处瓶颈注 + 诊断条件注；行 B：左 配对转移 2×2 四格 + 总体卡 + 按模型卡 ｜ 右 三个全任务对照条 + 读组 vs 未读组卡；行 C：左 参与深度表 + 两卡 ｜ 右 模型剖面五卡；行 D：左 对 harness 与评测的用法四条 ｜ 右 读法边界四条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）

## 检查项与结果（对实际渲染产物，终版 = v2c）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1822 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处（v1 / v2 各有 1 处，见迭代） |
| qa-extra 容器底部余量 | .panel / .kv 内最底子元素底边到容器底边 | 七个 panel 余量均 13 px；卡片类 9px（padding），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（各版均 0） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/圆穿文本墨迹 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处（23 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：墨迹盒映射到 2× PNG，盒内墨迹像素；同列相邻文本行间全空白设备行 | 23 条文本全部有墨迹；2 对相邻行全部有空白行，最少 15 设备行（= 7.5 CSS px） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：574 字形（146,648 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 44 / 上 39.5 / 右 44.5 / 下 30.5，墨迹行占比 91.1% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,616 字符，其中中文 1,782 字，可读；1 页，1125.12×1367.04 pt = 1500×1822 px |
| 版式查重 | 与 025–027 已发布版式对比 | "竖版全宽五根参与阶梯条 + 2×2 转移四格 + 四条对照条 + 参与深度表 + 模型剖面卡"为 028 新版式；与 027 深炭竖版八家清点表 + 同回路消融象限图、026 浅青竖版六级阶梯（阶梯为流程台阶、本张为按单元数的条形）、025 浅底竖版两泳道均不同；本张不用漏斗形（023 已用竖版源码漏斗），用"每单元最高参与级"的五根条呈现双瓶颈 |

## 迭代记录
- v1（画布 1500×1800）：qa-geo 0 / 裁切 0 / 重叠 0 / 缺字 0 / SVG 度量盒 0 / 墨迹盒相交 0 / 线穿墨迹 0 / 空带 0；**面板压缩裁切 1 处**（配对转移面板：标题连 small 文本折成两行 48px，2×2 四格 150px 后 .stack 被压到 136px，两张卡内容溢出 26px 被 overflow:hidden 切掉）+ **main.scrollHeight 1812 > 1800**（来源行两行 30px 未计入预算）。判 fail → 一次重做。
- v2（一次重做，渲染 1）：缩短该标题的 small 文本、四格 150→132、行 C 370→380、画布 1800→1812。结果：标题仍折两行（主标题 + small 合计超出 666px 内容宽），面板压缩仍 1 处（384 > 368）、scrollHeight 1822 > 1812（来源行两行）。
- v2b（一次重做，渲染 2）：主标题缩短为"配对转移：23.0% 的配对变了，恢复是回归的 2.5 倍"、small 缩为"RQ1–RQ2 · Figure 2 · 348 配对"（一行 24px），四格 132，画布 1812→1822。结果：全部检查项 0，**通过**（面板余量均 13px）。
- v2c（通过后的留白再平衡）：行 A 面板底部空 60px（SVG 290px 在 390px 面板内），把 SVG 高 290→345、viewBox 1380×290→1380×345，基线 150→200、条高 ×1.3、下方注记整体下移；全部检查项重跑干净（上表），面板余量均 13px。无内容改动。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做内 2 次渲染，另 1 次通过后的留白再平衡）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
