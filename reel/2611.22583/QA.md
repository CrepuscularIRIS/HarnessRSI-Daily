# 2611.22583 · poster QA 记录

- 版式：1800×1350 中调横版"三段接力 · 效用约束树 · 晋升门与同状态对照"（顶：标题 + 渐变四格数字条；上：①→②→③ 三段接力卡；中两栏：左 = 效用约束 Pareto 树 SVG + 图例 + 三行调度对照条，右 = 晋升门两条件卡 + 82→43→36 流程条 + 两张对照卡；底三栏：两基准与跨模型迁移 / 可信边界与设置 / 读法边界）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ poster.png / poster.pdf（@page 同尺寸、printBackground）
- 审计工件：assets/render-check.json（qa-geo / qa-extra 含面板压缩裁切与 SVG 内部几何）+ assets/qa_pixels.py 输出（qa-blank / 边距 / PDF 文本层）

## 检查项与结果（对实际渲染产物，终版 = v2）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1350 = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 的祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何 | 文本字体度量盒越出 viewBox / 文本两两重叠 / 文本与圆交叠 / 路径穿文本度量盒 | 1 条注记：轴标签"扩展深度 →"的字体度量盒底 303 > viewBox 300（基线 = 300）；像素实测该标签字形墨迹行 1519–1537（设备 px），SVG 边界行 1538 无墨迹 → 字形底缘与 SVG 下边界贴边，裁切 ≤0.5 设备 px，无可见缺笔；路径穿圆 1 处为回退虚线自节点 (610,140) 出发（设计如此，节点后绘覆盖） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：491 字形，缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 44 / 右 50.5 / 下 44.5，墨迹行占比 87.7% |
| PDF 文本层 | pdftotext 抽取 | 3,344 字符，其中中文 1,312 字，可读 |
| 版式查重 | 与 021–023 八种已发布版式及本期其他两张对比 | "三段接力卡 + 节点树 SVG + 调度对照条 + 两条件晋升门"为 024 新版式；与 023 深色分叉双轨迹三段门（本图为炭色中调、节点树而非轨迹）、竖版源码漏斗区间条、022 标尺三栏 / 时间线矩阵 / 横版三联画、021 镜像双轴 / 四泳道控制台 / 九宫矩阵均不同；与本期 TransHarness 深底竖版账本（对向贡献条 + 漏斗 + 区间图）、SpatialCraft 浅底横版格阵状态机亦不同 |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 空带 0；make_font 491 字形缺字 0。人工复核发现：正文一处英文残片 " survivors"；树图回退虚线穿过深度 2 节点 (430,35)（SVG 不在 DOM 叶文本审计内，按坐标核算发现）。
- v2（终版，一次重做）：英文残片改中文；回退虚线改走树下方（M610,140 C560,245 330,255 274,162）并把注记移到下弧下方；重渲染全部检查项干净，SVG 几何检查仅余上表注记。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后；SVG 轴标签贴边注记 ≤0.5 设备 px，无可见缺笔）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（像素扫描 / DOM 几何 / SVG 几何 / 字体 cmap / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
