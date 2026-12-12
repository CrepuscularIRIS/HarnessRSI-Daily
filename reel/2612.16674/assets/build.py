#!/usr/bin/env python3
"""selection-035 · 2612.16674 海报生成器：写出 poster.html（可编辑源）。
版式：2160 × H 横版"账页"——米色纸底、左侧一道账页红线、通栏细线分账，不用卡片、不用暗带：
刊头（两行标题 + 导语）→ ① 审计账（账页表 + 三对条与自噪声虚线）→ ② 两本账的循环（五步流程）→
③ 预登记配对研究（胜 / 平 / 负计账格 + 注）→ ④ 闭环读数 ｜ ⑤ 元层级 pilot → ⑥ 读法边界 → 页脚。
条高 / 计账格数由 SOURCE.md 数字表的数值按比例计算，不手填坐标；写出前做静态几何自检（svgkit.lint）。
Usage: python3 assets/build.py   （在 reel/<pid>/ 下；H 由 assets/diag_nat.js 量得的自然高度回填）
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from svgkit import Svg, lint_all

W, H = 2160, 1646   # H = diag_nat.js 量得的自然高度（页脚底 1607.9 + 下内边距 36 ≈ 1644）
PB, RULE, REDLINE = '#F5EFE1', '#CFC6B4', '#C8433A'
INK, SOFT, MUTED, TEAL = '#1E2A26', '#3A4A43', '#5A6A62', '#17505C'
GREEN, RED, GREY, EV, BASE, RING = '#276B47', '#B23A2E', '#8A9490', '#24505C', '#8A9490', '#A9B4AE'

# ---------- 数字表（SOURCE.md 逐项对原文） ----------
AUDIT = [('瞄准 targeting', 93.3, 29.2),      # 行 1
         ('新解出 Gain', 16.3, 10.5),         # 行 2
         ('附带回退 Loss', 17.8, 20.1)]       # 行 3
NOISE = 13.0                                 # 行 3：父代自噪声
TALLY = [('准确率 · EB-Full 对 Orig', 28, 1, 11),   # 行 9
         ('回退削减 · EB-Full 对 Orig', 38, 1, 1),   # 行 10
         ('准确率 · EB-Stats 对 Orig', 30, 4, 6)]    # 行 11

def svg_bars():
    s = Svg(880, 284); base, k = 250, 2   # 底边收到组标签之下，不留空带      # y = base − k·百分比
    s.text(2, 16, '条高 = 百分比（0–100%，不截断）；虚线 = 父代自噪声', 12.5, MUTED)
    s.line(60, base - 100 * k, 60, base, MUTED, 1.2); s.line(60, base, 860, base, MUTED, 1.2)
    for v in range(0, 101, 25):
        y = base - v * k; s.line(56, y, 60, y, MUTED, 1.2); s.text(52, y + 4, str(v), 11.5, MUTED, 'end')
    for c, (lab, a, b) in zip((280, 520, 760), AUDIT):
        s.rect(c - 54, base - a * k, 48, a * k, EV); s.rect(c + 6, base - b * k, 48, b * k, BASE)
        s.text(c - 30, base - a * k - 6, '%.1f%%' % a, 12.5, EV, 'middle', True)
        s.text(c + 30, base - b * k - 6, '%.1f%%' % b, 12.5, SOFT, 'middle', True)
        s.text(c, 272, lab, 12.5, SOFT, 'middle')
    yn = base - NOISE * k
    for x1, x2 in ((60, 220), (340, 460), (580, 700), (820, 860)):     # 自噪声虚线只画空档，不穿数值标签
        s.line(x1, yn, x2, yn, REDLINE, 1.4, ' stroke-dasharray="6 5"')
    s.text(62, yn - 8, '自噪声 %.1f%%' % NOISE, 12.5, RED, 'start', True)   # 文字用深红（对米底对比度 5.18）；虚线仍是账页红
    return s

BOXES = [('① 算两本账', 'Gain：新解出的题', 'Loss：已解题上的回退', '对照父代自噪声'),
         ('② 编 Error Book', '要修的回退 ｜ 要留的增益', '加类混淆表与分层样例', '带超额回退且有正增益才编'),
         ('③ 一次外科修复', '只修回退，不回退到父代', '一次 LLM 调用', None),
         ('④ 可行性优先的验证器', '恢复可行性，或降回退 / 提增益', None, None),
         ('⑤ 噪声校准的门', '种子锚 · 增益下限', '没过门就不推进', None)]

def svg_flow():
    s = Svg(2000, 198); bw, gap, y0, y1 = 350, 60, 10, 160   # 右边框内收 10，避免第 5 框右沿描边被 viewBox 裁掉一半
    for i, (title, *lines) in enumerate(BOXES):
        x = i * (bw + gap)
        s.rect(x, y0, bw, y1 - y0, '#FFFFFF', '#B9AF9C', 1.4, 12)
        s.text(x + 24, 40, title, 15, TEAL, 'start', True)
        for j, ln in enumerate(l for l in lines if l):
            s.text(x + 24, 66 + 24 * j, ln, 13, INK if j == 0 else SOFT)
        if i < len(BOXES) - 1:
            tip = x + bw + gap - 8
            s.line(x + bw + 8, 85, tip - 9, 85, MUTED, 1.8)
            s.polygon([(tip, 85), (tip - 9, 80.5), (tip - 9, 89.5)], MUTED)
    s.text(2, 190, '每个候选走一遍：锚点保护限制多代漂移，增益下限挡住修回父代的过度修复；只拒绝高回退的候选会让循环停滞。', 12.5, MUTED)
    return s

def svg_tally():
    s = Svg(1300, 134); x0, pitch, cw = 400, 20, 15
    s.text(2, 16, '每格 = 1 个候选；左起先胜、再平、后负（W / T / L）', 12.5, MUTED)
    for i, (lab, w, t, l) in enumerate(TALLY):
        top = 40 + 36 * i   # 行距 36：行间墨迹空白 <24 px
        s.text(2, top + 12.5, lab, 12.5, SOFT)
        for j in range(w + t + l):
            if j < w: s.rect(x0 + pitch * j, top, cw, cw, GREEN)
            elif j < w + t: s.rect(x0 + pitch * j, top, cw, cw, '#FFFFFF', RING, 1.2)
            else: s.rect(x0 + pitch * j, top, cw, cw, RED)
        s.text(x0 + pitch * (w + t + l - 1) + cw + 14, top + 12.5, '%d / %d / %d' % (w, t, l), 12.5, SOFT, 'start', True)
    return s

SVGS = dict(bars=svg_bars(), flow=svg_flow(), tally=svg_tally())
LINT = lint_all(SVGS)

CSS = """
@font-face{font-family:PosterCN;src:url('assets/fonts/poster.woff2') format('woff2');font-weight:400;font-display:block}
@page{size:%(W)dpx %(H)dpx;margin:0}
*{box-sizing:border-box}
body{margin:0;background:%(PB)s;color:%(INK)s;font-family:'PosterCN','Noto Sans CJK SC',sans-serif}
main{width:%(W)dpx;height:%(H)dpx;position:relative;overflow:hidden;display:flex;flex-direction:column;gap:16px;padding:40px 64px 36px 96px;gap:12px}
main>*{flex:0 0 auto}
main::before{content:'';position:absolute;left:64px;top:0;bottom:0;width:2px;background:%(RED)s}
p{margin:0}
.kicker{font-size:13px;line-height:1.5;letter-spacing:2px;color:%(TEAL)s;font-weight:bold}
h1{font-size:40px;line-height:1.3;margin:10px 0 0;font-weight:bold;letter-spacing:-.3px}
h1 em{font-style:normal;color:%(TEAL)s}
.lead{font-size:17.5px;line-height:1.6;color:%(SOFT)s;margin-top:10px}
.lead b{color:%(INK)s}
.band{border-top:1px solid %(RULE)s;padding-top:10px}
h2{font-size:24px;line-height:1.35;margin:0;font-weight:bold}
.sub{font-size:13.5px;line-height:1.5;color:%(MUTED)s;margin-top:3px}
h3{font-size:19px;line-height:1.35;margin:0 0 4px;font-weight:bold;color:%(TEAL)s}
.ga{display:grid;grid-template-columns:1080px 1fr;column-gap:40px;align-items:start;margin-top:8px}
.cols{display:grid;grid-template-columns:1300px 1fr;column-gap:40px;align-items:start;margin-top:8px}
svg.chart{width:100%%;display:block;flex:0 0 auto;margin-top:8px}
table.ledger{border-collapse:collapse;width:100%%;table-layout:fixed;margin-top:2px}
.ledger th,.ledger td{border-bottom:1px solid %(RULE)s;text-align:left;padding:8px 12px;font-size:15px;line-height:1.4;vertical-align:top}
.ledger th{font-weight:bold;color:%(SOFT)s;border-top:2px solid %(INK)s}
.ledger td.n{font-weight:bold;font-size:17px}
.ledger td.n.g{color:%(GREEN)s} .ledger td.n.r{color:%(REDT)s} .ledger td.n.t{color:%(TEAL)s}
.note{font-size:12.5px;line-height:1.55;color:%(MUTED)s;margin-top:8px}
.bl{display:flex;flex-direction:column;gap:6px}
.li{display:grid;grid-template-columns:12px 1fr;column-gap:8px;font-size:14.5px;line-height:1.55}
.li i{font-style:normal;color:%(TEAL)s;font-weight:bold}
.li b{color:%(INK)s}
.li b.g{color:%(GREEN)s} .li b.r{color:%(REDT)s}
.two{display:grid;grid-template-columns:1fr 1fr;column-gap:48px;margin-top:8px}
.foot{font-size:12.5px;line-height:1.5;color:%(MUTED)s;display:flex;justify-content:space-between;gap:40px;border-top:2px solid %(INK)s;padding-top:10px}
""" % dict(W=W, H=H, PB=PB, INK=INK, RED=REDLINE, TEAL=TEAL, SOFT=SOFT, MUTED=MUTED, RULE=RULE, GREEN=GREEN, REDT=RED)

def li(s): return '<div class="li"><i>■</i><div>%s</div></div>' % s
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

h = []
h.append('<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n<title>2612.16674 · 任务变强，不等于更会改进自己</title>\n<style>%s</style>\n</head>\n<body>\n<main>' % CSS)
h.append('<div class="head">')
h.append('<div class="kicker">SELECTION-035 · HARNESSRSI DAILY · 2612.16674 · F1 / F2 · judgment · 两本账 + 噪声校准的门</div>')
h.append('<h1>任务变强，不等于更会改进自己<br>两本账分开记：<em>回退当修复信号，不当过滤信号</em></h1>')
h.append('<p class="lead">递归自改进的评测只看最终任务准确率，回答不了“变强的 agent 是否也更善于改进自己”。作者在 IMO-GradingBench 上用<b>同起点对照</b>审计 HyperAgents（DGM-H）：演化后的 meta-agent 更会瞄准、新解出更多题，但对已解题的附带回退没有管住——回退高于父代自噪声，留出净变化为负。ErrorBook-RSI 把父代与候选的差异编成<b>两本账</b>（要修的回退 / 要留的增益），做一次外科修复，再过噪声校准的门。</p></div>')
# ① 审计账
h.append('<section class="band"><h2>① 审计账：一个净变化拆成两本账</h2><div class="sub">摘要口径 · IMO-GradingBench，同起点对照 · 演化后的 meta-agent 对未演化的基线</div>')
h.append('<div class="ga"><div>')
h.append('<table class="ledger"><thead><tr><th style="width:34%">科目</th><th style="width:28%">演化后的 meta-agent</th><th>未演化的基线</th></tr></thead><tbody>')
cls = ('t', 'g', 'r')
for (lab, a, b), c in zip(AUDIT, cls):
    h.append('<tr><td>%s</td><td class="n %s">%.1f%%</td><td class="n">%s%.1f%%</td></tr>' % (esc(lab), c, a, '<span class="p">p &lt; 0.0001 · </span>' if lab.startswith('新解出') else '', b))
h.append('<tr><td>父代自噪声</td><td class="n r" colspan="2">%.1f%%<span class="p">　原样重跑同一父代时的回退水平</span></td></tr>' % NOISE)
h.append('</tbody></table>')
h.append('<div class="note">净准确率变化 = Gain − Loss（§3.1）。父代自噪声 = 父代重复评估之间的成对分歧损失；超额回退不超过它，才算“不比原样重跑更差”。随机解码会让未改动的父代也翻转答案，原始 Loss 里混着评测噪声。基准：IMO-GradingBench 812 道四类证明评分题；Peer Review 711 篇二分类 ICLR 稿件。</div>')
h.append('</div><div>%s</div></div></section>' % SVGS['bars'].html())
# ② 循环
h.append('<section class="band"><h2>② 两本账的循环：修复，而不是丢弃</h2><div class="sub">§4 · 流程示意，非原文图；方框内是本席对原文的概括</div>%s</section>' % SVGS['flow'].html())
# ③ 配对研究
h.append('<section class="band"><h2>③ 预登记配对研究：把修复从搜索里分离出来</h2><div class="sub">§5.3，Table 3 · 40 个 Generation-1 Peer Review 候选（取自 258 个），盲评 PR-HeldOut（0 invalid outputs）</div>')
h.append('<div class="cols">%s<div class="bl">' % SVGS['tally'].html())
h.append(li('每个 Orig 候选分别接受三种处理：<b>EB-Full</b>（两本账统计 + 回退与改进的样例）、<b>EB-Stats</b>（不给样例）、<b>EB-Ver</b>（EB-Full 再在 PR-Val 上验证）。'))
h.append(li('不给样例的 EB-Stats 在准确率上高出 EB-Full。作者的解释：二分类 Peer Review 候选共享同一种偏差（误接收），类统计已能定位，六篇具体稿子反而略偏保守。'))
h.append(li('两种修复都相对 Orig 大幅削减 Loss。'))
h.append('</div></div></section>')
# ④ ⑤
h.append('<section class="band"><div class="two"><div><h3>④ 闭环读数（摘要与 §5.2）</h3><div class="bl">')
h.append(li('对贪心选择：IMO-GradingBench <b class="g">8 胜 2 平 0 负</b>（+3.6 pp，p = 0.0039）；Peer Review 三代回退减少 4.0 pp（p = 0.0039）；盲评准确率 64.1% 与 77.5%。'))
h.append(li('IMO-Reserve 上 10 条配对的两代轨迹里 8 / 10 胜、0 负，回退与自噪声持平、SD 约为贪心的一半；预登记的 EB-Task(init) 5 / 5 胜，5 个修复后的端点都胜过贪心。'))
h.append(li('消融：只做回退门（Loss-Gate Only）停在 Gen 1；去掉验证器使 SD 近乎三倍。30 步里验证器接纳 17 / 28 次修复（8 次可行性修正、9 次净增益），拦下 11 次过度修复。'))
h.append('</div></div><div><h3>⑤ 元层级只是 pilot</h3><div class="bl">')
h.append(li('EB-Meta 演化的是领域无关的 Python 改进器 improve(parent_code, env)：沙箱锁定预算（每父代 3 次 LLM 调用、2 次评估），静态检查只放行标准库、禁 I/O 与领域字符串。'))
h.append(li('在未见过的 Peer Review 父代上，超额损失比 M0 削减近 90%；零样本到 IMO-GradingBench 为 56.7%（超额损失 −1.4 pp）。'))
h.append(li('但每臂只有一次三代运行：3 个训练父代，7 个盲评父代（4 个 Peer Review + 3 个 IMO）；盲评 Peer Review 父代上有一臂只改动了 1 / 4 个父代。'))
h.append('</div></div></div></section>')
# ⑥ 读法边界
h.append('<section class="band"><h2>⑥ 读法边界 · 对本仓读者</h2><div class="two"><div class="bl">')
h.append(li('摘要四个百分数的评测集：引言与 §3.2 把“不对称双通道”的读数放在未见题重放（IMO-Confirm）一段，但正文数值在缓存被剥离，未能逐格对上 Table 1；海报照摘要口径，只写“IMO-GradingBench，同起点对照”。'))
h.append(li('64.1% / 77.5% 在摘要里记作 M_T 上的盲评准确率，排在对开的两个基准之后；M_T 的定义与对应哪个基准，在缓存核对不到。'))
h.append(li('两本账要有可验证的真值标签才能划分回退与保留；重复评估本身有波动，小幅准确率变化的单次归因不可靠。'))
h.append(li('只有两个可验证的判断类领域、三代视野、固定骨干配对；更长的视野与多文件软件工程环境未验证。'))
h.append('</div><div class="bl">')
h.append(li('元层级的“低超额损失”部分来自少动手：一臂在盲评 Peer Review 父代上只改动 1 / 4，演化出的改进器带 parent fallback。'))
h.append(li('证据等级：任务层为 retained（IMO-Reserve / PR-Blind 盲评）；元层级对照具备 improver 级设计（锁定预算、未见父代），但每臂一次运行。'))
h.append(li('对本仓读者：单一标量分选更新会把增益与回退混在一起；验证 Loss 能预测留出 Loss，而 Loss 主导留出方差。先扣自噪声再判回退，把回退写成可修复的清单而不是直接丢弃——纯拒绝会停滞。'))
h.append(li('缓存范围：摘要、§1、§3–§5、Limitations；缺 §2、附录 A–E 与各表数值，数学符号被剥离。被剥离的读数（具体准确率、SD、配对研究的 pp 与 p 值）一律不补写。'))
h.append('</div></div></section>')
h.append('<div class="foot"><span>来源：arXiv 2612.16674v1（2026-12-10）· Better at Tasks, Better at Self-Improvement? Controlling Collateral Regressions in Recursive Self-Improvement via Error Books · Yizhuo Li 等 · 数字逐项对照见 SOURCE.md · 程序化 QA 见 QA.md</span><span>问题档位是阅读优先级，不是审稿结论 · 本席未运行论文代码、未复现</span></div>')
h.append('</main>\n</body>\n</html>\n')
out = ''.join(h)
pathlib.Path('poster.html').write_text(out, encoding='utf-8')
print({'written': 'poster.html', 'bytes': len(out.encode('utf-8')), 'canvas': [W, H], **LINT})
