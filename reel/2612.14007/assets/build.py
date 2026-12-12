#!/usr/bin/env python3
"""selection-035 · 2612.14007 DEC-MEM 海报生成器（左树右注横版，白底蓝图配色）。
Usage: python3 assets/build.py   （在 reel/2612.14007/ 下；H 与 K 由 assets/diag_cols.js / diag_nat.js 量得的自然高度回填）
版式：左 1196 px 自上而下的分叉树（根 → 日志检查 → 三种反事实探查 → 选证条 → 四类原因 → 三种写入 → 检索），
      右 1fr 三段旁注（受控评测 / 三个指标 / 结果方向 + 消融表），底部通栏「两条流案例 ｜ 读法边界」。
K：树的纵向拉伸系数（字体不变，只拉开层间距），用来让左树与右栏等高。
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from svgkit import Svg, lint_all

W, H, K = 2000, 1385, 1.0      # H = 上内边距 40 + 内容 1300.4（页脚底沿，diag_cols.js 实测）+ 下内边距 44；K = 1.0 时左树 704 对右栏 721
PAPER, INK, MUTED, RULE = '#F6F8FB', '#16202B', '#5A6876', '#C7D1DD'
BLUE, BLUEL, BLUEM = '#1F4E8C', '#DCE8F6', '#5B82B4'      # 深蓝 = 结构色；浅蓝 = 探查层填充
ORANGE, ORANGEL, ORANGED = '#D9641E', '#FBE6D4', '#A8450A'  # 橙只用于填充 / 描边；橙色文字一律用 ORANGED（对纸底 5.97）
WHITE = '#FFFFFF'

# ---------- 数字表（SOURCE.md 逐项对原文） ----------
BASE_H, BASE_B = 12, 0.5          # §5.1：12 个假设，半对半错
BUDGETS, METRICS, TASKS = 4, 2, 8  # §5.1：4 档算力预算 × 2 个性能指标；8 个任务
OPEN_SETS, OPEN_SEEDS = 4, 5       # §5.2：开放环境 4 个数据集、每任务 5 个种子
F_WITH, F_WITHOUT = 0.9192, 0.8842  # §5.5：macro-F1

def svg_tree(k=K):
    s = Svg(1000, round(534 * k, 1)); A = 9 * k
    Y = lambda y: round(y * k, 1)
    def box(x, y, w, h, fill, stroke=BLUE, rx=8): s.rect(x, Y(y), w, round(h * k, 1), fill, stroke, 1.4, rx)
    def drop(x, y1, y2):   # 竖直连线 + 箭头，箭尖落在方框顶 (x, y2)
        s.line(x, Y(y1), x, Y(y2) - A, BLUEM, 1.4); s.polygon([(x, Y(y2)), (x - 5, Y(y2) - A), (x + 5, Y(y2) - A)], BLUEM)
    def bus(y, x1, x2): s.line(x1, Y(y), x2, Y(y), BLUEM, 1.4)
    # 根
    box(250, 6, 500, 40, BLUE, BLUE); s.text(500, Y(31), '一轮 R&D episode 得到负结果', 15, WHITE, 'middle', True)
    drop(500, 46, 60)
    # 日志检查
    box(70, 60, 860, 58, WHITE)
    s.text(86, Y(83), '检查执行日志（LE）', 14, BLUE, 'start', True)
    s.text(86, Y(106), '证据检测器按手写规则找固定模式（如损失非有限、分类器对任何输入都输出同一类），得到原因的初始分布；日志不够时再往下探查', 12.5, INK)
    s.line(500, Y(118), 500, Y(130), BLUEM, 1.4); bus(130, 166, 834)
    PX, CX = (13, 347, 681), (166, 500, 834)
    PROBES = [('探查 HNS：实现写错了？', '换成已验证的正确实现再跑一遍', '不再失败 → 问题在 harness'),
              ('探查 CPT：算力不够？', '先把预算调低（更便宜），必要时再加', '加预算后改善 → 是算力不足'),
              ('探查 MSN：度量不合适？', '换一个对齐任务目标的指标，重评已有输出', '转正 → 是性能度量出了问题')]
    for x, (t, a, b) in zip(PX, PROBES):
        box(x, 146, 306, 80, BLUEL, BLUE)
        s.text(x + 16, Y(169), t, 13.5, BLUE, 'start', True); s.text(x + 16, Y(192), a, 12, INK); s.text(x + 16, Y(214), b, 12, INK)
    for cx in CX: drop(cx, 130, 146)
    for cx in CX: s.line(cx, Y(226), cx, Y(238) - A * 0.6, BLUEM, 1.4); s.polygon([(cx, Y(238)), (cx - 5, Y(238) - A * 0.6), (cx + 5, Y(238) - A * 0.6)], BLUEM)
    # 选证条
    box(13, 238, 974, 32, ORANGEL, ORANGE, 16)
    s.text(500, Y(259), '选哪条、何时停：每步选“单位算力期望风险下降最大”的探查；错把有效假设降级的损失最大', 12, ORANGED, 'middle', True)
    s.line(500, Y(270), 500, Y(282), BLUEM, 1.4); bus(282, 171, 828)
    # 四类原因
    CH = [(75, 'HYP｜假设本身'), (294, 'HNS｜harness（实现）'), (513, 'CPT｜算力预算'), (732, 'MSN｜性能度量')]
    for x, t in CH:
        box(x, 298, 192, 34, WHITE); s.text(x + 96, Y(320), t, 13, BLUE, 'middle', True)
    for x, _ in CH: drop(x + 96, 282, 298)
    # 三种写入
    WR = [(75, 192, '写入 · 判为 HYP', '反复检验都把失败', '指向假设本身，才移除'),
          (294, 192, '写入 · 判为 HNS', '记下诊断到的 harness', '错误与修正后的实现'),
          (513, 411, '写入 · 判为 CPT 或 MSN', '记下探查算力预算 / 评测指标时得到的证据', '假设留在记忆里，等待重审')]
    for x, w, t, a, b in WR:
        box(x, 364, w, 80, ORANGEL, ORANGE)
        s.text(x + 16, Y(386), t, 13, ORANGED, 'start', True); s.text(x + 16, Y(410), a, 12, INK); s.text(x + 16, Y(432), b, 12, INK)
    for cx in (171, 390, 609, 828): drop(cx, 332, 364)
    for cx in (171, 390, 718): s.line(cx, Y(444), cx, Y(458), BLUEM, 1.4)
    bus(458, 171, 718); drop(500, 458, 472)
    # 检索
    box(13, 472, 974, 56, BLUE, BLUE)
    s.text(31, Y(495), '检索（FR）：一部分检索预算留给“有效性仍不确定”的假设，让它们重新进入后面的 episode', 13.5, WHITE, 'start', True)
    s.text(31, Y(517), '光把假设留在记忆里还不够：未解决的假设必须能重新进入后续 R&D（§5.3 对去掉 FR 的解释）', 12, WHITE)
    return s

def svg_lanes():
    s = Svg(1000, 160)
    LANES = [(4, '原版 AIDE', '不带 DEC-MEM', '首轮 episode：注入静默 bug，负结果', '假设因负结果被降级，此后不再重访', '%.4f' % F_WITHOUT, WHITE, RULE, MUTED, BLUEM),
             (86, 'AIDE + DEC-MEM', '带去混淆记忆', '首轮 episode：同一处 bug，负结果', '归因为非假设原因，之后重访', '%.4f' % F_WITH, BLUE, BLUE, WHITE, BLUE)]
    for top, n1, n2, b1, b2, num, tf, ts, tc, bs in LANES:
        s.text(2, top + 32, n1, 13.5, INK, 'start', True); s.text(2, top + 55, n2, 11.5, MUTED)   # 左沿留 2，防出 viewBox
        for x, t in ((170, b1), (500, b2)):
            s.rect(x, top, 300, 70, WHITE, bs, 1.4, 8); s.text(x + 16, top + 41, t, 12.5, INK)
        for x in (470, 800):
            s.line(x, top + 35, x + 21, top + 35, BLUEM, 1.6); s.polygon([(x + 30, top + 35), (x + 21, top + 30.5), (x + 21, top + 39.5)], BLUEM)
        s.rect(830, top, 170, 70, tf, ts, 1.4, 8)
        s.text(915, top + 35, num, 20, tc, 'middle', True); s.text(915, top + 58, 'macro-F1', 11, tc, 'middle')   # 数字 20：与下行墨迹盒留 ≥1，底部余量 ≥5
    return s

SVGS = dict(tree=svg_tree(), lanes=svg_lanes())
LINT = lint_all(SVGS)

CSS = """
@font-face{font-family:PosterCN;src:url('assets/fonts/poster.woff2') format('woff2');font-weight:400;font-display:block}
@page{size:%(W)dpx %(H)dpx;margin:0}
*{box-sizing:border-box}
body{margin:0;background:%(PAPER)s;color:%(INK)s;font-family:'PosterCN','Noto Sans CJK SC',sans-serif}
main{width:%(W)dpx;height:%(H)dpx;position:relative;overflow:hidden;display:flex;flex-direction:column;gap:12px;padding:40px 60px 44px}   # 上 40 / 下 44：墨迹边距上约 43.5、下约 41.5
main>*{flex:0 0 auto}
p{margin:0}
.kicker{font-size:13px;line-height:1.5;letter-spacing:2px;color:%(BLUE)s;font-weight:bold}
h1{font-size:40px;line-height:1.3;margin:8px 0 0;font-weight:bold;letter-spacing:-.3px}
h1 em{font-style:normal;color:%(ORANGED)s}
.lead{font-size:17.5px;line-height:1.6;color:%(MUTED)s;margin-top:10px}
.lead b{color:%(INK)s}
.row{display:grid;grid-template-columns:1196px 1fr;column-gap:44px;align-items:start}
h2{font-size:24px;line-height:1.35;margin:0;font-weight:bold}
.sub{font-size:13.5px;line-height:1.5;color:%(MUTED)s;margin-top:3px}
svg.chart{width:100%%;display:block;flex:0 0 auto;margin-top:10px}
.right{display:flex;flex-direction:column}
.rb{border-top:2px solid %(INK)s;padding-top:10px;margin-top:16px}
h3{font-size:19px;line-height:1.35;margin:0;font-weight:bold;color:%(BLUE)s}
h3 span{font-weight:normal;font-size:13px;color:%(MUTED)s;margin-left:8px}
.formula{font-size:15px;font-weight:bold;color:%(BLUE)s;line-height:1.5;margin-top:8px}
.bl{display:flex;flex-direction:column;gap:7px;margin-top:8px}
.li{display:grid;grid-template-columns:12px 1fr;column-gap:8px;font-size:14px;line-height:1.55}
.li i{font-style:normal;color:%(ORANGED)s;font-weight:bold}
.li b{color:%(BLUE)s}
table.abl{border-collapse:collapse;width:100%%;table-layout:fixed;margin-top:10px;font-size:13.5px;line-height:1.4}
.abl th,.abl td{border-bottom:1px solid %(RULE)s;text-align:left;padding:7px 8px;vertical-align:top}
.abl th{font-weight:bold;color:%(MUTED)s;border-top:2px solid %(INK)s;font-size:13px}
.abl td.c{color:%(BLUE)s;font-weight:bold}
.bottom{display:grid;grid-template-columns:1150px 1fr;column-gap:44px;align-items:start;border-top:1px solid %(RULE)s;padding-top:10px}
.note{font-size:12.5px;line-height:1.55;color:%(MUTED)s;margin-top:6px}
.foot{font-size:12.5px;line-height:1.5;color:%(MUTED)s;display:flex;justify-content:space-between;gap:40px;border-top:2px solid %(INK)s;padding-top:10px}
""" % dict(W=W, H=H, PAPER=PAPER, INK=INK, MUTED=MUTED, RULE=RULE, BLUE=BLUE, ORANGED=ORANGED)

def li(s): return '<div class="li"><i>■</i><div>%s</div></div>' % s
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

h = []
h.append('<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n<title>2612.14007 · 失败的那一轮，不等于假设无效</title>\n<style>%s</style>\n</head>\n<body>\n<main>' % CSS)
h.append('<div class="head">')
h.append('<div class="kicker">SELECTION-035 · HARNESSRSI DAILY · 2612.14007 · F1 / F2 · capability · 去混淆的记忆机制</div>')
h.append('<h1>失败的那一轮，不等于假设无效<br><em>先反事实探查，再按原因写进记忆</em></h1>')
h.append('<p class="lead">MLE agent 的记忆按“这一轮的最终结果”升降假设。可负结果常是混淆的：实现写错、算力不够、评测指标不合适，都会让有效假设被降级、从此不再重审（假阴性锁定）。DEC-MEM 在写入前做<b>成本受控的反事实探查</b>，把假设连同归因到的原因与证据一起写进记忆，检索时再给“还没查清”的假设重审的机会。</p></div>')
# 主行：左树右注
h.append('<div class="row"><section class="left"><h2>① 机制：一次负结果，先查原因，再决定怎么写</h2><div class="sub">§3–§4 ｜ 自上而下的分叉树，非原文图；方框内是本席对原文的概括</div>%s</section>' % SVGS['tree'].html())
h.append('<div class="right">')
h.append('<div class="rb"><h3>② 受控评测：先有真值表，再谈记忆<span>§5.1</span></h3>')
h.append('<p class="formula">%d 个假设（半对半错）× 正确实现 × %d 档算力预算 × %d 个性能指标 → 每个候选的已知结果</p><div class="bl">' % (BASE_H, BUDGETS, METRICS))
h.append(li('%d 个任务，取自 MLE-bench Lite 的任务族。agent 从这 %d 个假设里提假设；写记忆、归因、检索都在线，会影响后面的 episode。' % (TASKS, BASE_H)))
h.append(li('基线：AIDE、AIRA、MLEvolve 三个 MLE agent 的记忆机制；Reflexion、ExpeL、A-MEM、Mem0、ReasoningBank、Memp 六个通用记忆；外加无记忆。'))
h.append(li('骨干：GPT OSS 120B、Qwen 3.5 397B、DeepSeek-v4-pro。'))
h.append('</div></div>')
h.append('<div class="rb"><h3>③ 三个指标，各管一段<span>§3</span></h3><div class="bl">')
h.append(li('<b>FNLR</b>（管检索）：有效假设在首次混淆负结果之后，再没被重审就算“锁定”；越低越好。'))
h.append(li('<b>FNF1</b>（管写入）：归因原因对真值的宏平均 F1；越高越好。'))
h.append(li('<b>CPG</b>（管表现）：正结果 episode 的效果之和；探查成本按相对算力归一化。'))
h.append('</div></div>')
h.append('<div class="rb"><h3>④ 结果只有方向；拆掉哪一层，哪一段先坏<span>§5.2–§5.3</span></h3><div class="bl">')
h.append(li('同 episode 数、同算力（限每条流与每轮的时间）两种条件下，几乎对所有基线与骨干：FNLR 最低，FNF1、CPG 最高（Tables 1–2）。'))
h.append(li('开放环境不给候选：AIDE + GPT-OSS-120B，%d 个数据集，每任务 %d 个种子，同时间预算，按奖牌分——四个任务都更好（Figure 3）。' % (OPEN_SETS, OPEN_SEEDS)))
h.append('</div>')
h.append('<table class="abl"><thead><tr><th style="width:47%%">消融（DeepSeek-v4-pro，Fig. 4）</th><th style="width:27%%">变化</th><th>对应缺口（§1）</th></tr></thead><tbody>')
for a, b, c in (('执行日志检查（LE）', 'FNLR ↑', '证据归因'), ('换成直接把日志喂给 LLM（CA）', 'FNLR ↑', '证据归因'),
                ('按原因写入（CW）', 'FNLR ↑', '写入策略'), ('frontier-aware 检索（FR）', 'FNLR ↑，CPG ↓', '检索策略')):
    h.append('<tr><td>%s</td><td class="c">%s</td><td>%s</td></tr>' % (esc(a), b, c))
h.append('</tbody></table>')
h.append('<div class="bl" style="margin-top:8px">')
h.append(li('系数（§5.4）：探查成本系数调大 → 探查更少 → FNLR 升、CPG 降；丢弃阈值调高可提高 CPG。'))
h.append('</div></div></div></div>')
# 底部：案例 ｜ 读法边界
h.append('<section class="bottom"><div class="bl"><h2>⑤ 结果：同一处 harness 静默 bug，两条 R&amp;D 流</h2><div class="sub">§5.5 ｜ AIDE · DeepSeek-v4-pro · MLE-Bench Lite 在线评论情感分类任务 ｜ 故障注入两条流的首轮 episode</div>%s' % SVGS['lanes'].html())
h.append('<p class="note">单任务、两条流的对照读数，不是均值；带 DEC-MEM 一侧的读数取自重访后分出的那条分支。</p></div>')
h.append('<div><h2>⑥ 读法边界 · 对本仓读者</h2><div class="bl">')
h.append(li('真值表是受控评测的前提：真实任务里没有“每个假设的正确实现 × %d 档预算 × %d 个指标”这张表。FNLR 能精确算，靠的是它。' % (BUDGETS, METRICS)))
h.append(li('探查成本是模拟值（相对一轮 episode 的平均算力），不是实测开销；开放环境只有一组配置，按奖牌分。'))
h.append(li('四类原因互斥是作者的前提（Remark 1）：负结果都被归到 HYP / HNS / CPT / MSN 之一，多因叠加怎么记不在定义里。'))
h.append(li('主结果与消融的具体数值在本地缓存被剥离，海报只写方向；案例是单个任务上的两条流。'))
h.append(li('锁定按“任务–假设对”计（§3）：首次混淆负结果之后再没被重审就算锁定；判定重审的细则在缓存里随数学被剥离。'))
h.append(li('证据等级记 task：评测停在任务层，本席在缓存范围内未见跨任务保留或改进器被改写的证据。'))
h.append(li('可搬的一点：写入记忆前先分清“这轮失败”与“假设无效”；检索留一部分预算给还没查清的项。'))
h.append('</div></div></section>')
h.append('<div class="foot"><span>来源：arXiv 2612.14007v1（2026-12-08）· A Deconfounded Memory Mechanism for Machine Learning Engineer Agent Systems · Yinhan He 等 · 数字逐项对照见 SOURCE.md · 程序化 QA 见 QA.md</span><span>问题档位是阅读优先级，不是审稿结论 · 本席未运行论文代码、未复现</span></div>')
h.append('</main>\n</body>\n</html>\n')
out = ''.join(h)
pathlib.Path('poster.html').write_text(out, encoding='utf-8')
print({'written': 'poster.html', 'bytes': len(out.encode('utf-8')), 'canvas': [W, H], 'K': K, **LINT})
