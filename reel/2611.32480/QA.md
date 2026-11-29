# 2611.32480 · poster QA 记录

- 版式：1500×1700 浅底竖版"源码漏斗 + 五信号源区间条"（顶：标题与深色数字条；左列：scripts-first 四段漏斗（左色条递减）+ 案例注；右列：五种反馈条件区间条 + 谁在受益双柱 + 组件对照；底：反转与边界 / 设置与限制 / 读法）
- 渲染链：poster.html → Playwright chromium_headless_shell-1248（viewport=画布、deviceScaleFactor=2）→ poster.png / poster.pdf（@page 同尺寸、printBackground）
- 审计工件：assets/render-check.json（qa-geo / qa-extra）+ assets/qa_pixels.py 输出（qa-blank / 边距 / PDF 文本层）

## 检查项与结果（对实际渲染产物，终版 = v2）

| 检查项 | 脚本 / 方法 | 结果 |
|---|---|---|
| qa-geo 溢出/越界 | render_poster.js：main 内全部有 rect 的元素对四边判定（>0.5px）；main.scrollHeight | 0 处；scrollHeight 1700 = 画布 |
| qa-extra 文字裁切 | 叶文本节点 scrollWidth/Height > client+1 且自身 overflow≠visible | 0 处 |
| qa-extra 文字重叠 | 叶文本节点逐片段矩形（getClientRects）两两交叠（>2×2px） | 0 处 |
| qa-extra 字体 | document.fonts.check("16px PosterCN") + status=loaded；make_font.py 核对 HTML 全部字符均在本张子集字体 cmap 内 | 通过：510 字形，缺字 0 |
| qa-blank 空白带 | qa_pixels.py：对 poster.png 逐行扫描非背景像素，墨迹包围盒内部 ≥24px 的空带 | 0 条 |
| 像素级墨迹边距 | 同上，2× PNG 换算 CSS px | 左 50 / 上 47 / 右 50.5 / 下 48.5，墨迹行占比 88.9% |
| PDF 文本层 | pdftotext 抽取 | 2,701 字符，其中中文 1,283 字，可读 |
| 版式查重 | 与 018–022 十五种版式及本期其他两张对比 | "竖版源码漏斗（色条递减）+ 五信号源区间条 + 双柱"为 023 新版式；与 022 标尺三栏 / 时间线矩阵 / 横版三联画、021 镜像双轴 / 四泳道控制台（本图区间条为横向范围条而非泳道时间轴）/ 九宫矩阵、020 问题带管线（本图漏斗为纵向收窄而非横向四步）/ 侵蚀曲线 / 三阶梯瀑布（本图为四段色条递减卡而非阶梯柱）、019 双层机制带 / 纸面瀑布 / 蓝图矩阵、018 横向审计 / 暗底三权 / 纸面扇形，以及本期 2611.29306 的分叉双轨迹 + 三段门均不同 |

## 迭代记录
- v1：qa-geo 0 / 裁切 0 / 重叠 0；make_font.py 报缺字 2（"⟨" "⟩"）；qa_pixels 报 1 条空带 29px（y≈181–210，标题区 lead 与数字条之间 margin 12px 过大）。
- v2（终版，一次重做）："⟨⟩"→"〈〉"；数字条 margin-top 12→4px；重建子集字体 510 字形缺字 0；重渲染空带 0，全部检查项干净（上表）。

## 状态

- 自动化 QA：**PASS**（程序化实检通过；一次重做后）
- 人工目验：**pending_visual_qa** —— 本次执行席（glm-5.4[1m]）无图像输入能力，以上为对实际渲染 PNG/PDF 的程序化检查（像素扫描 / DOM 几何 / 字体 cmap / 文本层），非人眼确认；发布请以本记录 + PNG 快速目验为准。
