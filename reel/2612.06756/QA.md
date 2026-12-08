# 2612.06756 · poster QA 记录

- 版式：1800×1320 **左深藏青通栏（604px）+ 右浅纸面**横版"两车道循环 + 分配器 + 两个信号 ｜ 跨检查点配对矩阵（4×4，虚线 = 未报告）+ 失配缺口条 · 三卡 · 七条分配规则阶梯（折线示意）+ CoEvo 读数卡 · 读法边界 / 对本仓读者"（左栏：刊头 + 两行标题 + 导语 + 循环图 + 两信号卡 + 混合解释注 + 来源行；右栏：副题 + 导语 + 矩阵图 + 三卡 + 规则阶梯 + 底部两卡）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（pdftotext 中文；边距 / 空带项因左通栏而改由 qa_split.py 量）+ assets/qa_svg_rows.py（SVG 文本墨迹存在性）+ assets/qa_dom_ink.js / qa_dom_ink_px.py（DOM 叶文本对比度 + 2× PNG 内自身墨迹；SVG 文本 em 盒留在方框内）+ **本期新增 assets/qa_split.py**（分栏版式：右纸面区对纸底色的墨迹包围盒边距与空带；左栏亮像素对栏四边边距；左栏 SVG 相邻文本行之间逐行一致性空带）

## 检查项与结果（对实际渲染产物，终版 = v2 渲染 4）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight / scrollWidth | 0 处；scrollHeight 1320 = clientHeight = 画布，scrollWidth 1800 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处 |
| qa-extra 容器底部余量 | .panel / .kv 内最底子元素底边到容器底边 | 三张 kv 卡 26.8 / 9 / 9 px（均为 padding，无贴底）；底部两卡 flex 撑满，内容未溢出（qa-geo 0） |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处（72 条 DOM 叶文本） |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（两张 SVG 共 78 条文本） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/圆穿文本墨迹 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处 |
| SVG 文本像素实检 | qa_svg_rows.py：78 条文本墨迹盒映射到 2× PNG，盒内墨迹 | 78 条全部有墨迹；同列相邻行空带项在左通栏上以页面底色计不适用（三对被判"无空白行"全在左栏 SVG，栏底色与页面底色差 >80），改由 qa_split.py 逐行一致性复核：三对相邻行之间 51 / 15 / 11 设备行**全部为一致行**（0 杂散像素） |
| 分栏像素审计 | qa_split.py（纸底 #f3f1ea，阈值 24） | 右纸面区墨迹边距 左 32 / 上 35 / 右 36.5 / 下 22.5 CSS px，内部 ≥24px 空带 0 条；左栏亮像素（文字 / 描边）对栏四边 34 / 34.5 / 上 39 / 下 26.5 px；左栏 SVG 31 条文本全部有亮墨迹 |
| DOM 文本渲染存在性与对比度 | qa_dom_ink.js：72 条叶文本的文字色对有效背景色（祖先 rgba 逐层合成）对比度；2× PNG 内文本矩形中是否有更接近文字色的像素 | 72 条全部有自身墨迹；最低对比度 4.5:1（刊头小字，已由 #c98a1b 调到 #d9a03a），低于 4.5:1 的 0 条 |
| SVG 标签是否留在方框内 | qa_dom_ink.js：39 条落在 rect 内的 SVG 文本，em 盒到方框四边的距离 | 最小 7（viewBox 单位），< 4 的 0 条 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：575 字形（150,100 字节），缺字 0（首版下标数字 ₀₁₂₃₄₆ 不在 TTC face 2 内，改为普通数字后缺字 0） |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,113 字符，其中中文 1,790 字，可读；1 页，1350×990 pt = 1800×1320 px |
| 版式查重 | 与 029–031 已发布版式对比（031 无发布） | "左深色通栏两车道循环 + 右纸面 4×4 检查点热格 + 规则阶梯"为 032 新版式：与 030 深墨绿横版七行分段条 + 两列斜线交叉 + 三发现卡、029 冷白灰蓝横版谱系分叉 + 编辑者交换交叉点阵 + 消融三联 / 暖米纸竖版双谱系括线 + 嵌套包络 + 等价带区间图均不同（本张不用谱系树 / 区间图 / 分段条 / 象限；跨检查点矩阵是本张主图，Gödel 一张用的是交叉点阵而非格子矩阵；左右分栏通栏在近三期未出现） |

## 迭代记录

- 排版前：子集字体首次生成缺字 6（下标数字不在 TTC face 2），改用普通数字后缺字 0；首版按"左栏 flex 列 + 来源行 margin-top:auto、右栏固定高度 SVG + 底部两卡 flex:1、kv 卡 flex:0 0 auto"留余量。
- v1（画布 1800×1320）：qa-geo 0 / 裁切 0 / 重叠 0 / 面板压缩 0 / 墨迹盒相交 0 / 线穿墨迹 0 / 缺字 0；**SVG 度量盒 9 处**——① 矩阵图右侧 HASE 注一行越出 viewBox（右 1143.9 > 1128）；② 规则阶梯右栏 7 行说明越出 viewBox（最远右 1230 > 1128）；③ "B2 成功过滤（HarnessForge）"与 x=150 的说明行度量盒相交（ix 19.8）。另像素审计发现"最远配对 13.6 点"文字落在条形上。判 fail → 一次重做。
- v2 渲染 1（一次重做内）：HASE 注缩短为一行；失配缺口两条改按 5.2 : 13.6 成比例、标签放条右侧；规则说明整体右移到 x=260；右栏说明改为 13.6px 行距的 14 行。结果：越出 0，但**行距 13.6 < CJK em 盒高度**，右栏 9 对相邻行度量盒相交（iy 2.4）。
- v2 渲染 2（一次重做内）：把规则阶梯右栏说明从 SVG 移到 DOM 卡（自动换行，走片段矩形而非 em 盒），SVG 收窄到 830 宽。结果：DOM 与 SVG 全部 0；qa_dom_ink 报 3 条低对比度——右栏两处 small 标签沿用了左栏的浅色（3.98 / 1.96）、金卡标题 3.44。
- v2 渲染 3（一次重做内）：右栏 small 标签改 #56636f、金卡标题改 #7d5206、边框加深。结果：全部 0；最低对比度 4.5。
- v2 渲染 4（终版，一次重做内，刊头小字 #c98a1b → #d9a03a，无版式改动）：全部检查项重跑干净（上表）；qa_split 分栏审计通过。
- 审计脚本说明（海报未改）：通用 qa_pixels.py 与 qa_svg_rows.py 以单一页面底色计墨迹，左深色通栏使左 / 上 / 下边距读成 0、ink_ratio 读成 1.0、左栏相邻行读成"无空白行"——属脚本对该版式的不适用，不是渲染缺陷；因此新增 qa_split.py 分区复核（见上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；v1 判 fail 后一次重做，重做内 4 次渲染后通过）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 对比度 / 文本层 / 分栏边距），非人眼确认；发布请以本记录 + PNG 快速目验为准。
