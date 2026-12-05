# 2612.04773 · poster QA 记录

- 版式：1500×1764 暖米纸底竖版"双谱系 block + 嵌套包络 · 区间图 + 四研究表 · 过程证据 · 边界"（顶：两行标题 + 导语；行 A：全宽 SVG——① 一个 block：种子改进器 I0 分叉为 R / F 两条谱系（括线箭头）、四实例切分框、R 改了自己没改产出框、先例与差别框 ｜ ② 嵌套资源包络三层嵌套框 + 最坏情形准入 + 读法注 ③ 决策规则；行 B：区间图（横轴 −0.10…+0.08，±δ 等价带，Study 1 / 3 / 4 的 90% / 95% 区间条 + F 增益菱形）+ 四研究表 + 读法注；行 C：左 过程证据四卡 ｜ 右 读法边界七条 + 与 ready 池的轴差异 + 对闭环的用法；底：来源行）
- 渲染链：poster.html（子集字体 assets/fonts/poster.woff2，assets/make_font.py 用 pyftsubset 从 Noto Sans CJK SC TTC face 2 按海报用字生成）→ Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor 2）→ assets/render_poster.js → poster.png / poster.pdf（@page 同尺寸、printBackground）；不加载外部字体
- 审计工件：assets/render-check.json（qa-geo / qa-extra：叶文本裁切、逐片段重叠、overflow:hidden 祖先压缩、容器底部余量、SVG 字体度量盒几何、SVG 墨迹盒几何、线段/圆与文本墨迹盒相交、字体）+ assets/qa_pixels.py（墨迹包围盒边距、墨迹占比、≥24px 空带、pdftotext 中文）+ assets/qa_svg_rows.py（每条 SVG 文本的墨迹存在性 + 同列相邻文本行间全空白设备行）

## 检查项与结果（对实际渲染产物，终版 = v2）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的非 SVG 元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1764 = clientHeight = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 面板压缩裁切 | overflow:hidden 祖先 scrollHeight/Width > client+1 | 0 处（v1 有 1 处，见迭代） |
| qa-extra 容器底部余量 | .panel / .kv 内最底子元素底边到容器底边 | 四个 panel 余量 13 / 36.9 / 42.7 / 17.7 px；卡片类 9px（padding），无贴底 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形两两交叠（>2×2px） | 0 处 |
| qa-extra SVG 内部几何（字体度量盒） | 文本度量盒越出 viewBox / 两两重叠 / 文本与圆交叠 / 线段穿文本度量盒 | 全部 0 处（v1 有 6 条、v2 渲染 1 有 3 条，见迭代） |
| qa-extra SVG 内部几何（墨迹盒） | canvas measureText actualBoundingBox；两两相交（>0.5px）；线段/圆穿文本墨迹 | 墨迹盒两两相交 0 处；线段/圆穿文本墨迹 0 处（主图 + 区间图共 58 条文本） |
| SVG 文本像素实检 | qa_svg_rows.py：墨迹盒映射到 2× PNG，盒内墨迹像素；同列相邻文本行间全空白设备行 | 58 条文本全部有墨迹；7 对相邻行全部有空白行，最少 13 设备行（= 6.5 CSS px） |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：592 字形（148,380 字节），缺字 0 |
| qa-blank 空白带 | qa_pixels.py：poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 空带 | 0 条 |
| 像素级墨迹边距 | 2× PNG 换算 CSS px | 左 44 / 上 39.5 / 右 44.5 / 下 32.5，墨迹行占比 91.1% |
| PDF 文本层 | pdftotext 抽取；pdfinfo | 4,765 字符，其中中文 2,184 字，可读；1 页，1125.12×1323.12 pt = 1500×1764 px |
| 版式查重 | 与 026–028 已发布版式对比 | "竖版双谱系括线分叉 + 三层嵌套包络框 + 等价带区间图"为 029 新版式；与 028 淡紫灰竖版参与阶梯 + 转移四格、027 深炭竖版八家预设清点表 + 象限图、026 浅青竖版六级阶梯、025 浅底竖版版本对照账 + 两泳道均不同（本张不用阶梯 / 漏斗 / 泳道 / 四格 / 象限 / 清点表，核心图是"分叉谱系 + 嵌套配额 + 置信区间条"） |

## 迭代记录
- v1（画布 1500×1800）：qa-geo 0 / 裁切 0 / 重叠 0 / 缺字 0 / 空带 0 / scrollHeight 1800；**面板压缩 1 处**（行 A sh 489 > 468：读法注四行超出预算）+ **SVG 度量盒 6 条**（①栏 R / F 谱系的说明行伸进右侧"四实例"框，3 条 text-text 交叠；区间图三行行标签 text-anchor=end 在 x=140，em 盒左沿越出 viewBox）+ **墨迹盒相交 4 条**（同一原因）+ qa_svg_rows 1 对相邻行无空白（R 的两行说明只隔 14px）。判 fail → 一次重做。
- v2 渲染 1（一次重做内）：行 A 470→504；①栏三个框加宽右移（220→300 / 330→300 / 446→398），说明行拆成短行；区间图横轴 x0 150→200、行标签锚点 140→188、数值标签缩短。结果：面板压缩 0，但 **SVG 度量盒 3 条 + 墨迹盒 1 条 + 相邻行无空白 1 对**——R 的两行说明（y 98 / 112）落在 F 谱系方框（y 100–136）的高度范围内。
- v2 渲染 2（一次重做内）：①栏谱系列重建——种子框 y 60–116、括线分叉到 R 框（y 28–64）与 F 框（y 112–148），R 说明在 y 80 / 96、F 说明在 y 164 / 180；画布 1800→1758（按像素边距实测内容高度）。结果：SVG 全部 0、空带 0，但 **scrollHeight 1760 > 1758**（2px）。
- v2 渲染 3（一次重做内）：画布 1758→1764。结果：全部检查项 0，行 C 右面板底部空 132.8px。
- v2 渲染 4（一次重做内）：行 C 右面板补两条（预注册时间线、本篇不主张什么），行 A 读法注相应缩短。结果：全部检查项 0，面板余量 13 / 36.9 / 42.7 / 17.7，**通过**。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做内 4 次渲染后通过）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（DOM 几何 / 字体 cmap / 墨迹盒测量 / 像素扫描 / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
