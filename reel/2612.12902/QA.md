# 2612.12902 · QA（selection-034）

- **状态：程序化实检通过、pending_visual_qa。** 执行模型 glm-5.4[1m] 无图像输入，未目视查看渲染图；下列结果全部来自程序化检查。
- 画布 2160 × 1536 CSS px；`poster.png` 4320 × 3072（deviceScaleFactor 2）；`poster.pdf` 1 页 1620 × 1152 pt；`poster.html` 为可编辑源（生成器 `assets/build.py`）。
- 版式：淡鼠尾草底"三幕横流 + 下排三栏"（① 一个分数两个量 → ② 缺口变宽 → ③ 冻结池重放；④ 路线与边界 · ⑤ 非权重部件 · ⑥ 读法边界）。与近三期不同：032 的三张是深藏青通栏循环 / 淡赭竖版裁定门 / 深紫横版轨迹链，033 的两张是深炭横版双账 + 检查单矩阵 / 浅冷灰竖版回环链，本张是浅底三幕箭头流 + 斜线图 + 截断条形。字体：本机 Noto Sans CJK SC 子集（`assets/fonts/poster.woff2`，564 字形，缺字 0），HTML 内无外部字体与外部资源（仅 SVG 命名空间字符串）。

## 首检项（最终版 v5）

| # | 项目 | 工具 | 结果 |
|---|---|---|---|
| 1 | **数字表逐项对原文** | `assets/quote_check.py` + 人工对照 | SOURCE.md 数字表 38 行、主张表 14 行，逐行定位到节 / 表；quote_check 92 句 92 命中、0 缺失（其中 3 句先人工在缓存定位、后补入脚本）。核对中改掉 6 处不贴原文的措辞（见迭代记录 v4 → v5） |
| 2 | DOM 溢出 / 交叠 / 文字裁切 | `assets/render_poster.js` | overflow 0 · clipped 0 · overlaps 0 · panelClipped 0 · mainScroll = 1536 = 画布高 |
| 3 | 面板底部余量 | 同上（bottomSlack） | ① 43.4 · ② 38 · ③ 19 · ④ 19.1 · ⑤ 42.7 · ⑥ 26.2 px（内容不贴底，全部 flex 子项 flex:0 0 auto，行高给定） |
| 4 | SVG 文本 em 盒：出界 / 互叠 / 压圆点 / 被线穿 | 同上（svgIssues） | 0 |
| 5 | SVG 文本墨迹盒互叠、线与圆点穿字 | 同上（svgInkOverlaps / svgShapeInk） | 0 / 0 |
| 6 | 对比度与自身墨迹 | `assets/qa_dom_ink.js` | 98 个 DOM 文本，最小对比度 4.72（≥ 4.5）；无"有文本无墨迹"；方框内 SVG 标签 20 个，四边余量最小 4 px，无紧张项 |
| 7 | 像素级墨迹边距 / 占比 / 空白带 | `assets/qa_pixels.py` | 左 47 · 上 43.5 · 右 48.5 · 下 43 px；墨迹占比 0.876；墨迹框内 ≥ 24 px 空带 0 条 |
| 8 | 全页横向空白行（行间无碰行） | `assets/qa_rows_all.py` | 83 个文本、62 个相邻对，0 对之间无空白行，最小空白 9 行（2×） |
| 9 | 图内文本行间 | `assets/qa_svg_rows.py` | 83 个 SVG 文本全部有墨迹；5 个相邻对，0 对无空白行，最小空白 17 行（2×） |
| 10 | 纵向均匀性（碰行 / 残点） | `assets/qa_bands.py` | 8 个 SVG，4 个文本对全部有均匀空白行，残点 0 |
| 11 | 图内示意元素几何相交 | `assets/qa_shapes.py` + 像素复核 | qa_shapes 报 3 处**外接框**相交（② 楔形斜线带的包围盒压到数值标签 39.0 / 48.9 / 50.9 的墨迹盒）；楔形是斜边，按像素复核三个标签墨迹盒内斜线带像素 = 0（`assets/qa_fig.py` ④b） |
| 12 | 点位 / 条长成比例 + 像素 | `assets/qa_fig.py`（本张专属） | 36 项全过：8 个圆点坐标 = top + (75 − v) × 2、圆心与 ±2 px 为系列色、上下 6.5 px 不是；两条系列线在 x = 200 / 300 / 400 的像素落在内插 y ± 3 px 内；两线之间斜线带无空白（4 处）；选择器条 w = (v − 40) × 42、分层条 w = v × 300 / 11.7，PNG 像素左右沿与预期相差 ≤ 2 设备像素（7 条）；标签墨迹盒内无斜线带像素（3 处）；文本墨迹盒不越出 viewBox；PDF 文本层含海报全部 74 个数字记号 |
| 13 | PDF 文本层与字体 | `pdfinfo` / `pdffonts` / `pdftotext` | 1 页；字体 NotoSansCJKsc Regular / Bold，全部嵌入 + 子集；文本层 4017 字符，其中汉字 1892 |
| 14 | 外部资源 | grep | 无 `<link>` / ``import` / 外部 URL |

## 迭代记录（同一重做轮内共 5 次渲染，逐次如实记录）

| 版 | 画布 | 改动 | 渲染检查 | 判定 |
|---|---|---|---|---|
| v1 渲染 1 | 2160 × 1640 | 初版 | overflow / clipped / overlaps / panelClipped 均 0；svgIssues **8**：② 图标题 "LiveCodeBench" 与表头"轮 0" em 盒相交（ix 22.9 / iy 5）；② 图 4 个圆点下方数值标签被判 text-circle-overlap（标签 em 盒顶距圆心 4 px < 半径 4.5）；③ 选择器条 3 个刻度线末端入刻度标签 em 盒（墨迹未触）；面板底部余量 41–69 px，过大 | **fail** → 进入唯一一次重做 |
| v2 渲染 2 | 2160 × 1604 | 标题 x 64 → 12；realized 标签 baseline cy + 19 → + 20.5；刻度线止于 172.5；r1 656 → 634、r2 606 → 580；上下内边距 44 / 26 → 40 / 30 | 全部 0；余量最小 19 | 像素下边距 111 px（刊头实际高度小于预估，画布偏高）→ 同轮继续 |
| v3 渲染 3 | 2160 × 1536 | 画布高 1604 → 1536 | 全部 0；余量 43.4 / 38 / 19 / 19.1 / 42.7 / 26.2；像素边距 48 / 43.5 / 48.5 / 43 | `qa_dom_ink`：刊头 kicker 对比度 4.18（#B5522A 压页底色）< 4.5 → 同轮继续 |
| v4 渲染 4 | 2160 × 1536 | kicker 颜色 → #A3481F | 全部 0；最小对比度 4.72；`qa_fig` 35 / 35 | 程序项全过；随后做"数字表逐项对原文"，发现 6 处措辞不贴原文 → 同轮继续 |
| v5 渲染 5（最终） | 2160 × 1536 | ① 标题行 2 补"AppWorld 上"（8.7 → 23.8 原文限定 AppWorld）；② 导语"选择器固定"改为原文口径"这些修改主要增强生成"；③ ④ 图注写明分层增益句未重申对照、同段上文为成对提示选择器；④ "瓶颈是证据能否标注"改为"限制增益的是稀疏监督，不是标签噪声或模型容量"；⑤ "AppWorld 消融"改为"§4 消融"（该句未点名基准）；⑥ 去掉 Weaver 前的"静态的"（原文无此限定） | 全部 0；余量同 v3；边距 47 / 43.5 / 48.5 / 43 | **程序化实检通过、pending_visual_qa** |

说明：v1 → v2 之间用 `assets/diag_bbox.js`（只量 DOM、不出图）量得 em 盒实际高度为 1.46 × 字号、上沿在 baseline − 1.15 × 字号，据此重排标签。`qa_fig.py` 自身在 v3 / v4 期间修过几处脚本缺陷（render-check 的 SVG 序号含 2 个幕间箭头、rect 属性含 rx、圆点横向紧邻同色系列线；另有一处判定过宽——文字次像素抗锯齿的橙黄描边被误计为斜线带），修的是检查脚本，不是海报；修完后对 v5 重跑结果一致。

## 未覆盖项（需目视复核）

- 配色观感、斜线带与连线的视觉层次、圆点在窄缺口处（LiveCodeBench 轮 0 两点相距 10.2 px）是否显得粘连、标题断行节奏——程序无法判断。
- 复核入口：`reel/2612.12902/poster.png`；本张只重做一轮，未做第二轮。

## 复现命令（在 `reel/2612.12902/` 下）

```bash
python3 assets/build.py && python3 assets/make_font.py . && node assets/render_poster.js
python3 assets/quote_check.py && python3 assets/qa_fig.py
python3 assets/qa_pixels.py . 2160 1536 '#E8EDDD' && node assets/qa_dom_ink.js
python3 assets/qa_bands.py . 2160 && python3 assets/qa_rows_all.py . 2160 E8EDDD && python3 assets/qa_svg_rows.py . 2160 E8EDDD && python3 assets/qa_shapes.py
```

（`assets/render-check.json`、`assets/qa_fig.json` 为渲染与检查的本地输出，被 `.gitignore` 的 `*.json` 忽略，不入库。）
