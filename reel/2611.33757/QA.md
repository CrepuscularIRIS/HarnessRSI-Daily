# 2611.33757 · poster QA 记录

- 版式：1500×1800 深底竖版"救回–回退账本 · 两段选择漏斗 · 区间如实画"（顶：标题 + 渐变四格数字条；行 1：账本恒等式 + 2×2 配对结局矩阵；行 2：六配置主结果表 + 四方法救回/回退对向条；行 3：TV 距离条 + 26→11→8 选择漏斗与门公式；行 4：源预算折线 + 消融对向条；底：Table 8 八行区间图 + 读法边界）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ poster.png / poster.pdf（@page 同尺寸、printBackground）
- 审计工件：assets/render-check.json（qa-geo / qa-extra 含面板压缩裁切与 SVG 内部几何）+ assets/qa_pixels.py 输出（qa-blank / 边距 / PDF 文本层）

## 检查项与结果（对实际渲染产物，终版 = v2）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1800 = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 的祖先 scrollHeight/Width > client+1 | 0 处（v1 有 1 处，见迭代） |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何 | 文本字体度量盒越出 viewBox / 文本两两重叠 / 文本与圆交叠 / 路径穿文本度量盒 | 1 条注记：源预算折线 (450,50)→(580,27) 在 (488.7,43.2)/(490.7,42.8) 触及标签"74.3 · 回退 13.0"的字体度量盒底缘——该标签基线 y=40，触点在基线下 2.8–3.2 单位的 descent 区（数字与中文字形墨迹不超出基线 +0.5），无墨迹接触；像素实测 SVG 右缘 / 下缘 2 列 / 行内墨迹 0 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：471 字形，缺字 0（v1 缺字 1，见迭代） |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 44 / 右 50.5 / 下 60.5，墨迹行占比 88.0% |
| PDF 文本层 | pdftotext 抽取 | 4,435 字符，其中中文 1,252 字，可读 |
| 版式查重 | 与 021–023 八种已发布版式及本期其他两张对比 | "账本恒等式 + 2×2 配对矩阵 + 对向贡献条 + 选择漏斗 + 区间图"为 024 新版式；与 023 深色分叉双轨迹三段门（同为深底但结构为双轨迹 + 三段门，本图为账本 / 矩阵 / 漏斗 / 区间图）/ 竖版源码漏斗区间条、022 标尺三栏 / 时间线矩阵 / 横版三联画、021 镜像双轴 / 四泳道控制台 / 九宫矩阵均不同；与本期 SpatialCraft 浅底横版格阵状态机、Evolution Under Fire 中调横版三段接力树亦不同 |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 空带 0；make_font 报缺字 1（下标 "₀" 不在 Noto Sans CJK）；qa-extra 面板压缩 1 处（行 2 的 panel scrollHeight 330 > clientHeight 316，内容被 flex 压缩 14px）。
- v2（终版，一次重做）："p₀"→"p0"；行 2 高 318→344、行 3 296→300、行 4 250→252（吃掉画布尾部 38px 余量）；源预算 SVG 折线坐标重排（x 随任务数单调递增、标签按点位分侧）；重建子集字体 471 字形缺字 0；重渲染全部检查项干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（像素扫描 / DOM 几何 / 字体 cmap / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。