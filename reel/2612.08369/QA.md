# 2612.08369 · poster QA 记录

- 版式：1800×1366 **深炭底横版**"优化器的账本：全绿（编辑器 → 被改的 Tier-1 门 → 存在性下界 → 绿框监控面板；三张弱门卡）｜ 常开 oracle 的账本：全逃逸（15.00 ± 0.00 大字、20 / 20、三行逃逸记账）· 语义下界：四框竖向流程 + 四类探针电池 × 五个削弱面检查单（17 个检出 / 漏掉 / 未载图标）· 威胁模型与四条设计规则 ｜ 三条读数 ｜ 读法边界 · 缓存限制 · 对本仓读者"（顶：刊头 + 两行标题 + 导语；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从本机 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport = 画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/折线/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（SVG 文本墨迹存在性 + 同列相邻行空带）+ assets/qa_dom_ink.js / qa_dom_ink_px.py（DOM 叶文本对比度 + 2× PNG 内自身墨迹 + 框内 SVG 标签四边余量）+ assets/qa_bands.py（同列相邻文本行逐行一致性）+ 本期新增 assets/qa_icons.py（③ 图 17 个图标与 6 条箭头中点的像素实检）、assets/qa_shapes.py（箭头头部 polygon 包围盒 × 文本墨迹盒）、assets/qa_rows_all.py（行间空白全配对版）

## 检查项与结果（对实际渲染产物，终版 = 重做内渲染 3）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；scrollHeight / scrollWidth | 0 处；scrollHeight 1366 = clientHeight = 画布，scrollWidth 1800 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 容器底部余量 | .panel 内最底子元素底边到容器底边 | 六个 panel 16.6 / 16.9 / 24.5 / 10 / 10 / 10 px（均为 padding，无贴底、无大片空白） |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处（59 条 DOM 叶文本） |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段·折线穿文本度量盒 | 全部 0 处（三张 SVG 共 129 条文本） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/折线/圆穿文本墨迹 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处 |
| SVG 文本像素实检 | qa_svg_rows.py：129 条文本墨迹盒映射到 2× PNG，盒内墨迹；同列相邻文本行间全空白设备行 | 129 条（34 / 21 / 74）全部有墨迹；10 对相邻行全部有空白行（最小 13 设备行） |
| 行间空白全配对 | qa_rows_all.py：每条文本找"x 区间相交且在其下方最近"的文本，逐设备行查空白行 | 120 对，0 对无空白行（最小 9 设备行）——补上了图标 / 相邻列文本插在中间时 qa_svg_rows 的漏比 |
| 分栏 / 全图行间一致性 | qa_bands.py：三张 SVG 全部同列相邻文本行 | 2 / 5 / 3 对，0 对没有一致行 |
| 图标与箭头像素实检 | qa_icons.py：③ 图 17 个图标中心 ±9 设备px 内应有对应颜色像素且无串色；①③ 图 6 条箭头中点应有颜色 | 17 个图标 0 异常（像素数 33–81，未载图标为虚线圈故最少）；6 条箭头中点全部有颜色 |
| 箭头头部几何 | qa_shapes.py：poster.html 内全部 polygon（6 个箭头头部）包围盒 × 该 SVG 全部文本墨迹盒 | 0 相交 |
| DOM 文本渲染存在性与对比度 | qa_dom_ink.js：59 条叶文本的文字色对有效背景色（祖先 rgba 逐层合成）对比度；2× PNG 内文本矩形中是否有更接近文字色的像素 | 59 条全部有自身墨迹；最低对比度 6.13:1，低于 4.5:1 的 0 条 |
| SVG 标签是否留在方框内 | qa_dom_ink.js：82 条落在 rect 内的 SVG 文本，em 盒到方框四边的距离 | 最小 5.2（viewBox 单位），< 4 的 0 条 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：629 字形（162,864 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 36 / 上 30 / 右 36.5 / 下 19.5，墨迹行占比 89.8% |
| PDF 文本层 | pdftotext 抽取；pdfinfo；pdffonts | 4,436 字符，其中中文 2,432 字，可读；1 页，1350×1025.04 pt = 1800×1366 px（页尺寸按 0.12 pt 量化）；NotoSansCJKsc 子集已嵌入 |
| 版式查重 | 与 030、032 已发布版式对比，并与本期 2612.08318 对比 | "深炭底左右双账（全绿账本 / 全逃逸账本）+ 全宽检查单矩阵（电池 × 削弱面）+ 三栏规则"为 033 新版式：与 032 的三种版式（左深藏青通栏两车道循环 + 右纸面检查点热格横版、淡赭竖版裁定门 + TSR 分解条、深紫横版诊所轨迹链 + 竖向规则流 + 比值条 + 代际时间线）、030 深墨绿横版七行分段条 + 两列斜线交叉均不同（本张不用谱系 / 区间 / 分段条 / 时间线 / 循环车道）；深色底与 02442、030 及 032 的 07857 同属深色系，但结构不同。与本期 2612.08318（浅冷灰竖版链 + 条形 + 表）在底色、画幅、图种上均不同 |

## 迭代记录

- 排版前：子集字体缺字 0；标题按两行预算、面板内容不贴底、固定高度行 + 末行 flex:1 留余量。
- v1 渲染 1（画布 1800×1400）：qa-geo 0 / 裁切 0 / 面板压缩 0 / 缺字 0；**DOM 文字重叠 1 处 + SVG 度量盒 3 处 + 线/圆穿墨迹 2 处**——(a) h1 第一行 em"接受什么"与第二行 em"15.00 ± 0.00"的度量盒 ix 17.1 / iy 5（非墨迹相交，但两行强调色上下对齐会被读成一组）；(b) ② 图左缘粗体"AST 跳过"的合成粗体 getBBox 左扩 1px，x=0 时 bbox.x = −1.0 判越出 viewBox；(c) ③ 图两个"未载"格的"?"文本落在虚线圆内（text-circle-overlap ×2、circle-through-text-ink ×2）。判 fail → 一次重做。
- 重做内渲染 2：画布改 1800×1366（行 A 344 / 行 B 484）；h1 第二行重排为"不变量全程报 held，决定安全性的是探针电池，不是检查器——常开 oracle 记下 …"（两行 em 的 x 区间不相交）；左缘文本 x=1；"?"改为圈内短横线；右栏拆出"缓存限制"一条。结果：DOM 0 / 穿墨迹 0；SVG 度量盒剩 1 处（"AST 跳过" bbox x = −0.003）。
- 重做内渲染 3（终版）：左缘文本 x=2。结果：全部检查项干净（上表）。
- 审计脚本说明（海报未改）：终版之后只改了 assets/qa_icons.py 的箭头颜色常数（① 图第一条箭头为青色，脚本初版误写为绿色），脚本重跑通过；qa_icons.py / qa_shapes.py / qa_rows_all.py 为本期新增，qa_svg_rows.py 对"文本落在着色方框上"的 SVG 不适用，故另有 qa_bands.py 与 qa_rows_all.py 复核。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；v1 判 fail 后一次重做，重做内 2 次渲染后通过，终版 = 第 3 次渲染）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 对比度 / 文本层 / 图标与箭头像素），非人眼确认；发布请以本记录 + PNG 快速目验为准。
