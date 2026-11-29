# 2611.29306 · poster QA 记录

- 版式：1700×1500 深色横版"同源分叉 · 三段门"（左：同一状态出发的候选/替身双轨迹示意 + Prop.1 + 穷举证据；右：构造替身 → 双序比较 → 入态控制三段门；底：九骨干 AUC 箭头图 + RQ3 十代退化柱 + 边界卡）
- 渲染链：poster.html → Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor=2）→ poster.png / poster.pdf（@page 同尺寸、printBackground）
- 审计工件：assets/render-check.json（qa-geo / qa-extra）+ assets/qa_pixels.py 输出（qa-blank / 边距 / PDF 文本层）

## 检查项与结果（对实际渲染产物，终版 = v2）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1500 = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形（getClientRects）两两交叠（>2×2px） | 0 处 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：495 字形，缺字 0 |
| qa-blank 空白带 | qa_pixels.py：对 poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 的空带 | 0 条 |
| 像素级墨迹边距 | 同上，2× PNG 换算 CSS px | 左 50 / 上 44 / 右 50.5 / 下 46.5，墨迹行占比 89.8% |
| PDF 文本层 | pdftotext 抽取 | 2,858 字符，其中中文 1,147 字，可读 |
| 版式查重 | 与 018–022 十五种版式及本期其他两张对比 | "同源分叉双轨迹 + 竖向三段门 + 箭头图"为 023 新版式；与 022 标尺三栏 / 部署时间线 / 横版三联画、021 镜像双轴（镜像为两轴对称反转，本图为单源分叉）/ 四泳道 / 九宫矩阵、020 问题带管线（本图三段门为纵向门而非横向管线）/ 侵蚀曲线 / 三阶梯瀑布、019 双层机制带 / 纸面瀑布 / 蓝图矩阵、018 横向审计 / 暗底三权 / 纸面扇形，以及本期 2611.32480 的源码漏斗 + 区间条、2611.33519 的梯度条 + 回路均不同 |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0 / 空带 0；make_font.py 报缺字 2（"▸" "✗" 不在 Noto Sans CJK SC）。
- v2（终版，一次重做）："▸"→"·"，"✗"→"×"；重建子集字体 495 字形缺字 0；重渲染全部检查项干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（像素扫描 / DOM 几何 / 字体 cmap / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
