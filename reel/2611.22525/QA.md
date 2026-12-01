# 2611.22525 · poster QA 记录

- 版式：1600×1800 浅底（暖灰纸面）竖版"版本对照账 · 回放检查流程 · 触发器漏斗 · 四策略条 · 成本回本"（顶：标题 + 深色四格数字条；行 1：Table 1 八行版本对照账 + 缓存式/程序式卡 ｜ 同一状态两模型 + 读了≠用了 + 更省跟着更差；行 2：①–⑧ 两泳道回放检查流程 SVG + 底部拒绝分支条 ｜ 触发器漏斗 51→34→28 / 62→7→2 + TB-2 收场；行 3：四策略条 ×4 卡 + 维护成本回本 ×4 卡 + 读法边界）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ poster.png / poster.pdf（@page 同尺寸、printBackground）
- 审计工件：assets/render-check.json（qa-geo / qa-extra 含面板压缩、SVG 字体度量盒几何、**SVG 墨迹盒几何（canvas measureText actualBoundingBox）**、字体）+ assets/qa_pixels.py 输出（qa-blank / 边距 / PDF 文本层）+ SVG 文本行间像素扫描

## 检查项与结果（对实际渲染产物，终版 = v2）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1800 = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 的祖先 scrollHeight/Width > client+1 | 0 处（v1 有 2 处，见迭代） |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 路径穿文本度量盒 | 越界 0、文本-圆 0、路径穿文本 0；**度量盒两两交叠 16 条注记**——全部为同一盒子内相邻子标签（行距 13px、字号 10px）的 em 盒交叠 1.2px，不在不同元素之间 |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBoxLeft/Right/Ascent/Descent 得每条文本的实际墨迹盒，两两相交（>0.5px） | **0 处**（33 条文本） |
| SVG 文本行间像素实检 | 按 SVG 在页面上的实际位置映射到 2× PNG，逐对相邻文本行扫描盒内 x 范围内"与盒底色差 >80"的墨迹，统计行间全空白设备行 | 24 对相邻行全部有空白行：最少 4 设备行（= 2 CSS px），多数 6–11 设备行 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：558 字形，缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 48 / 右 50.5 / 下 78.5，墨迹行占比 88.1% |
| PDF 文本层 | pdftotext 抽取 | 5,560 字符，其中中文 2,288 字，可读 |
| 版式查重 | 与 022–024 已发布版式对比 | "版本对照账 + 两泳道回放流程 + 触发器漏斗 + 四策略条 + 回本卡"为 025 新版式；与 024 浅底横版格阵状态机（同为浅底但横版、格阵/状态机结构）、深底竖版账本区间图、中调横版三段接力树，023 深色分叉双轨迹三段门 / 竖版源码漏斗区间条，022 标尺三栏 / 时间线矩阵 / 横版三联画均不同；与本期 AstronautBench 深蓝横版三轨循环账亦不同 |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 空带 0 / 缺字 0；qa-extra 面板压缩 2 处（行 1 两面板 scrollHeight 431 / 435 > clientHeight 428）；SVG 内部几何 13 条（流程图每盒单行子标签过长：越出盒子与 viewBox 右缘 238–767 > 720，并与相邻盒子子标签交叠 ix 19–110px）。
- v2（终版，一次重做）：流程图重排为等宽 150 × 四盒两泳道 + 底部拒绝分支条，每盒子标签拆成 ≤13 字三行；行 1 高 430→470、行 2 452→470、行 3 418→456；表格行距 3.5→4.5px。重渲染：上表全部检查项干净（度量盒注记经墨迹盒与像素两级复核无墨迹接触）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
