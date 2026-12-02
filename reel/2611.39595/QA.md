# 2611.39595 · poster QA 记录

- 版式：1600×1800 浅青（灰绿纸面）竖版"六级阶梯 · 可核查协议 · 三个发现 · 读法边界"（顶：标题 + 导语 + 四格答案条；主体左列：物理 RSI 六级量表阶梯 L5 → L0–L2，每级"要求 / 本文答案"卡，左侧色带按级别着色；右列：可核查协议（切分 / 噪声 / 提升规则 / 结论性 episode 与预注册 / 预算）｜ 三个发现 + 作者自我限定 + 协议救回读法 ｜ 读法边界五条；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf；不加载外部字体；本张无 SVG，阶梯用 CSS 绘制
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量）+ assets/qa_pixels.py（墨迹边距 / 占比 / 空带 / PDF 中文）

## 检查项与结果（对实际渲染产物，终版 = v2）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | main 内全部有 rect 的元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1800 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先（panel / 阶梯卡 / kv）scrollHeight/Width > client+1 | 0 处（v1b 有 1 处，见迭代） |
| qa-extra 容器底部余量 | .panel / .rg / .kv 内最底子元素底边到容器底边 | 四张阶梯卡 71.6 / 66.7 / 54.3 / 11px，三个面板 65.1 / 57.1 / 13px，kv 卡最小 9px；无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：616 字形（155,404 字节），缺字 0（首版用 ✗ 缺字 1，改为 ×） |
| qa-blank 空白带 | poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 50 / 上 43.5 / 右 50.5 / 下 34.5，墨迹行占比 91.0% |
| PDF 文本层 | pdftotext 抽取 | 4,892 字符，其中中文 2,586 字，可读 |
| 版式查重 | 与 023–025 及本期另两张对比 | "浅青竖版六级阶梯（左列纵向阶梯卡 + 右列三面板）"为 026 新版式；与 025 浅底竖版版本对照账 + 两泳道回放流程 + 触发器漏斗、023 竖版源码漏斗区间条、024 深底竖版账本区间图均不同（本张无表格、无漏斗、无 SVG 流程，以纵向阶梯卡为主体）；与本期 TAME 浅冷横版锚线图、MTR 深底横版预算地图亦不同 |

## 迭代记录
- v1：全部检查项干净，但阶梯卡与面板内部余量 68–261px（字号 11.5–11.8px、卡片松散）——非检查失败，属可读性再平衡。
- v1b（字号放大 10–15%、阶梯卡改为 flex 分配、补内容）：基座卡 L0–L2 flex 份额过小被压缩（scrollHeight 173 > clientHeight 138）并产生 1 处文字重叠；L5 / L4 卡仍余 105px。
- v2（终版，一次重做）：基座卡改为 flex:0 0 auto、L5 / L4 / L3 grow 调为 2.6 / 3.3 / 3.0；右列面板高 440 / 480 / 438；补"④ 协议救回读法"卡与"本仓读法"一条。重渲染：上表全部检查项干净。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
