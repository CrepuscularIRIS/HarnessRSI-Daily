# 2612.16674 · QA（selection-035）

- **状态：程序化实检通过、pending_visual_qa**（执行模型无图像输入，以下全部读数都是程序化实测；整体观感待有视觉的席位复核）。正式渲染共 2 次：第 1 次因文字对比度 4.24 < 4.5 判 fail，动用唯一一次重做；第 2 次全部首检项通过。
- 执行模型 glm-5.4[1m]；日期 2026-12-12；画布 2160 × 1646（PNG 4320 × 3292，2 倍；PDF 单页 1620 × 1235.04 pt）。
- 工具链（仓库既有）：`assets/build.py`（生成 poster.html，svgkit 静态自检）→ `assets/make_font.py`（pyftsubset，本机 Noto Sans CJK SC；粗体用系统字体）→ `assets/render_poster.js`（Playwright chromium headless，deviceScaleFactor 2，写 poster.png / poster.pdf / assets/render-check.json）。未加载外部字体；poster.html 内没有任何 http(s) 引用（只有 SVG 命名空间）。
- 版式：账页式横版——米色纸底、左侧通高账页红线、通栏细线分账，无卡片、无暗带、无分栏侧栏。与近三期（032 左深色通栏 / 竖版裁定门 / 深紫轨迹链；033 深炭双账 + 检查单矩阵 / 浅冷灰竖版回环链；034 淡鼠尾草三幕横流 + 下排三栏 / 竖版上暗下亮）及本期 2612.17171 的中轴交错竖版都不同骨架。
- 自绘示意：① 条形图、② 五步流程图、③ 胜 / 平 / 负计账格，均非原文图（见 SOURCE.md）。

## 迭代记录

构建期预检（不出成品；临时截图只写到 `/tmp/reel-035-preflight/`）：

1. 静态自检 1 轮：svgkit.lint 报流程图方框内行距过密，行距 22 → 24。
2. `diag_nat.js` / `diag_audit.js` 量高：按 main 各子块的自然高度回填画布高 H（1750 → 1730 → 1646）；分账容器类名 `.gc` 改 `.cols`（避免通用 LOWSLACK 误报）。
3. `diag_px.js` 临时截图 3 次：纸面内部空带（排除左侧账页红线一列）由 36 / 30.5 / 26 / 24 / 24 px 收到最大 22 px（改三个 SVG 的视图高、主块间距 16 → 12、分账上内边距 14 → 10）。

正式渲染：

- **第 1 次：fail。** 审计全 0，但 `qa_dom_ink.js` 最小对比度 4.24（3 个 DOM 文本：账页表"17.8%"、"13.0%　原样重跑同一父代时的回退水平"）。原因：build.py 的 CSS 格式字典把 RED 指到账页红 #C8433A，表内红色数字跟着用了亮红。
- **一次重做（同一轮内改 3 处，全部回填 `assets/build.py`）：**（1）`.ledger td.n.r` 与 `.li b.r` 的文字色改为深红 #B23A2E（对米底对比度 5.18；字典新增 REDT，`main::before` 的账页红线仍用 #C8433A）；（2）条形图"自噪声 13.0%"标签同改深红（虚线本身仍是账页红）；（3）流程图方框宽 352 → 350，使第 5 个方框的右边框不再压在 viewBox 右沿被裁掉一半。
- **第 2 次：通过。** 重做后先过构建期预检（lint ok；diag_audit 全 0；临时截图边距 64 / 0 / 65 / 0.5），再正式渲染；读数见下表。

## 首检项（第 2 次正式渲染的成品；读数来自该成品的实际运行）

| 检查 | 工具 | 读数 | 判定 |
|---|---|---|---|
| 数字表逐项对原文 | `assets/quote_check.py` + 逐行人工核对 | SOURCE.md 数字表 24 行；表与主张表引用的 89 句英文原文在缓存定位 89 / 89、缺 0。摘要三组数（93.3 对 29.2；16.3 对 10.5，p < 0.0001；17.8 对 20.1，自噪声 13.0）同出摘要一句；三行计账 28/1/11、38/1/1、30/4/6 逐格对 §5.3；8 胜 2 平 0 负（摘要）与 8 / 10 胜 0 负（§5.2）分开写 | 通过 |
| 海报数字 ↔ 数字表 | `assets/qa_numbers.py` | 海报上未入表的数字 0；表内有而海报没有的数字 0 | 通过 |
| DOM 溢出 / 裁切 / 交叠 / 面板裁切 | `render_poster.js` | overflow 0、clipped 0、overlaps 0、panelClipped 0 | 通过 |
| SVG 内部几何 | `render_poster.js` | svgIssues 0、svgInkOverlaps 0、svgShapeInk 0；字体已加载 | 通过 |
| 文字对比度与墨迹 | `qa_dom_ink.js` | 72 个 DOM 文本，最小对比度 4.99（≥ 4.5），低对比 0；自身无墨迹的文本 0；SVG 文本在方框内最小余量 13 | 通过 |
| 页边距 | `qa_pixels.py` | 左 64 / 右 64.5；上 0 / 下 0.5 是账页红线通高（设计如此，红线在 x = 64） | 通过 |
| 空带 | `qa_pixels.py` + `qa_fig.py` H 项 | 通用项为 []（红线通高使其恒为 0，不采信）；纸面内部空带（排除红线列）≥ 24 px：0 条，最大 22.0 px | 通过 |
| 行间清晰 | `qa_rows_all.py` / `qa_svg_rows.py` / `qa_bands.py` | 40 个 SVG 文本 29 对，对间最小空白 21 行；4 对相邻行最小空白 46 行；三图均无"无一致空白行"的行对，杂散像素 0 | 通过 |
| 多边形压文本 | `qa_shapes.py` | 3 个 SVG、4 个箭头多边形、相交 0 | 通过 |
| 分区密度 | `qa_density.js` | 刊头与 ①–⑤、页脚 7.8%–15.5%；② 为 50.7%（白底方框面积计入，不是文字密度） | 通过 |
| 专属实检 | `assets/qa_fig.py` | 28 / 28：A 六根条顶与数值一致（最大偏差 0.3 px）、条高成比例；B 自噪声虚线四个空档都在、条所在区间是条色；C 五个方框左右边框与白底、四支箭头线与箭头头部；D 三行计账格实数 28/1/11、38/1/1、30/4/6，第 41 格起为纸底；E 文本墨迹盒不出 viewBox；F SVG 文本全部有墨迹；G PDF 文本层 40 个数字记号全在（67 个视觉行、429 词）；H 见上 | 通过 |
| PDF | `pdfinfo` / `pdffonts` / `pdftotext` | 1 页，1620 × 1235.04 pt（= 画布 × 0.75）；Noto Sans CJK SC Regular / Bold 子集全部嵌入；文本层 3190 字符，其中中文 1358 | 通过 |
| 字体子集 | `make_font.py` | 527 字形，缺字 0 | 通过 |
| 换行预算 | `diag_lines.js` / `diag_nat.js` | 81 个叶文本，21 个多行；h1 两行（高 104 px） | 通过 |

## 检查脚本修正（改的是审计脚本，不是海报）

`qa_fig.py` 在第 1 次渲染的产物上修了 4 处取样缺陷，全部在第 2 次渲染之前修完：

- （a）"条所在区间该行为条色"第三组误比账页红，改为比演化条的深青；
- （b）流程方框边框取样落在 1.4 px 描边的抗锯齿外沿，改为按"比纸底暗 ≥ 90"判左右边、框内为白；
- （c）计账格空心格的环描边压在格左边线上，环采样由格内 +1 移到格左边线；
- （d）PDF 词框里 "<" 被转义成 "&lt;"，对词做 html.unescape 后再比对。

修正后对第 1 次产物复跑：27 / 28；唯一不过的是第 5 个方框右边框——那是真实缺陷（描边被 viewBox 裁掉一半），已在重做中修掉。

## 收工自检（预检修改是否都进了成品）

- 行距 24、H = 1646、`.cols`、主块间距 12、分账上内边距 10：都在 `assets/build.py`，最终 poster.html 的画布为 2160 × 1646，diag_nat 量得 main 自然高度 = 1646（无溢出）。
- 重做的 3 处：poster.html 中 `.ledger td.n.r{color:#B23A2E}`、`.li b.r{color:#B23A2E}`；`<text … fill="#B23A2E">自噪声 13.0%</text>`；流程图五个方框 width = 350（右沿 1990，距 viewBox 右沿 10）。成品 PNG 上由 `qa_fig.py` C 项实测：五个方框右边框均为 #B9AF9C。
- 本表读数全部取自第 2 次渲染成品的复跑，没有照抄第 1 次的读数。

## 未修复的已知问题

无程序化可检的未修复项。以下只有带视觉的席位才能确认，本席无法核对（pending_visual_qa）：整体观感、字号层级是否合读、账页红线与其左侧 64 px 空白、右侧 64.5 px 空白的视觉平衡、自绘条形图与计账格的实际辨识度。

## 未上海报的缓存可见读数及原因

见 SOURCE.md 同名一节（§5.4 的 372 行 / 253 行、Gen 2 的 33 / 50、各划分的篇数与题数；被缓存剥离的数值一律不补写）。

## 阅读备注（不改 L2 记录）

见 SOURCE.md 同名一节：摘要四个百分数的评测集、64.1% / 77.5% 记在 M_T 上、Table 1 Part A / B 的归属在缓存内核实不到。海报都按摘要口径写并在 ⑥ 写明。

## L2 核对结论

逐项核对 L2 记录（inc-l2-48：P3 / confirmed / to_l3 / high；F1、F2；judgment；H32、H31、H19 共 9 条子卡判断）所依据的原文表述，均能在缓存中定位；未发现改变档位或 q1 / q3 / q4 的实质错误。Correction：0 条。

## 接手复核（selection-035 收尾席 agent-188，2026-12-12）

前席上下文耗尽中断。本席未改海报、未改 `assets/build.py` 与任何检查脚本，只在最终成品（第 2 次正式渲染，PDF CreationDate 09:43:12）上复跑：

- 可复现性：在临时副本里重跑 `assets/build.py` → `poster.html` 与仓库内成品逐字节一致；`assets/make_font.py` → 字体子集逐字节一致（527 字形、缺字 0）；`assets/render_poster.js` 重新出图 → `poster.png` 逐像素一致（4320 × 3292，sha256 相同）、PDF 文本层一致（3190 字符）、`render-check.json` 一致。09:42 的预检截图（`/tmp/reel-035-preflight/`）与最终 PNG 逐字节一致。
- 首检表 14 行读数逐项复现：quote_check 89 / 89、缺 0；qa_numbers 24 行双向无缺；审计 overflow 0 · clipped 0 · overlaps 0 · panelClipped 0 · svgIssues 0 · svgInkOverlaps 0 · svgShapeInk 0、字体已加载、mainScroll = 1646；qa_dom_ink 72 个文本、最小对比度 4.99、SVG 文本在方框内最小余量 13；qa_pixels 左 64 / 右 64.5 / 上 0 / 下 0.5 px；qa_fig 28 / 28（D 三行计账 28 / 1 / 11、38 / 1 / 1、30 / 4 / 6；G PDF 文本层 40 个记号、67 个视觉行、429 词；H 纸面内部空带 ≥ 24 px 为 0 条、最大 22.0 px）；qa_rows_all 40 个文本 29 对、最小空白 21 行；qa_svg_rows 4 对、最小空白 46 行；qa_bands 三图无"无一致空白行"的行对、杂散像素 0；qa_shapes 3 个 SVG、4 个箭头多边形、相交 0；qa_density 刊头 11.6%、①–⑤ 7.8% / 50.7% / 12.5% / 8.5% / 11.6%、页脚 15.5%；PDF 1 页 1620 × 1235.04 pt、Noto Sans CJK SC Regular / Bold 子集嵌入、文本层 3190 字符（中文 1358）；diag_lines 81 个叶文本、21 个多行、h1 两行（104 px）；diag_nat main 自然高度 = 1646。
- 迭代记录自洽：正式渲染 2 次，重做 1 次（第 1 次对比度 4.24 → 回填 build.py 改 3 处 → 第 2 次 4.99），未超"每张至多一次重做"；首检表读数确实出自第 2 次渲染的成品。
- 事实：本席把数字表 24 行、主张表 25 行逐行对缓存全文（摘要、§1、§3–§5、Limitations）复核。海报没有引用缓存不可见的数字；题名照原文全称；"谁对谁"分开写——摘要的 IMO-GradingBench 8 胜 2 平 0 负与 §5.2 的 IMO-Reserve 8 / 10 胜 0 负不合并，EB-Full / EB-Stats 各自对 Orig，64.1% / 77.5% 不拆开对应。补一条读注（已同步写进 SOURCE.md 阅读备注）：EB-Full 两行 W / T / L 的对照对象（Orig）在缓存该句未显式写出，按配对研究设计读作对 Orig。
- 更正：SOURCE.md 两处元数据笔误由本席改正——文首主卡清单误抄成他张的 evidence_gated_retention + attribute_and_patch_incumbent，按 L2 记录改为 diagnose_self_improvement + make_the_improver_editable + evidence_gated_retention；文末"L2 核对结论"把 q1 误写成 asserted，改为 measured_own（L1 与 L2 记录均为 measured_own）。海报成品与 L2 记录均未改。状态仍为程序化实检通过、pending_visual_qa。
