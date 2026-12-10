# 2612.11786 · QA（selection-034）

- **状态：程序化实检通过、pending_visual_qa。** 执行模型 glm-5.4[1m] 无图像输入，未目视查看渲染图；下列结果全部来自程序化检查。
- 画布 1600 × 2237 CSS px（竖版）；`poster.png` 3200 × 4474（deviceScaleFactor 2）；`poster.pdf` 1 页 1200 × 1678.08 pt；`poster.html` 为可编辑源（生成器 `assets/build.py`）。
- 版式：上暗下亮横断——深牛血红暗带（刊头 + 两行标题 + 导语 + 图① 两卡 + 匹配条，高 517 px），下接暖亚麻底四个白面板（② 三泳道 · ③ 何时有用 + 配平对照 · ④ 两轮探针 · ⑤ 读法边界）。与近三期不同：032 的三张是深藏青横版循环 / 淡赭竖版裁定门 / 深紫横版轨迹链，033 的两张是深炭横版双账 / 浅冷灰竖版回环链，本期另一张（2612.12902）是浅底三幕横流；本张是暗带 + 竖排面板的泳道图。字体：本机 Noto Sans CJK SC 子集（`assets/fonts/poster.woff2`，599 字形，缺字 0），HTML 内无外部字体与外部资源（仅 SVG 命名空间字符串）。

## 首检项（最终版 v6）

| # | 项目 | 工具 | 结果 |
|---|---|---|---|
| 1 | **数字表逐项对原文** | `assets/quote_check.py` + 人工对照 | SOURCE.md 数字与计数表 20 行、主张表 22 行，逐行定位到节 / 表；quote_check 99 句 99 命中、0 缺失（其中 3 句先人工定位、后补入脚本）。缓存可见数字仅 1 / 2 / 3 / 4 / 5 / 6 / 12 / 15% / 20 / 95% / 100，海报只在可见处用数字。核对中改掉 2 处（见迭代记录 v4 → v6） |
| 2 | DOM 溢出 / 交叠 / 文字裁切 | `assets/render_poster.js` | overflow 0 · clipped 0 · overlaps 0 · panelClipped 0 · mainScroll = 2237 = 画布高 |
| 3 | 面板底部余量 | 同上（bottomSlack） | 四个面板均 19 px（内容驱动高度 + 下内边距 18 px；全部 flex 子项 flex:0 0 auto） |
| 4 | SVG 文本 em 盒：出界 / 互叠 / 压圆点 / 被线穿 | 同上（svgIssues） | 0 |
| 5 | SVG 文本墨迹盒互叠、线与圆点穿字 | 同上（svgInkOverlaps / svgShapeInk） | 0 / 0 |
| 6 | 对比度与自身墨迹 | `assets/qa_dom_ink.js` | 66 个 DOM 文本，最小对比度 5.59（≥ 4.5；暗带上按逐层合成的背景色计算）；无"有文本无墨迹"；方框内 SVG 标签 42 个，四边余量最小 6 px，无紧张项 |
| 7 | 像素级边距 / 空白带 | `assets/qa_pixels.py` + `assets/qa_fig.py` ① | qa_pixels 以页底色计：暗带整片算墨迹，故左 / 上 / 右读数为 0（口径所限，不采用）；qa_fig 分区实测：暗带内容左 48 · 上 48 · 右 48.5 px，浅底内容左 48 · 右 48.5 px（与暗带一致），页面下边距 38 px；墨迹框内 ≥ 24 px 空带 0 条；暗带与浅底分界处无渐变杂带 |
| 8 | 全页横向空白行 | `assets/qa_rows_all.py` | 57 个 SVG 文本、41 个相邻对，0 对之间无空白行，最小空白 11 行（2×） |
| 9 | 图内文本行间 | `assets/qa_svg_rows.py` | 57 个 SVG 文本全部有墨迹；2 个相邻对，0 对无空白行，最小空白 53 行（2×） |
| 10 | 纵向均匀性（碰行 / 残点） | `assets/qa_bands.py` | 5 个 SVG，2 个文本对全部有均匀空白行，残点 0 |
| 11 | 图内示意元素几何相交 | `assets/qa_shapes.py` + `assets/qa_fig.py` ③④ | 8 个箭头头部与 57 个文本墨迹盒相交 0 处；阶梯图三行阶段框 2 / 4 / 3、同行间隙 ≥ 20、箭头 6 个；探针图 5 个框全在 viewBox 内、三个数据角色框两两间隙 ≥ 16、箭头 2 个 |
| 12 | 泳道令牌与像素 | `assets/qa_fig.py` ② | 12 个令牌（3 泳道 × 4 轮）全部实心，角内像素 = 令牌底色；Root-local 四轮均"1 条"，两个历史臂逐轮 1 / 2 / 3 / t 条且两臂相同 |
| 13 | PDF 文本层与字体 | `pdfinfo` / `pdffonts` / `pdftotext` | 1 页；字体 NotoSansCJKsc Regular / Bold，全部嵌入 + 子集；文本层 3698 字符，其中汉字 2038；海报可见文本的 20 个数字记号全部在文本层 |
| 14 | 外部资源 | grep | 无 `<link>` / ``import` / 外部 URL |

## 迭代记录（同一重做轮内共 6 次渲染，逐次如实记录）

| 版 | 画布 | 改动 | 渲染检查 | 判定 |
|---|---|---|---|---|
| v1 渲染 1 | 1600 × 2184 | 初版 | overflow / clipped / overlaps / panelClipped / svgIssues 等 7 项中 6 项为 0、对比度最小 5.59；但内容高 2214 > 画布 2184：**overflow 1，页脚第二行被裁出画布**（画布高度低估 30 px） | **fail** → 进入唯一一次重做 |
| v2 渲染 2 | 1600 × 2214 | 画布高按实测内容改为 2214；右侧着色框改 `align-self:start`（不再被拉伸出框内空白） | 全部 0；页面下边距 38 | ③ 左栏 320 px、右栏 232 px，失衡 88 px → 同轮继续 |
| v3 渲染 3 | 1600 × 2214 | ③ 右栏补"为何做"与"结论"两行（§5.3、§6 原文） | 全部 0；左右 320 / 305 | 本张专属实检脚本发现泳道图缺陷 → 同轮继续 |
| v4 渲染 4 | 1600 × 2214 | （生成器语法错误两次未出图，不计渲染；修好后出图） | 渲染项全部 0 | `qa_fig` 报令牌 22 / 27：**Lineage-history 泳道被画成与 Root-local 相同**（生成器实心判定写错），且"虚线令牌"的画法依赖被剥离的符号（Root-local 每轮可见哪一条要求）→ 同轮继续 |
| v5 渲染 5 | 1600 × 2214 | 泳道令牌改为"该轮可见的要求记录条数"（Root-local 每轮 1 条；两个历史臂 1 / 2 / 3 / t 条），图注改写并写明符号被剥离 | 全部 0；`qa_fig`（脚本同步改写后）17 / 17 | 逐句核对文案，改 1 处 → 同轮继续 |
| v6 渲染 6（最终） | 1600 × 2237 | ⑤ 一条边界从"判据是事后归纳"改为"是作者对基准的事先划分（§4.1），本文没有给出可操作的检测器"（贴原文）；因该条多出一行，画布高 2214 → 2237 | 全部 0；面板余量 19 × 4；下边距 38 | **程序化实检通过、pending_visual_qa** |

说明：`qa_fig.py` 自身在本轮内改写过两次（令牌计数口径随画法变更；标签匹配先误收表头文本，后限定为令牌文字色），修的是检查脚本；最终版对 v6 重跑 17 / 17。`assets/diag_layout.js`（只量 DOM、不出图）用于量区块高度与左右栏失衡。

## 未覆盖项（需目视复核）

- 暗带配色与金色强调的观感、泳道底色三档的区分度、两张小图（星形 / 分叉链）是否一眼可读、⑤ 左栏末行与右侧框底部的 25 px 落差——程序无法判断。
- 复核入口：`reel/2612.11786/poster.png`；本张只重做一轮，未做第二轮。

## 复现命令（在 `reel/2612.11786/` 下）

```bash
python3 assets/build.py && python3 assets/make_font.py . && node assets/render_poster.js
python3 assets/quote_check.py && python3 assets/qa_fig.py
python3 assets/qa_pixels.py . 1600 2237 '#F5EFE8' && node assets/qa_dom_ink.js
python3 assets/qa_bands.py . 1600 && python3 assets/qa_rows_all.py . 1600 F5EFE8 && python3 assets/qa_svg_rows.py . 1600 F5EFE8 && python3 assets/qa_shapes.py
```

（`assets/render-check.json`、`assets/qa_fig.json` 为渲染与检查的本地输出，被 `.gitignore` 的 `*.json` 忽略，不入库。）
