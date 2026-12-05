# 2612.06167 · poster QA 记录

- 版式：1800×1366 冷白灰蓝底横版"谱系分叉 → 编辑者交换交叉图 · 三结果卡 · 消融三联 · 边界"（顶：两行标题 + 导语；行 A：全宽 SVG——① 自改谱系（A0→A3，每箭头标编辑者 / 目标）+ 两种假象框 ｜ ② editor advantage 定义（两编辑器 → 同一目标 → 编辑后奖励）｜ ③ 编辑者交换（归档目标 × 两编辑者 × 3 圆点）+ 读法注；行 B：左 设置 + 三结果卡 ｜ 右 Hyperagents 消融小图 + 三联卡 + 注；行 C：左 演化编辑器改了什么（七标签 + 三卡）｜ 右 读法边界六条 + 与 ready 池的轴差异 + 对闭环的用法；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）

## 检查项与结果（对实际渲染产物，终版 = v2b）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1366 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 容器底部余量 | .panel / .kv 内最底子元素底边到容器底边 | 五个 panel 余量 13 / 21.8 / 21.8 / 15 / 49.9 px；卡片类 9px（padding），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（v1 有 2 条，见迭代） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/圆穿文本墨迹 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处（主图 + 消融小图共 50 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：墨迹盒映射到 2× PNG，盒内墨迹像素；同列相邻文本行间全空白设备行 | 50 条文本全部有墨迹；2 对相邻行全部有空白行，最少 41 设备行（≈ 20.5 CSS px） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：573 字形（144,668 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条（v2 渲染 1 有 1 条 51px，见迭代） |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 44 / 上 39.5 / 右 44.5 / 下 29.5，墨迹行占比 89.2% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,466 字符，其中中文 2,176 字，可读；1 页，1350×1025.04 pt = 1800×1366 px |
| 版式查重 | 与 026–028 已发布版式对比 | "横版三栏谱系分叉 + 编辑者交换交叉点阵 + 消融三联卡"为 029 新版式；与 028 浅灰绿横版 episode 构造条 + 2×2 协议矩阵（单条全宽示意图 + 矩阵）、027 暖纸横版信念槽 + 搜索树、026 浅冷横版四旋钮 + 三锚均不同（本张不用矩阵 / 树 / 旋钮 / 泳道 / 象限 / 阶梯 / 漏斗，核心图是"角色拆分 → 交叉点阵"） |

## 迭代记录
- 字体子集首次生成：make_font.py 报缺字 4（下标数字 ₀₁₂₃ 不在 Noto Sans CJK SC face 2 的 cmap 内）→ 改用普通数字（A0 / e0 / t1），任何渲染之前。
- v1（画布 1800×1360）：qa-geo 0 / 裁切 0 / 重叠 0 / 缺字 0 / 墨迹盒相交 0 / 线穿墨迹 0 / scrollHeight 1360；**面板压缩 3 处**（行 B 左 sh 347 > 318、行 B 右 343 > 318、行 C 左 322 > 316——三结果卡与消融卡的文字比预算多一行）+ **SVG 度量盒 2 条**（①栏顶行标题与"编辑者 A0 / A1"标签 em 盒纵向交叠 3px）。判 fail → 一次重做。
- v2 渲染 1（一次重做内）：行 B 320→340 并压缩 sub / 卡片文字到两行，行 C 318→350，画布 1360→1420；SVG 方框下移 2px、箭头标签 y 30→33。DOM 全部 0，但像素实检发现 **h1 一行标题留下 51px 空带**（两行预算只用了一行）、底部余量 59.5px、行 C 右面板底部空 114px → 同一重做内继续调。
- v2 渲染 2（一次重做内）：标题改为两行；行 C 350→326；画布 1420→1366；行 C 右面板补一条"它测什么、不测什么"。结果：全部检查项 0，空带 0，边距 44 / 39.5 / 44.5 / 29.5，行 A 面板底部空 52px。
- v2 渲染 3（一次重做内）：行 A 面板补一行读法注（底部空 52→13px）。结果：全部检查项 0，**通过**。
- v2b（通过后的措辞收紧渲染，无版式改动）：边界两条改写——"每配置单次演化运行"→"可见文本未报告重复演化运行（L2 记为每配置单次）"；"作者明示不排除其他约束下的 RSI"→ 标注原文句末截断、L2 读法。全部检查项重跑干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做内 3 次渲染后通过，另 1 次通过后的措辞收紧渲染）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
