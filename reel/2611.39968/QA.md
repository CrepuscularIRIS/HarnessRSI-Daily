# 2611.39968 · poster QA 记录

- 版式：1800×1350 深底（石板蓝）横版"预算地图 · 三段分解 · 先测再修三步 · 统一 effort 对照 · 读法边界"（顶：标题 + 导语；行 1：预算地图 SVG（x = 相对 root 的 token 倍数、y = 留出增益，三类候选散点 + L/M/H 统一 effort 参考点 + 2× 预算线 + 右栏图例与计数）+ 读法 ｜ 三段分解柱图 + prompt/guard 不泛化三因 + 路由器难守预算；行 2：先测再修三步卡 + 效果卡 + 路由器接口 ｜ 路由器 ≈ 统一 medium + 三个复现分配器 + 成立条件 + 留出与噪声 ｜ 读法边界六条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何（含 rotate 变换）、**SVG 墨迹盒几何（canvas measureText actualBoundingBox，含 text-anchor / preserveAspectRatio / rotate 校正）**、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py + assets/qa_svg_rows.py

## 检查项与结果（对实际渲染产物，终版 = v2c）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1350 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处（v1 有 2 处，见迭代） |
| qa-extra 容器底部余量 | .panel / .st / .kv 内最底子元素底边到容器底边 | 五个 panel 余量 13 / 13 / 88.4 / 45.6 / 13px，无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒（含 rotate 变换校正） | 全部 0 处 |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox 得每条文本的实际墨迹盒，两两相交（>0.5px）；线段（按 2 单位采样）与圆是否穿过文本墨迹盒 | **墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处**（41 条文本，含 40 个散点与 3 个参考点） |
| 散点与标签净空 | 生成散点时对三个参考点及其字母标签设净空区（±14 单位、右延 40），最终由上行墨迹盒检查复核 | 0 处相交 |
| SVG 文本像素实检 | qa_svg_rows.py：按 svg 几何把墨迹盒映射到 2× PNG，统计盒内墨迹像素；同列相邻文本行间全空白设备行 | 41 条文本全部有墨迹；8 对相邻行全部有空白行，最少 7 设备行 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：564 字形（144,244 字节），缺字 0 |
| qa-blank 空白带 | poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 42 / 右 50.5 / 下 45.5，墨迹行占比 88.7% |
| PDF 文本层 | pdftotext 抽取 | 4,620 字符，其中中文 1,795 字，可读 |
| 版式查重 | 与 023–025 及本期 TAME 对比 | "深底横版预算地图（坐标散点 + 预算线 + 右栏图例）+ 三段分解柱 + 三步卡"为 026 新版式；与 024 深底竖版账本区间图（同为深底但竖版、账本结构）、中调横版三段接力树、023 深色分叉双轨迹三段门、025 浅底竖版对照账 + 回放流程、本期 TAME 浅冷横版锚线示意图均不同 |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 缺字 0；**面板压缩 2 处**（行 2 左"先测再修"面板 scrollHeight 438 > 422、中"统一 effort"面板 480 > 422——首版只按估算给了 424px）；文字重叠 1（在被压缩面板内）；SVG 度量盒 18 条（旋转 y 轴标签未按变换校正的误报 1、右栏两行越出 viewBox 12–24px、预算线两标签 em 盒接触 1.1px、参考点长标签与散点相交 11、预算线穿过 medium 标签 1）、线穿墨迹 2（预算线穿标签 / y 轴线穿旋转标签的误报）。
- 一次重做（重做内 3 次渲染，如实记录）：v2 行 2 高 424→515、参考点改为 L/M/H 字母标签并缩短右栏文字、图例行距重排——面板压缩 0、文字重叠 0，但 SVG 仍有 8 条（右栏一行仍越界 11.7px、新增一行与预算图例相撞、字母与散点相交、零线穿字母）；v2b 重生成散点并对参考点设净空区、右栏文字再缩短——SVG 剩 1 条（零线穿字母 L 的墨迹盒）；v2c 字母移到参考点右上——**全部检查项干净（上表）**。
- 说明：v1 的两处面板压缩是首版高度估算不足（与 025 的 26910 同类），一次重做内以实测 scrollHeight 定高修复；SVG 的碰撞全部是示意图自身的元素布置问题，不涉及论文内容。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后，重做内 3 次渲染）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
