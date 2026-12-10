#!/usr/bin/env python3
"""selection-034 · 2612.12902 海报生成器：写出 poster.html（可编辑源）。
条长 / 点位由 SOURCE.md 数字表里的数值按比例计算，不手填坐标；版式为"三幕横流（① 一个分数两个量 → ② 缺口变宽 → ③ 冻结池重放）+ 下排三栏"。
Usage: python3 assets/build.py   （在 reel/<pid>/ 下）
"""
import pathlib

W, H = 2160, 1536
BG='#E8EDDD'; PANEL='#F9F9F2'; LINE='#C6CDB2'; INK='#1B231F'; SOFT='#35413A'; MUTED='#5A685D'
COV='#2F4858'; REA='#B5522A'; GAP='#A61B29'; LOCK='#58651F'; GREEN='#2E6B4F'; GREY='#8A97A3'
FF='font-family="PosterCN, Noto Sans CJK SC, sans-serif"'

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def T(x,y,s,fs,fill,anchor='start',bold=False):
    w=' font-weight="bold"' if bold else ''
    a='' if anchor=='start' else ' text-anchor="%s"'%anchor
    return '<text x="%s" y="%s" font-size="%s"%s fill="%s"%s>%s</text>'%(x,y,fs,w,fill,a,esc(s))
def R(x,y,w,h,fill,stroke='none',sw=1,rx=0):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>'%(x,y,w,h,rx,fill,stroke,sw)
def L(x1,y1,x2,y2,stroke,sw=1,extra=''):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,stroke,sw,extra)
def C(cx,cy,r,fill):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="#FFFFFF" stroke-width="1.5"/>'%(cx,cy,r,fill)
def arrow_r(x,y,fill,ln=14,head=8):
    return L(x,y,x+ln-head,y,fill,1.8)+ '<polygon points="%s,%s %s,%s %s,%s" fill="%s"/>'%(x+ln,y,x+ln-head,y-head*0.42,x+ln-head,y+head*0.42,fill)
def head_r(tipx,y,fill,hw=4.2,hl=7):
    return '<polygon points="%s,%s %s,%s %s,%s" fill="%s"/>'%(tipx,y,tipx-hl,y-hw,tipx-hl,y+hw,fill)

# ---------- 数字表（SOURCE.md 逐项对原文） ----------
P = {  # 试点：轮 0 / 轮 10 的 coverage 与 realized accuracy（§2）
 'AppWorld':      dict(cov0=39.0, rea0=30.3, cov10=57.6, rea10=33.8, gap0='8.7',  gap10='23.8'),
 'LiveCodeBench': dict(cov0=48.9, rea0=43.8, cov10=68.9, rea10=50.9, gap0='5.2',  gap10='18.0'),
}
SEL = [('V-STaR（学习验证器）',43.1),('Weaver（聚合验证器）',42.9),('成对提示选择器（最强基线）',44.2),('RVD（LoRA，权重训练）',47.4)]  # Table 2 正文：平均准确率
STRATA = [('1–2 条对',11.7),('3–5 条对',8.6),('6–7 条对',4.6)]  # AppWorld 测试池分层增益

# ---------- ① 一个分数，两个量 ----------
def svg1():
    o=['<svg class="chart" viewBox="0 0 595 382" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    o.append(T(12,22,'solver 为一个任务采样一个有序候选池（示意，8 条）',14,SOFT))
    marks=[0,0,1,0,0,0,1,0]; sel=5
    sx=14+sel*71; cx=sx+28
    o.append(R(cx-42,30,84,28,REA,rx=6)); o.append(T(cx,50,'验证器选中',12.5,'#FFFFFF','middle',True))
    for i in range(8):
        x=14+i*71
        o.append(R(x,66,56,124,'#FFFFFF',REA if i==sel else '#B9C2A6',2.6 if i==sel else 1.2,8))
        for yy,ww in ((86,38),(100,26),(114,32)):
            o.append(L(x+9,yy,x+9+ww,yy,'#D9DECF',2.4,' stroke-linecap="round"'))
        if marks[i]:
            o.append('<path d="M%s 160 l7 7 l15 -16" fill="none" stroke="%s" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'%(x+19,GREEN))
        else:
            o.append(L(x+19,153,x+37,169,GAP,3.2,' stroke-linecap="round"')+L(x+37,153,x+19,169,GAP,3.2,' stroke-linecap="round"'))
        if i in (2,6): o.append(T(x+28,212,'对，但被略过',12.5,GAP,'middle',True))
        if i==sel: o.append(T(x+28,212,'选中＝错',12.5,REA,'middle',True))
    rows=[(256,COV,'coverage 覆盖率','池里至少一条是对的','本例 1',COV),
          (300,REA,'realized accuracy 实际准确率','选中的那条是对的','本例 0',REA),
          (344,GAP,'verification gap','两者之差 → 本例是漏掉，不是缺失','本例 1',GAP)]
    for y,c,lab,desc,outc,oc in rows:
        o.append(R(12,y-12,16,16,c,rx=3)); o.append(T(38,y,lab,15,c,'start',True))
        o.append(T(268,y,desc,15,SOFT)); o.append(T(583,y,outc,15,oc,'end',True))
    o.append(T(12,374,'头条只数第 2 行；第 1 行说明“其实做得到”——两者之差就是验证器没兑现的余量。',13,MUTED))
    o.append('</svg>'); return ''.join(o)

# ---------- ② 缺口随 solver 演化变宽 ----------
def svg2():
    o=['<svg class="chart" viewBox="0 0 595 336" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    o.append('<defs><pattern id="hatchA" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
             '<rect width="7" height="7" fill="#F6D9DA"/><line x1="0" y1="0" x2="0" y2="7" stroke="#E3A0A6" stroke-width="2.2"/></pattern></defs>')
    for name,off in (('AppWorld',0),('LiveCodeBench',166)):
        d=P[name]; top=56+off; k=2.0
        y=lambda v: top+(75-v)*k
        o.append(T(12,22+off,name,15,INK,'start',True))
        o.append(T(150,36+off,'轮 0',13,MUTED,'middle',True)); o.append(T(480,36+off,'轮 10',13,MUTED,'middle',True))
        if off==0:
            o.append(L(200,17.5,226,17.5,COV,3)+T(232,22,'coverage',13,SOFT)+L(306,17.5,332,17.5,REA,3)+T(338,22,'实际准确率',13,SOFT))
        o.append(L(52,top,52,top+100,'#B9C2A6',1.2)+L(46,top,52,top,'#B9C2A6',1.2)+L(46,top+100,52,top+100,'#B9C2A6',1.2))
        o.append(T(14,top+4,'75',12.5,MUTED)); o.append(T(14,top+104,'25 点',12.5,MUTED))
        o.append('<polygon points="150,%s 480,%s 480,%s 150,%s" fill="url(#hatchA)"/>'%(y(d['cov0']),y(d['cov10']),y(d['rea10']),y(d['rea0'])))
        o.append(L(150,y(d['cov0']),480,y(d['cov10']),COV,3,' stroke-linecap="round"'))
        o.append(L(150,y(d['rea0']),480,y(d['rea10']),REA,3,' stroke-linecap="round"'))
        for x,v in ((150,d['cov0']),(480,d['cov10'])): o.append(C(x,y(v),4.5,COV))
        for x,v in ((150,d['rea0']),(480,d['rea10'])): o.append(C(x,y(v),4.5,REA))
        o.append(T(150,y(d['cov0'])-9,'%.1f'%d['cov0'],13,COV,'middle',True)); o.append(T(150,y(d['rea0'])+20.5,'%.1f'%d['rea0'],13,REA,'middle',True))
        o.append(T(480,y(d['cov10'])-9,'%.1f'%d['cov10'],13,COV,'middle',True)); o.append(T(480,y(d['rea10'])+20.5,'%.1f'%d['rea10'],13,REA,'middle',True))
        o.append(T(130,(y(d['cov0'])+y(d['rea0']))/2+4.5,'缺口 '+d['gap0'],13,GAP,'end',True))
        o.append(T(492,(y(d['cov10'])+y(d['rea10']))/2+4.5,'缺口 '+d['gap10'],13,GAP,'start',True))
        for x,ya,yb in ((150,y(d['cov0']),y(d['rea0'])),(480,y(d['cov10']),y(d['rea10']))):
            if yb-ya>16:
                o.append(L(x,ya+7,x,yb-7,GAP,1.4)+L(x-3.5,ya+7,x+3.5,ya+7,GAP,1.4)+L(x-3.5,yb-7,x+3.5,yb-7,GAP,1.4))
    o.append('</svg>'); return ''.join(o)

# ---------- ③ 冻结池重放：锁图 + 选择器条 ----------
def svg3a():
    o=['<svg class="chart" viewBox="0 0 595 170" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    o.append(R(10,12,190,128,'#EEF1E3',LOCK,1.4,10))
    o.append('<path d="M180 28 v-4 a5 5 0 0 1 10 0 v4" fill="none" stroke="%s" stroke-width="2"/>'%LOCK)
    o.append(R(176,28,18,12,LOCK,rx=2))
    o.append(T(24,36,'冻结的候选池',14.5,LOCK,'start',True))
    for y,s in ((62,'有序候选（顺序不变）'),(84,'每条的对 / 错标签'),(106,'每池候选数 K')):
        o.append(R(24,y-8,6,6,LOCK,rx=1)); o.append(T(38,y,s,13,SOFT))
    o.append(arrow_r(206,76,SOFT,22,7))
    o.append(R(236,12,353,128,'#FFFFFF',LINE,1.2,10))
    o.append(T(250,36,'选择器：唯一可换的部件',14.5,INK,'start',True))
    chips=[(250,60,'固定自验证（朴素参照）'),(250,79,'Weaver（聚合验证器）'),(250,98,'V-STaR（学习验证器）'),(250,117,'成对提示选择器（最强基线）'),
           (419,60,'RVD（LoRA，范围外）'),(419,79,'GPT-5.5 judge（闭源强判）'),(419,98,'oracle（coverage 上限）')]
    for x,y,s in chips:
        c=REA if s.startswith('RVD') else COV
        o.append(R(x,y-8,5,5,c,rx=1)); o.append(T(x+11,y,s,12,c if s.startswith('RVD') else SOFT))
    o.append(T(12,160,'coverage 不可能变 → 实际准确率的任何变化都只能来自选择',13,SOFT))
    o.append('</svg>'); return ''.join(o)

def svg3b():
    o=['<svg class="chart" viewBox="0 0 595 200" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    o.append('<defs><pattern id="hatchW" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
             '<line x1="0" y1="0" x2="0" y2="6" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="1.6"/></pattern></defs>')
    o.append(T(12,22,'同一批冻结池上换选择器：平均准确率（Table 2 正文读数）',14,INK,'start',True))
    o.append(T(583,22,'横轴 40–48，截断',12.5,MUTED,'end'))
    x0=196; k=42
    for i,(lab,v) in enumerate(SEL):
        yt=44+i*32; w=(v-40)*k; c=REA if lab.startswith('RVD') else (COV if lab.startswith('成对') else GREY)
        o.append(T(12,yt+13.5,lab,13,SOFT))
        o.append(R(x0,yt,w,18,c,rx=3))
        if lab.startswith('RVD'): o.append(R(x0,yt,w,18,'url(#hatchW)',rx=3))
        o.append(T(x0+w+8,yt+14,'%.1f'%v,14,c,'start',True))
        if lab.startswith('RVD'): o.append(T(x0+w+48,yt+13.5,'范围外',11.5,GAP))
    o.append(L(x0,170,540,170,'#B9C2A6',1.2))
    for x,s in ((x0,'40'),(x0+4*k,'44'),(x0+8*k,'48')):
        o.append(L(x,170,x,172.5,'#B9C2A6',1.2)); o.append(T(x,188,s,12.5,MUTED,'middle'))
    o.append('</svg>'); return ''.join(o)

# ---------- ④ 分层增益条 ----------
def svg4():
    o=['<svg class="chart" viewBox="0 0 595 125" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    o.append(T(12,20,'AppWorld 测试池分层：RVD 增益（点）',13.5,INK,'start',True))
    o.append(T(583,20,'每池 8 条候选',12,MUTED,'end'))
    x0=96; k=300/11.7
    for i,(lab,v) in enumerate(STRATA):
        yt=36+i*26
        o.append(T(12,yt+12.5,lab,13,SOFT)); o.append(R(x0,yt,v*k,16,REA,rx=3))
        o.append(T(x0+v*k+8,yt+13,'+%.1f'%v,14,REA,'start',True))
    o.append(T(12,121,'该句未重申对照，同段上文为相对成对提示选择器。正确候选越少，增益越大',12,MUTED))
    o.append('</svg>'); return ''.join(o)

# ---------- ⑤ 一次性门控切片 ----------
def svg5():
    o=['<svg class="chart" viewBox="0 0 595 130" xmlns="http://www.w3.org/2000/svg" %s>'%FF]
    AMB='#8A5A00'
    o.append(R(8,22,104,48,'#FFFFFF',LINE,1.2,8))
    o.append(T(20,42,'候选检查点',13,INK,'start',True)); o.append(T(20,60,'由证据缓冲训练',11.5,SOFT))
    o.append(arrow_r(114,46,SOFT,22,7))
    o.append(R(136,8,214,76,'#EEF1E3',LOCK,1.4,10))
    o.append(T(150,28,'一次性门控切片',13,LOCK,'start',True))
    o.append(T(150,48,'全新 40 题已标注开发任务',11.5,SOFT))
    o.append(T(150,66,'配对 95% bootstrap 改进区间下界',11.5,SOFT))
    o.append(L(350,46,366,46,SOFT,1.8)+L(366,26,366,70,SOFT,1.8))
    o.append(L(366,26,379,26,SOFT,1.8)+head_r(386,26,SOFT)+L(366,70,379,70,SOFT,1.8)+head_r(386,70,SOFT))
    o.append(R(386,4,200,44,'#DDEBDD',GREEN,1.2,8)); o.append(T(398,31,'下界为正 → 替换当前验证器',12.5,GREEN,'start',True))
    o.append(R(386,48,200,44,'#F7E6C8',AMB,1.2,8)); o.append(T(398,75,'否则 → 沿用上一个验证器',12.5,AMB,'start',True))
    o.append(T(8,118,'干净标签：去门只差 0.3–0.5 点 ｜ 打乱证据、强制更新：无门 36.2 · 有门 40.5',12.5,SOFT))
    o.append('</svg>'); return ''.join(o)

CSS = """
@font-face{font-family:PosterCN;src:url('assets/fonts/poster.woff2') format('woff2');font-weight:400;font-display:block}
@page{size:%dpx %dpx;margin:0}
*{box-sizing:border-box}
:root{--bg:%s;--panel:%s;--line:%s;--ink:%s;--soft:%s;--muted:%s;--cov:%s;--rea:%s;--gap:%s;--lock:%s}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'PosterCN','Noto Sans CJK SC',sans-serif}
main{width:%dpx;height:%dpx;position:relative;overflow:hidden;display:flex;flex-direction:column;padding:40px 48px 30px}
p{margin:0}
.head{flex:0 0 auto}
.kicker{font-size:14px;letter-spacing:3px;color:#A3481F;font-weight:bold}  /* 页底色上的对比度 5.0（原 --rea #B5522A 仅 4.18） */
h1{font-size:38px;line-height:1.3;margin:12px 0 0;font-weight:bold;letter-spacing:-.3px}
h1 em{font-style:normal;color:var(--gap)}
.lead{font-size:18px;line-height:1.6;color:var(--soft);margin-top:12px;max-width:2040px}
.lead b{color:var(--ink)}
.body{flex:0 0 auto;display:flex;flex-direction:column;gap:18px;margin-top:18px}
.row{display:grid;grid-template-columns:1fr 26px 1fr 26px 1fr;column-gap:22px}
.r1{height:634px}
.r2{height:580px;grid-template-columns:repeat(3,1fr);column-gap:70px}
.chev{display:flex;align-items:center;justify-content:center}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:18px 22px 16px;display:flex;flex-direction:column;min-height:0;min-width:0;overflow:hidden}
.panel h2{font-size:21px;line-height:1.35;margin:0;font-weight:bold}
.panel .sub{font-size:14px;line-height:1.5;color:var(--muted);margin-top:3px;flex:0 0 auto}
svg.chart{width:100%%;display:block;flex:0 0 auto;margin-top:8px}
.bl{display:flex;flex-direction:column;gap:5px;flex:0 0 auto;margin-top:8px}
.li{display:grid;grid-template-columns:12px 1fr;column-gap:8px;font-size:15px;line-height:1.55;flex:0 0 auto}
.li i{font-style:normal;color:var(--gap);font-weight:bold}
.li b{color:var(--ink)}
.li b.c{color:var(--cov)} .li b.r{color:var(--rea)} .li b.g{color:var(--gap)}
.note{font-size:13px;line-height:1.55;color:var(--muted);margin-top:6px;flex:0 0 auto}
.k{font-size:15.5px;font-weight:bold;line-height:1.5;flex:0 0 auto;margin-top:8px}
.kb{font-size:15px;line-height:1.55;color:var(--soft);flex:0 0 auto}
.box{margin-top:8px;border:1.4px solid var(--rea);background:#FBEFEC;border-radius:10px;padding:9px 12px;font-size:14px;line-height:1.55;color:var(--soft);flex:0 0 auto}
.box b{color:var(--gap)}
.sh{font-size:15.5px;font-weight:bold;margin-top:10px;flex:0 0 auto}
.foot{flex:0 0 auto;font-size:13px;line-height:1.45;color:var(--muted);margin-top:14px;display:flex;justify-content:space-between;gap:30px}
"""%(W,H,BG,PANEL,LINE,INK,SOFT,MUTED,COV,REA,GAP,LOCK,W,H)

def li(s): return '<div class="li"><i>■</i><div>%s</div></div>'%s

def chev(): return '<svg width="26" height="40" viewBox="0 0 26 40" xmlns="http://www.w3.org/2000/svg"><polygon points="6,8 20,20 6,32" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/></svg>'%MUTED

html = []
html.append('<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n<title>2612.12902 · 一个成功率其实是两个数</title>\n<style>%s</style>\n</head>\n<body>\n<main>'%CSS)
html.append('<div class="head">')
html.append('<div class="kicker">SELECTION-034 · HARNESSRSI DAILY · 2612.12902 · F2 / F1 · judgment · 诊断 + 冻结池重放</div>')
html.append('<h1>solver 在进步，成功率没跟上：一个分数混着<em>“有没有对的”</em>和<em>“选没选中”</em><br>AppWorld 上缺口十个轮次从 8.7 点宽到 23.8 点——冻结候选池只换选择器：损失是<em>漏掉的</em>，不是缺失的</h1>')
html.append('<p class="lead">自演化系统改的是生成候选的 solver（技能、prompt、记忆、工作流），这些修改主要增强生成。多候选任务上成功要走两步：<b>生成一条对的轨迹</b>，并<b>在结果可见前认出它</b>。逐 checkpoint 只报一个端到端成功率，就把这两步混成了一个量。</p>')
html.append('</div>')
html.append('<div class="body">')
html.append('<div class="row r1">')
# ①
html.append('<div class="panel">')
html.append('<h2>① 一个分数，其实是两个量</h2><div class="sub">问题形式化（§2）· 池图为示意，非原文图</div>')
html.append(svg1())
html.append('<div class="bl">')
html.append(li('coverage 只取决于 solver、解码、候选数、任务集与检查器；realized accuracy 还取决于验证器——所以原文要求<b>两者并列报告</b>。'))
html.append(li('对的轨迹可能已经在池里，却被选择器丢掉：<b>solver 的进步不必变成任务成功</b>。'))
html.append('</div>')
html.append('<div class="note">示意说明：8 条候选取自 AppWorld 测试池分层的原文；试点各轮的候选数在缓存被剥离，对错与选中均为虚构示例。</div>')
html.append('</div>')
html.append('<div class="chev">%s</div>'%chev())
# ②
html.append('<div class="panel">')
html.append('<h2>② 缺口随 solver 演化变宽（Verification Plateau）</h2><div class="sub">试点：Qwen3-8B solver × GEPA 十轮 · 五个种子 · 固定自验证器 · 开发任务（§2）</div>')
html.append(svg2())
html.append('<div class="bl">')
html.append(li('判据事先指定：轮次 0–10 固定，要求缺口变化的配对 95% bootstrap 区间<b>下界大于零</b>，两个基准都成立。'))
html.append(li('固定验证器换成更强的 GPT-5.5 judge，平台期仍在（该条件下的缺口数值在缓存被剥离）。'))
html.append(li('<b>oracle 选择从每个保存的池中恰好收回</b>——排除检查器与汇总错误，损失落在选择上。'))
html.append('</div>')
html.append('<div class="note">连线只连轮 0 与轮 10 两个可见读数（中间轮次读数不在缓存）；纵轴自 25 点起截断；任务 ID、候选数、验证器提示、环境版本在各轮间固定。</div>')
html.append('</div>')
html.append('<div class="chev">%s</div>'%chev())
# ③
html.append('<div class="panel">')
html.append('<h2>③ 冻结池重放：池不动，只换选择器</h2><div class="sub">诊断的做法（§1–§4）· 重放读数取自 Table 2 的正文描述</div>')
html.append(svg3a()); html.append(svg3b())
html.append('<div class="bl">')
html.append(li('RVD 相对成对提示选择器（最强基线）：AppWorld <b class="r">+4.7</b>、LiveCodeBench <b class="r">+4.1</b>，Holm 校正后仍显著；三基准平均收回它留在 oracle coverage 之下的余量的 <b class="r">23.8%</b>。'))
html.append(li('静态自验证只作朴素参照，读数不在缓存。RVD 的验证器本体是权重训练、不在收录范围（见 ⑤），这里只把它当作“损失可收回”的诊断读数。'))
html.append(li('解法因此落在选择器：把每个保存的池重放一遍，就能把“solver 没生成”与“选择器没选中”分开量——<b>这是诊断，不是方法</b>。'))
html.append('</div>')
html.append('</div>')
html.append('</div>')  # r1
html.append('<div class="row r2">')
# ④
html.append('<div class="panel">')
html.append('<h2>④ 下一步改哪一边：先量余量与证据</h2><div class="sub">路线比较（Table 3）· 诊断重放子集（Figure 4）· 边界分析（§4）</div>')
html.append('<div class="bl">')
html.append(li('路线各抬什么量：solver 路线抬 coverage（AgentFlow 在三个基准上 coverage 最高）；RVD 在 base-solver coverage 上抬实际准确率。两者叠加（GEPA + RVD）在三个基准上实际准确率最高：AppWorld <b>47.6</b>、LiveCodeBench <b>61.4</b>、SWE-bench Verified <b>35.0</b>。'))
html.append(li('solver 演化在路线池上同样把缺口拉宽：GEPA 平均 <b class="g">+3.3</b> 点、AgentFlow <b class="g">+4.0</b> 点（相对无适配）。'))
html.append(li('验证器改进的回报在 solver 演化后更大：RVD 相对试点固定自验证器的增益，AppWorld 4.5 → <b class="r">10.9</b>、LiveCodeBench 2.1 → <b class="r">10.8</b>、SWE-bench Verified 4.2 → <b class="r">5.3</b> 点。'))
html.append('</div>')
html.append(svg4())
html.append('<div class="bl">')
html.append(li('SWE-bench Verified 是反面：余量 11.8 点，与 LiveCodeBench 的 11.2 接近，但可标注候选只占 <b class="g">18%</b>（AppWorld 46%）——增益只有 0.8 点，不显著。作者据此判断：限制增益的是稀疏监督，不是标签噪声或模型容量。'))
html.append(li('按“初始余量 × 证据可判定性”路由，前瞻测试 9 个设置里 <b>8 个选对</b>。限制：三个基准 × 三档预算，不支持一般性的资源分配或成本结论。'))
html.append('</div>')
html.append('</div>')
# ⑤
html.append('<div class="panel">')
html.append('<h2>⑤ 方法里可搬的非权重部件</h2><div class="sub">验证器本体是权重训练、不在收录范围；可搬的是评测器一侧的三条纪律</div>')
html.append('<div class="k">证据策略：评判 claim，不评判任务成败</div>')
html.append('<div class="kb">评判候选所承诺的 claim（如请求应产生的播放器状态）。覆盖该 claim 的状态 / 测试检查全过才给 1，失败未恢复给 0，其余弃权。两名评审在开发数据上审计，精度 95.5 / 96.8 / 91.4%（AppWorld / LiveCodeBench / SWE-bench Verified）。</div>')
html.append('<div class="k">弃权换精度（§4 消融）</div>')
html.append('<div class="kb">去掉弃权，产率 46.0% → 91.0%，精度 95.5% → 84.2%——<b>精确的标签比更多的标签要紧</b>。</div>')
html.append('<div class="k">一次性门控切片</div>')
html.append('<div class="kb">每轮在全新的一片 40 题已标注开发任务上只评一次；改进区间下界为正才替换，否则沿用上一个被接受的验证器。</div>')
html.append(svg5())
html.append('<div class="box"><b>不在收录范围：</b>验证器本体是冻结 Qwen3-8B 上的 rank-16 LoRA 适配器（38M 可训练参数），属权重训练。本报收录的是诊断、冻结池重放与上面三条评测器纪律。</div>')
html.append('</div>')
# ⑥
html.append('<div class="panel">')
html.append('<h2>⑥ 读法边界 · 对本仓读者</h2>')
html.append('<div class="bl">')
html.append(li('RVD 只收回漏掉的候选，造不出缺失的：要有余量，且已完成任务的证据能迁移到后续选择。'))
html.append(li('没有可审计信号的反馈（如主观质量判断）不在范围内——此时仍用 prompted 或闭源 judge，冻结池诊断仍可在小的已标注重放子集上做。'))
html.append(li('每个基准要自己的证据策略，在开发数据上验证、测试前冻结。'))
html.append(li('SWE-bench Verified 增益不显著；静态池上一次性训练已拿到大部分增益。'))
html.append(li('试点只有一个 solver 骨架（Qwen3-8B）与 GEPA；路线池上以 AgentFlow 复核缺口扩大。coverage 是相对官方检查器的（原文 checker-relative）。'))
html.append(li('据本文转述，Weaver 已量过生成–验证缺口；本报取用的是缺口随 solver 演化扩大与重放归因。'))
html.append(li('缓存限制：Related Work、Table 1–4、图注与消融末段不在缓存；GPT-5.5 judge 下的缺口数值与若干消融读数被剥离，本报不补写。'))
html.append('</div>')
html.append('<div class="sh">对本仓读者</div>')
html.append('<div class="bl">')
html.append(li('自改闭环里，固定选择器的余量随 solver 演化变大——<b>端到端分数涨得慢，不等于 solver 没进步</b>。'))
html.append(li('报数时 coverage 与实际准确率并列；决定下一步改哪个部件前，先在开发池上量余量与证据可判定性。'))
html.append(li('可搬：保存有序候选池、只换选择器的重放归因；验证器更新纪律（证据策略 + 弃权 + 一次性门控）。'))
html.append('</div>')
html.append('</div>')
html.append('</div>')  # r2
html.append('</div>')  # body
html.append('<div class="foot"><span>来源：arXiv 2612.12902v1（2026-12-08）节选缓存：摘要、§1–§4（§4 消融末段截断）、结论与 Limitations · 数字与主张逐项对照见 SOURCE.md · 程序化 QA 记录见 QA.md</span><span>问题档位是阅读优先级，不是审稿结论 · 本席未运行论文代码、未复现</span></div>')
html.append('</main>\n</body>\n</html>\n')
pathlib.Path('poster.html').write_text(''.join(html),encoding='utf-8')
print({'written':'poster.html','bytes':len(''.join(html).encode('utf-8')),'canvas':[W,H]})
