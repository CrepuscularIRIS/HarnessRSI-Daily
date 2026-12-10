#!/usr/bin/env python3
"""selection-034 · 2612.11786 海报生成器：写出 poster.html（可编辑源）。
版式：竖版"上暗下亮横断"——深牛血红暗带（刊头 + 两行标题 + 导语 + 图① 两卡 + 匹配条），下接暖亚麻底的四个面板（② 三泳道 · ③ 何时有用 + 配平对照 · ④ 两轮探针 · ⑤ 读法边界）。
图均为示意（自绘），不含原文数值曲线；文案依据见 SOURCE.md。
Usage: python3 assets/build.py   （在 reel/<pid>/ 下）
"""
import pathlib

W, H = 1600, 2237
BG='#F5EFE8'; PANEL='#FFFFFF'; LINE='#E0D3C8'; INK='#2A1E1C'; SOFT='#4A3A36'; MUTED='#6E5B55'
BAND='#2A1418'; CARD='#3A2026'; CINK='#F6ECE6'; CSOFT='#E4D6D0'; CMUT='#C9AFAA'; GOLD='#E9C46A'
L1BG='#E6E9EE'; L1LN='#C9CED6'; L1TX='#46525F'
L2BG='#E1EDF6'; L2LN='#B7CFE2'; L2TX='#1F5F8B'
L3BG='#F7E4DC'; L3LN='#E3BFB2'; L3TX='#A03D22'
TOKBG='#F9EDCB'; TOKLN='#B8862B'; TOKTX='#4A3204'
FF='font-family="PosterCN, Noto Sans CJK SC, sans-serif"'

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def T(x,y,s,fs,fill,anchor='start',bold=False):
    w=' font-weight="bold"' if bold else ''
    a='' if anchor=='start' else ' text-anchor="%s"'%anchor
    return '<text x="%s" y="%s" font-size="%s"%s fill="%s"%s>%s</text>'%(x,y,fs,w,fill,a,esc(s))
def R(x,y,w,h,fill,stroke='none',sw=1,rx=0,dash=''):
    d=' stroke-dasharray="4 3"' if dash else ''
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,rx,fill,stroke,sw,d)
def L(x1,y1,x2,y2,stroke,sw=1,extra=''):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,stroke,sw,extra)
def arrow(x,y,fill,ln=30,head=8):
    return L(x,y,x+ln-head,y,fill,1.8)+ '<polygon points="%s,%s %s,%s %s,%s" fill="%s"/>'%(x+ln,y,x+ln-head,y-4.2,x+ln-head,y+4.2,fill)
def head_r(tipx,y,fill,hw=4.2,hl=7):
    return '<polygon points="%s,%s %s,%s %s,%s" fill="%s"/>'%(tipx,y,tipx-hl,y-hw,tipx-hl,y+hw,fill)

# ---------- 图① 小图（纯示意，无文字） ----------
def svg_star():
    o=['<svg class="mini" viewBox="0 0 150 104" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    for yy in (14,33,52,71,90):
        o.append(L(29,52,115,yy,'#8A6A4A',1.6)); o.append('<circle cx="122" cy="%s" r="6.5" fill="%s"/>'%(yy,GOLD))
    o.append('<circle cx="22" cy="52" r="8" fill="#F6ECE6"/>')
    o.append('</svg>'); return ''.join(o)
def svg_tree():
    o=['<svg class="mini" viewBox="0 0 150 104" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    o.append(L(23,75,56,49,'#8A6A4A',1.6)+L(23,81,56,87,'#8A6A4A',1.6)+L(68,43,102,29,'#8A6A4A',1.6)+L(68,49,102,60,'#E9C46A',2.6)+L(68,88,102,95,'#8A6A4A',1.6))
    for cx,cy,r in ((62,46,6.5),(62,88,6.5),(108,26,5.5),(108,62,5.5),(108,96,5.5)):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1.4"/>'%(cx,cy,r,CARD,'#8A6A4A'))
    o.append('<circle cx="108" cy="62" r="5.5" fill="%s"/>'%GOLD)
    o.append('<circle cx="18" cy="78" r="8" fill="#F6ECE6"/>')
    o.append('</svg>'); return ''.join(o)

# ---------- ② 三泳道（示意：每轮可见的要求记录） ----------
def token(x,y,lab,solid=True):
    if solid: return R(x,y,40,30,TOKBG,TOKLN,1.4,7)+T(x+20,y+19.5,lab,13,TOKTX,'middle',True)
    return R(x,y,40,30,'none','#B3A59C',1.2,7,True)+T(x+20,y+19.5,lab,13,MUTED,'middle',True)
def svg_lanes():
    o=['<svg class="chart" viewBox="0 0 1460 318" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    for x,s in ((12,'从谁修订'),(373,'第 1 轮'),(639,'第 2 轮'),(905,'第 3 轮'),(1171,'第 … t 轮'),(1380,'相对上一行多了什么')):
        o.append(T(x,20,s,13,MUTED,'start' if x==12 else 'middle',True))
    lanes=[(40,L1BG,L1LN,L1TX,'Root-local','从初始 prompt 修订','每轮只拿到一条要求，不累计'),
           (132,L2BG,L2LN,L2TX,'Root-history','从初始 prompt 修订','每轮拿到此前累计的全部要求'),
           (224,L3BG,L3LN,L3TX,'Lineage-history','从选中的子代修订','记录与 Root-history 完全相同')]
    # 每轮可见的要求记录：Root-local 只有当轮那条（其余画成虚线 = 不在反思上下文）；两个历史臂每轮拿到完全相同的累计记录（全实心）
    HIST=[[('1 条',True)],[('2 条',True)],[('3 条',True)],[('t 条',True)]]
    LOCAL=[[('1 条',True)],[('1 条',True)],[('1 条',True)],[('1 条',True)]]
    recs=[LOCAL, HIST, HIST]
    for li,(y0,bg,ln,tx,name,sub,foot) in enumerate(lanes):
        o.append(R(12,y0,1284,84,bg,ln,1.2,10))
        o.append(T(24,y0+24,name,15,tx,'start',True)); o.append(T(24,y0+46,sub,12.5,SOFT)); o.append(T(24,y0+74,foot,12.5,MUTED))
        for ci,col in enumerate(recs[li]):
            n=len(col); tot=40*n+8*(n-1); x=248+ci*266+(250-tot)//2
            for k,(lab,solid) in enumerate(col):
                o.append(token(x+k*48,y0+27,lab,solid))
        if li==0: o.append(T(1380,y0+50,'—',14,MUTED,'middle',True))
        elif li==1: o.append(T(1380,y0+40,'此前各轮的',12.5,L2TX,'middle',True)+T(1380,y0+61,'反馈记录',12.5,L2TX,'middle',True))
        else: o.append(T(1380,y0+40,'被编辑的父代',12.5,L3TX,'middle',True)+T(1380,y0+61,'（记录不变）',12.5,L3TX,'middle',True))
    o.append('</svg>'); return ''.join(o)

# ---------- ③ 阶梯图（分阶段揭示的要求；示意） ----------
def svg_ladder():
    o=['<svg class="chart" viewBox="0 0 868 132" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    rows=[(24,'结构化抽取',[('合法 JSON + 正确的键',150),('字段级修正',92)]),
          (66,'TOP-v2',[('树格式',66),('顶层意图',78),('槽位标签',78),('精确结构',78)]),
          (108,'MASSIVE',[('输出格式',78),('粗场景',66),('细意图',66)])]
    for c,name,st in rows:
        o.append(T(12,c+5,name,13.5,INK,'start',True)); x=190
        for i,(s,w) in enumerate(st):
            o.append(R(x,c-16,w,32,'#FFFFFF',L2LN,1.4,8)); o.append(T(x+w//2,c+4.5,s,12.5,L2TX,'middle',True)); x+=w
            if i<len(st)-1: o.append(arrow(x+4,c,MUTED,22,7)); x+=30
        if name=='结构化抽取': o.append(T(x+14,25,'例：输出此人明年的年龄',12.5,MUTED))
    o.append('</svg>'); return ''.join(o)

# ---------- ④ 探针流程（示意） ----------
def svg_probe():
    o=['<svg class="chart" viewBox="0 0 1460 110" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    for x,name,role in ((12,'feedback pool','写反思'),(208,'selection split','选中间父代'),(404,'evaluation split','比较上限')):
        o.append(R(x,14,180,80,L1BG,L1LN,1.2,10)); o.append(T(x+14,40,name,13,L1TX,'start',True)); o.append(T(x+14,61,role,12.5,SOFT))
    o.append(arrow(590,54,MUTED,18,7))
    o.append(R(612,14,400,80,L3BG,L3LN,1.2,10)); o.append(T(626,40,'第 1 轮',13,L3TX,'start',True)); o.append(T(626,61,'生成根的独立子代',12.5,SOFT)); o.append(T(626,82,'在 selection split 上选出最佳子代',12.5,SOFT))
    o.append(arrow(1018,54,MUTED,18,7))
    o.append(R(1040,14,408,80,L2BG,L2LN,1.2,10)); o.append(T(1054,40,'第 2 轮',13,L2TX,'start',True)); o.append(T(1054,61,'再生成更多根子代与它的子代',12.5,SOFT)); o.append(T(1054,82,'在 evaluation split 上比较两种上限',12.5,SOFT))
    o.append('</svg>'); return ''.join(o)

CSS = """
@font-face{font-family:PosterCN;src:url('assets/fonts/poster.woff2') format('woff2');font-weight:400;font-display:block}
@page{size:__W__px __H__px;margin:0}
*{box-sizing:border-box}
body{margin:0;background:__BG__;color:__INK__;font-family:'PosterCN','Noto Sans CJK SC',sans-serif}
main{width:__W__px;height:__H__px;position:relative;overflow:hidden;display:flex;flex-direction:column}
p{margin:0}
.band{flex:0 0 auto;background:__BAND__;color:__CINK__;padding:44px 48px 40px}
.kicker{font-size:13.5px;letter-spacing:3px;color:__GOLD__;font-weight:bold}
h1{font-size:38px;line-height:1.3;margin:12px 0 0;font-weight:bold;letter-spacing:-.3px}
h1 em{font-style:normal;color:__GOLD__}
.lead{font-size:18px;line-height:1.65;color:__CSOFT__;margin-top:12px}
.lead b{color:__CINK__;font-weight:bold}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:20px}
.card{background:__CARD__;border:1px solid #5A3238;border-radius:12px;padding:14px 16px;display:flex;align-items:center;gap:14px;min-height:150px;flex:0 0 auto}
.card .tx{flex:1 1 auto;min-width:0}
.card .tx p{flex:0 0 auto}
.ct{font-size:17px;font-weight:bold;line-height:1.4}
.cb{font-size:14px;line-height:1.6;color:__CSOFT__;margin-top:6px}
svg.mini{width:150px;height:104px;flex:0 0 104px}
.strip{margin-top:14px;background:__CARD__;border-left:5px solid __GOLD__;border-radius:8px;padding:12px 16px;font-size:14.5px;line-height:1.6;color:#F0E4DE}
.light{flex:0 0 auto;padding:20px 48px 34px;display:flex;flex-direction:column;gap:18px}
.panel{background:__PANEL__;border:1px solid __LINE__;border-radius:14px;padding:20px 22px 18px;display:flex;flex-direction:column;min-width:0;overflow:hidden;flex:0 0 auto}
.panel h2{font-size:20px;line-height:1.35;margin:0;font-weight:bold}
.panel .sub{font-size:13.5px;line-height:1.5;color:__MUTED__;margin-top:3px}
svg.chart{width:100%;display:block;margin-top:10px;flex:0 0 auto}
.note{font-size:13px;line-height:1.55;color:__MUTED__;margin-top:6px}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:10px}
.res{border-top:2px solid __LINE__;padding-top:8px}
.rh{font-size:14px;font-weight:bold}
.rb{font-size:14px;line-height:1.6;color:__SOFT__;margin-top:4px}
.cols3{display:grid;grid-template-columns:1fr 576px;gap:18px;margin-top:10px}
.k{font-size:15.5px;font-weight:bold;line-height:1.45;margin-top:10px}
.k:first-child{margin-top:0}
.kb{font-size:14.5px;line-height:1.6;color:__SOFT__;margin-top:4px}
.side{background:#FBF6F0;border:1px solid #EADDD2;border-radius:10px;padding:14px 16px;align-self:start}
.side .ss{font-size:13px;line-height:1.5;color:__MUTED__;margin-top:3px}
.li{display:grid;grid-template-columns:12px 1fr;column-gap:8px;font-size:14px;line-height:1.6}
.li i{font-style:normal;color:__L3X__;font-weight:bold}
.bl{display:flex;flex-direction:column;gap:5px;margin-top:8px}
.bl b{color:__INK__}
.cols5{display:grid;grid-template-columns:1fr 628px;gap:18px;margin-top:8px}
.foot{flex:0 0 auto;font-size:13px;line-height:1.5;color:__MUTED__}
.foot span{display:block}
""".replace('__W__',str(W)).replace('__H__',str(H))
for k,v in (('__BG__',BG),('__INK__',INK),('__BAND__',BAND),('__CINK__',CINK),('__GOLD__',GOLD),('__CSOFT__',CSOFT),('__CARD__',CARD),('__PANEL__',PANEL),('__LINE__',LINE),('__MUTED__',MUTED),('__SOFT__',SOFT),('__L3X__',L3TX)):
    CSS=CSS.replace(k,v)

def li(s): return '<div class="li"><i>■</i><div>%s</div></div>'%s
def panel(h2,sub,body): return '<div class="panel"><h2>%s</h2><div class="sub">%s</div>%s</div>'%(h2,sub,body)

html=[]
html.append('<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n<title>2612.11786 · 谱系的收益来自跨轮留下的反馈</title>\n<style>%s</style>\n</head>\n<body>\n<main>'%CSS)
html.append('<div class="band">')
html.append('<div class="kicker">SELECTION-034 · HARNESSRSI DAILY · 2612.11786 · F1 / F5 · judgment · 归因 + 三臂受控分解 · 作者自述为初步实证</div>')
html.append('<h1>谱系的收益来自跨轮留下的<em>反馈</em>，不是继承来的 prompt 文本<br>GEPA 四任务上没有 depth-positive；历史一配平，被编辑的父代没有稳定加成</h1>')
html.append('<p class="lead">反思式 prompt 优化把三样东西捆在一起：多份反馈引导的候选、跨轮携带的反馈、后序候选继承先前编辑（谱系）。谱系让搜索串行：父代生成并评估之前，提不出子代。问题：预算、模型、反馈批、划分都相同，只换父代——初始 prompt，还是被编辑过的候选——编辑继承本身还带来留出集收益吗？</p>')
html.append('<div class="cards">')
html.append('<div class="card"><div class="tx"><p class="ct">① 根重置 · Root reset</p><p class="cb">每次修订都重写初始 prompt，得到相互独立的一步替代，可以并行评估。父代始终是初始 prompt，各次修订互不依赖。</p></div>%s</div>'%svg_star())
html.append('<div class="card"><div class="tx"><p class="ct">① 谱系 · Lineage-enabled</p><p class="cb">GEPA 式 Pareto 父代选择：每个样本上分最高的候选记为 winner；从 winner 并集里去掉被支配者；按 win count 成比例，从剩余池里抽一个父代。后代在后续轮次还可被选作父代——不是沿单支走，而是留一个候选池、每轮从池里选。</p></div>%s</div>'%svg_tree())
html.append('</div>')
html.append('<div class="strip">两臂相同：提案总数 · 初始 prompt · 模型 · 解码 · 反馈批 · 评测器 · 划分 · 接受规则 · 评估时间表 ｜ 唯一不同：父代 ｜ 判读：depth-positive / breadth-sufficient / inconclusive（实用下限 δ 的数值在缓存被剥离）</div>')
html.append('</div>')
html.append('<div class="light">')
b2 = svg_lanes() + '<div class="note">令牌 = 该轮反思上下文里可见的要求记录条数（示意，非原文图）。两个历史臂每轮拿到完全相同的要求记录，其余评测反馈全部移出反思上下文（§3.2）。Root-local 每轮只拿一条要求；原文该处的符号被剥离，是“当轮那条”还是“固定一条”在缓存内不可见——结果上它停在第一条要求。对比一看 Root-history 相对 Root-local 的收益（多了此前的反馈），对比二看 Lineage-history 相对 Root-history 的额外收益（多了被编辑的父代）；差值的正负方向本席按原文文字描述写出，原式 (2) 被剥离。</div>'
b2 += '<div class="cols2"><div class="res"><div class="rh">结果（§5.2）</div><div class="rb">各臂在起始条件下都能解（该处的要求数在缓存被剥离）；要求增多后，Root-local 停在第一条要求，两个历史臂接近满分。</div></div>'
b2 += '<div class="res"><div class="rh">历史相同之后</div><div class="rb">两个历史臂信息相同后，保留被编辑的父代没有一致额外收益——但两臂都贴着天花板，小增益难检出（DeepSeek-V4 的宽区间仍跨过正值的 δ）；全规格对照（全部要求第一轮即给）下，两历史臂同样接近天花板。</div></div></div>'
html.append(panel('② 三臂、两个对比：把“跨轮反馈”和“被编辑的父代”拆开','受控任务 · 顺序词变换：有序规则依次施加到词表（全大写 → 反转词序 → 末尾加 END → 开头加 BEGIN），反馈逐条揭示规则（§3.2、§5.2）',b2))
left3 = '<div class="k">逐例具体 / 一步可吸收 → 谱系加成小</div><div class="kb">MBPP：失败属于单个程序；函数调用：要求的调用格式通常一次修订就能学会。</div>'
left3 += '<div class="k">分阶段揭示可复用反馈 → 谱系优势更大</div>' + svg_ladder()
left3 += '<div class="kb">过了前一关才揭示的规则跨样本适用：子代能吸收它，并保留已学到的输出格式；新的根修订只拿到当前轮的反馈，除非自己重新发现一遍。</div>'
left3 += '<div class="note">两类局部反馈任务上平均谱系优势的范围、三类共享结构任务上跳升的幅度都在缓存被剥离。§6 提醒：深度不该被一棍子打死——谱系是保住“过了前一关才出现的信息”的一种实用办法。</div>'
right3 = '<div class="side"><div class="k">配平历史对照</div><div class="ss">TOP-v2 与 MASSIVE 子集 · 10 个新的配对中档种子 · 每臂 9 个可用提案 · 计分不变</div><div class="note">为何做：两个评测器都是过了前一关才揭示后续修正，谱系可能靠保留有用编辑、靠拿到后续修正，或两者兼有（§5.3）。</div><div class="bl">'
right3 += li('条件一 First-failure feedback：原分阶段评测器的反馈规则（细节在缓存处截断）')
right3 += li('一种条件（名称被截断）：双方都拿到本批次全部目标信息——差距缩小，但只覆盖当前批次。')
right3 += li('另一种条件（名称被截断）：双方拿到同一份由谱系收集的历史——root reset 在两个任务上均值都更高（MASSIVE 的区间含零）。')
right3 += li('作者推论：谱系最有用的情形，是“满足早期要求才解锁关于后续要求的反馈”。')
right3 += '</div><div class="note"><b>结论：</b>新的根修订能用上累计的反馈，而不必继承此前的 prompt 编辑（§6）。</div></div>'
html.append(panel('③ 谱系什么时候有用：看反馈结构；把历史配平，优势消失','真实基准（§5.3–§6）· 作者自述“这是经验模式，不是一般决策规则”','<div class="cols3"><div>%s</div>%s</div>'%(left3,right3)))
b4 = svg_probe() + '<div class="bl">'
b4 += li('第 1 轮生成根的独立子代并在 selection split 上选出最佳子代；第 2 轮再生成更多根子代与它的子代；在 evaluation split 上比较 root ceiling 与 lineage ceiling。记录带符号的原始差，以及谱系可收回剩余余量的比例。')
b4 += li('门槛：原始差不低于实用下限 δ（数值被剥离），且收回 ≥ 15%——后者作者自述是未经校准的经验阈值。探针显示：早期的差异与完整优化后观察到的谱系优势相关联。')
b4 += '</div>'
html.append(panel('④ 两轮探针：概念验证，尚未解决路由','§3.3 · 离线诊断，不是可部署的路由方法（Responsible-use statement）· 左：三个不相交的数据角色',b4))
left5 = '<div class="bl">'
left5 += li('这里量的是“继承的额外收益”，不是 prompt 优化的总收益：根重置与谱系都可能远高于初始 prompt。')
left5 += li('“没有任务 depth-positive”只指 GEPA 四个任务，不等于“全部 breadth-sufficient”：个别效应方向与精度不一——HotpotQA 两档都基本持平，PUPA 中档区间为正但很宽。')
left5 += li('受控任务上“继承的 prompt 状态无额外收益”受天花板限制；配平历史对照只有 TOP-v2、MASSIVE 两项、仅中档模型。')
left5 += li('预算只按提案数匹配，缓存内没有 token 或调用量报告；GEPA 四任务每臂 6 个提案迭代、其余两臂比较 8 个，反馈 minibatch 3 个样本，100 个留出测试样本只评一次。')
left5 += li('全部效应量、实用下限 δ、各档配对运行次数与区间宽度都在缓存被剥离——confirmed 指问题档位判断成立，不是数值复核。')
left5 += li('“逐例具体 / 可一步吸收”是作者对基准的事先划分（§4.1），本文没有给出可操作的检测器；两轮探针只是概念验证。缓存内无 §2、§5.3 后半与附录 A–C。')
left5 += '</div>'
right5 = '<div class="side"><div class="k">对本仓读者</div><div class="bl">'
right5 += li('给 harness / prompt 演化环分预算时：候选池继承不是收益的默认来源。先看反馈结构——逐例具体的任务上，并行的根修订常常与之相当，且可以并行评估。')
right5 += li('值得留下的是跨轮的反馈记录；被编辑过的父代文本在历史配平后没有稳定加成。')
right5 += li('做消融时把“预算匹配的根重置”当常规基线；报配对区间，并写明实用下限 δ。')
right5 += li('作者设想的下一步：按早期反馈在并行根修订与串行子代之间分配提案——本文只是朝这个方向的第一步。')
right5 += '</div></div>'
html.append(panel('⑤ 读法边界 · 对本仓读者','','<div class="cols5"><div>%s</div>%s</div>'%(left5,right5)))
html.append('<div class="foot"><span>来源：arXiv 2612.11786v1（2026-11-21）节选缓存：摘要、§1、§3–§6、Responsible-use statement（§5.3 后半截断；§2 与附录不在缓存；缓存内全部数学被剥离）· 数字与主张逐项对照见 SOURCE.md · 程序化 QA 记录见 QA.md</span><span>问题档位是阅读优先级，不是审稿结论 · 本席未运行论文代码、未复现</span></div>')
html.append('</div>')
html.append('</main>\n</body>\n</html>\n')
pathlib.Path('poster.html').write_text(''.join(html),encoding='utf-8')
print({'written':'poster.html','bytes':len(''.join(html).encode('utf-8')),'canvas':[W,H]})
