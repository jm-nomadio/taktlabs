"""CSS for the proof scenes. Keyframes are generated so every scene shares one loop (14s)."""

def keyframes():
    out = []
    for i in range(16):
        s = 3 + i * 5.2
        out.append(f"@keyframes pop{i}{{0%,{s:.1f}%{{opacity:0;transform:translateY(12px) scale(.98)}}{s+3.5:.1f}%,90%{{opacity:1;transform:none}}97%,100%{{opacity:0;transform:translateY(0)}}}}")
        out.append(f"@keyframes lit{i}{{0%,{s:.1f}%{{opacity:.32;filter:saturate(.2)}}{s+3:.1f}%,91%{{opacity:1;filter:none}}97%,100%{{opacity:.32;filter:saturate(.2)}}}}")
        out.append(f"@keyframes grow{i}{{0%,{s:.1f}%{{transform:scaleX(0)}}{s+9:.1f}%,92%{{transform:scaleX(1)}}98%,100%{{transform:scaleX(0)}}}}")
        out.append(f"@keyframes draw{i}{{0%,{s:.1f}%{{stroke-dashoffset:1}}{s+14:.1f}%,92%{{stroke-dashoffset:0}}98%,100%{{stroke-dashoffset:1}}}}")
    return "\n".join(out)


def slot_rules():
    r = []
    for i in range(16):
        r.append(f".scene[data-anim] .p{i}{{animation:pop{i} var(--T) cubic-bezier(.2,.7,.2,1) infinite backwards}}"
                 f".scene[data-anim] .l{i}{{animation:lit{i} var(--T) ease-out infinite backwards}}"
                 f".scene[data-anim] .g{i}{{transform-origin:0 50%;animation:grow{i} var(--T) cubic-bezier(.3,.6,.2,1) infinite backwards}}"
                 f".scene[data-anim] .d{i}{{stroke-dasharray:1;animation:draw{i} var(--T) ease-in-out infinite backwards}}")
    return "".join(r)


BASE = r"""
.scene{--T:14s;--pine:#2F5D50;--deep:#1E3D34;--paper:#F1ECDF;--dune:#B58A4F;--moss:#5E8374;--sage:#C7D5CB;--mist:#E3EBE4;--sand:#EADFC8;--kraft:#D8C29B;--ink:#1E3D34;
container-type:inline-size;position:relative;border-radius:24px;overflow:hidden;background:var(--sb,var(--mist));color:var(--si,var(--ink));font:500 14px/1.35 var(--sans);isolation:isolate}
.scene>.in{padding:22px;position:relative}
.scene *{box-sizing:border-box}
.scene b{font-weight:700}
.scene .chip{display:inline-flex;align-items:center;gap:6px;padding:7px 12px;border-radius:999px;background:var(--paper);color:var(--deep);font-weight:600;font-size:13px;white-space:nowrap;box-shadow:0 1px 0 #1E3D3426}
.scene .chip.dk{background:var(--deep);color:var(--paper)}
.scene .chip.dn{background:var(--dune);color:#1b2a24}
.scene .chip.ln{background:transparent;box-shadow:inset 0 0 0 1.5px currentColor}
.scene .arr{display:inline-block;width:18px;height:2px;background:currentColor;opacity:.45;position:relative;flex:none}
.scene .arr::after{content:"";position:absolute;right:0;top:-3px;border:4px solid transparent;border-left:6px solid currentColor;border-right:0}
.scene .cap{font-size:13px;opacity:.72;margin-top:14px}
@keyframes beat{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@keyframes blink{0%,100%{opacity:.25}50%{opacity:1}}
@keyframes belt{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes dash{to{stroke-dashoffset:-24}}
@keyframes walk{0%{offset-distance:0%}84%,100%{offset-distance:100%}}
@keyframes dialmove{0%,28%{transform:translateX(0)}36%,64%{transform:translateX(100%)}72%,100%{transform:translateX(200%)}}
.scene[data-paused] *{animation-play-state:paused!important}
"""

# ---------------------------------------------------------------- nomadio: the week
NOM = r"""
.sc-nom{--sb:#DDE7DF}
.sc-nom .nom-flow{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px}
.sc-nom .plan{background:var(--deep);color:var(--paper)}
.sc-nom .nom-set{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:16px;font-size:13px}
.sc-nom .seg{display:inline-flex;background:#fff9;border-radius:999px;padding:3px;gap:2px}
.sc-nom .seg span{padding:5px 12px;border-radius:999px;font-weight:600;color:#1E3D34a0}
.sc-nom .seg span.on{background:var(--deep);color:var(--paper)}
.sc-nom .grid{margin-top:18px;display:grid;grid-template-columns:96px repeat(7,minmax(0,1fr));gap:8px 8px;align-items:stretch}
.sc-nom .grid>b.d{font-size:12px;text-align:center;opacity:.7;font-weight:600}
.sc-nom .grid>.rn{font-weight:700;font-size:13px;align-self:center}
.sc-nom .slot{min-height:54px;border-radius:12px;background:#ffffff55;position:relative}
.sc-nom .cd{position:absolute;inset:0;border-radius:12px;background:var(--paper);padding:7px 8px;display:flex;flex-direction:column;gap:4px;box-shadow:0 1px 0 #1E3D3430}
.sc-nom .cd u{display:block;height:4px;border-radius:3px;background:#1E3D342e;text-decoration:none}
.sc-nom .cd u:nth-child(2){width:70%}
.sc-nom .cd em{display:block;height:16px;border-radius:7px;background:linear-gradient(120deg,var(--moss),var(--sage))}
.sc-nom .cd.so{inset:10px 5px;padding:0;border-radius:999px;background:var(--pine)}
.sc-nom .cd.li{background:var(--deep)}
.sc-nom .cd.li u{background:#F1ECDF55}
.sc-nom .cd.ou{background:var(--sand)}
.sc-nom .cd.rv{background:transparent;box-shadow:inset 0 0 0 1.5px var(--pine);align-items:center;justify-content:center;font-size:11px;font-weight:700}
.sc-nom .cd small{font-size:11px;font-weight:700;opacity:.65;line-height:1}
@container (max-width:700px){
 .sc-nom .grid{grid-template-columns:repeat(7,minmax(0,1fr))}
 .sc-nom .grid>.rn{grid-column:1/-1;margin-top:6px;font-size:13px}
 .sc-nom .grid>.rn:first-of-type{margin-top:0}
 .sc-nom .grid>.sp{display:none}
 .sc-nom .slot{min-height:44px}
 .sc-nom .cd small{display:none}
 .sc-nom .cd.rv{font-size:0}
}
"""

def nom():
    days = ''.join(f'<b class="d">{d}</b>' for d in 'Mon Tue Wed Thu Fri Sat Sun'.split())
    def row(name, cells):
        out = f'<span class="rn">{name}</span>'
        for i in range(7):
            out += f'<span class="slot">{cells.get(i, "")}</span>'
        return out
    blog = lambda n: f'<span class="cd p{n}"><em></em><u></u><u></u><small>48h hold</small></span>'
    social = lambda n: f'<span class="cd so p{n}"></span>'
    rows = row('Plan and digest', {0: '<span class="cd rv p3">Plan</span>'})
    rows += row('Blog', {1: blog(5), 3: blog(7)})
    rows += row('Social', {i: social(6 + (i % 4)) for i in range(7)})
    rows += row('LinkedIn', {2: '<span class="cd li p9"><u></u><u></u></span>'})
    rows += row('Outreach drafts', {4: '<span class="cd ou p10"><u></u><u></u></span>'})
    rows += row('Review', {6: '<span class="cd rv p11">Lessons</span>'})
    return f'''<div class="scene sc-nom" role="img" aria-label="An illustrative week: search data feeds a strategist and a CMO agent, who make a weekly plan. Blog drafts, daily social drafts, a LinkedIn draft and outreach drafts are laid out across the week, with a review at the end. A setting controls how much is reviewed before it goes out."><div class="in">
<div class="nom-flow"><span class="chip p0">Search data</span><i class="arr"></i><span class="chip p1">Strategist</span><i class="arr"></i><span class="chip p2">CMO agent</span><i class="arr"></i><span class="chip plan p3">Weekly plan</span></div>
<div class="grid"><span class="sp"></span>{days}{rows}</div>
<div class="nom-set p12"><b>How hands-on</b><span class="seg"><span class="on">Review each post</span><span>Spot-check</span><span>Auto-publish</span></span><span style="opacity:.7">My setting today is the first. Auto-publish is a switch.</span></div>
</div></div>'''

# ---------------------------------------------------------------- video: film strip + phone
VID = r"""
.sc-vid{--sb:#15302A;--si:#F1ECDF}
.sc-vid .wrap2{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:26px;align-items:center}
.sc-vid .strip{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;padding:16px 14px;background:#0E211C;border-radius:14px;position:relative}
.sc-vid .strip::before,.sc-vid .strip::after{content:"";position:absolute;left:8px;right:8px;height:6px;background:repeating-linear-gradient(90deg,#F1ECDF30 0 8px,transparent 8px 20px);border-radius:3px}
.sc-vid .strip::before{top:4px}.sc-vid .strip::after{bottom:4px}
.sc-vid .fr{border-radius:8px;background:linear-gradient(160deg,#2F5D50,#1E3D34);padding:9px 10px;min-height:92px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:inset 0 0 0 1px #F1ECDF22}
.sc-vid .fr b{font:700 11px/1 var(--code);opacity:.6}
.sc-vid .fr span{font-weight:700;font-size:14px;line-height:1.15}
.sc-vid .fr small{font-size:12px;opacity:.7;line-height:1.2}
.sc-vid .fr.x{background:linear-gradient(160deg,#C79B5A,#A27A44);color:#14221c}.sc-vid .fr.x small{opacity:.85}
.sc-vid .fr.x b{opacity:.7}
.sc-vid .back{grid-column:1/-1;font-size:12px;opacity:.8;display:flex;gap:8px;align-items:center}
.sc-vid .back i{flex:1;height:0;border-top:2px dashed #F1ECDF66}
.sc-vid .ph{width:min(100%,190px);margin:0 auto;aspect-ratio:9/16;border-radius:26px;background:#0E211C;padding:8px;box-shadow:0 0 0 2px #F1ECDF33,0 20px 40px #0008;position:relative}
.sc-vid .scr{height:100%;border-radius:19px;background:linear-gradient(170deg,#3b6e5f,#1d4034 60%,#12281f);position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;padding:12px 12px 14px;gap:8px}
.sc-vid .scr::before{content:"";position:absolute;left:-10%;right:-10%;top:34%;height:30%;background:radial-gradient(ellipse at 50% 100%,#B58A4F55,transparent 70%)}
.sc-vid .cp{font-weight:700;font-size:17px;line-height:1.1;position:relative;display:flex;flex-wrap:wrap;gap:3px 6px}
.sc-vid .cp span{opacity:1}
.sc-vid .pr{height:4px;border-radius:2px;background:#F1ECDF30;position:relative;overflow:hidden}
.sc-vid .pr i{position:absolute;inset:0;background:var(--paper);transform-origin:0 50%}
.sc-vid .chk{display:flex;flex-wrap:wrap;gap:6px;margin-top:14px;justify-content:center}
.sc-vid .chk .chip{background:#F1ECDF1c;color:var(--paper);box-shadow:none;font-size:12px;padding:5px 10px}
.sc-vid .lis{display:flex;justify-content:center;margin-top:12px}
.scene[data-anim].sc-vid .cp span{animation:cap var(--T) linear infinite backwards}
.scene[data-anim].sc-vid .cp span:nth-child(2){animation-delay:.5s}.scene[data-anim].sc-vid .cp span:nth-child(3){animation-delay:1s}.scene[data-anim].sc-vid .cp span:nth-child(4){animation-delay:1.5s}.scene[data-anim].sc-vid .cp span:nth-child(5){animation-delay:2s}
@keyframes cap{0%,48%{opacity:.35}52%,60%{opacity:1}64%,100%{opacity:.35}}
.scene[data-anim].sc-vid .pr i{animation:prog var(--T) linear infinite backwards}
@keyframes prog{0%,40%{transform:scaleX(0)}88%,100%{transform:scaleX(1)}}
@container (max-width:700px){.sc-vid .wrap2{grid-template-columns:minmax(0,1fr)}.sc-vid .fr{min-height:84px}.sc-vid .ph{width:150px}}
"""

def vid():
    frames = [('1','Strategist','Picks one customer pain'),('2','Scriptwriter','Writes the script'),('3','Storyboarder','Plans the shots'),
              ('4','Story editor','Pass, revise or restart'),('5','Producer','Starts the render'),('6','Reviewer','Ships or sends back')]
    fr = ''.join(f'<div class="fr{" x" if n in "46" else ""} l{i}"><b>0{n}</b><span>{a}</span><small>{d}</small></div>' for i, (n, a, d) in enumerate(frames))
    return f'''<div class="scene sc-vid" role="img" aria-label="Six agents in a film strip: strategist, scriptwriter, storyboarder, story editor, producer and reviewer. The story editor can send work back. A finished vertical reel with word-timed captions renders, and then it waits to be listened to."><div class="in"><div class="wrap2">
<div><div class="strip">{fr}<p class="back">Story editor can send it back<i></i>after two trips, the agents stop and ask</p></div></div>
<div><div class="ph"><div class="scr"><div class="cp"><span>Short</span><span>videos</span><span>from</span><span>real</span><span>problems</span></div><div class="pr"><i></i></div></div></div>
<div class="chk"><span class="chip p6">Reel</span><span class="chip p7">Cover frame</span><span class="chip p8">Captions</span><span class="chip p9">QA report</span></div>
<div class="lis p11"><span class="chip dn">Listen, then post</span></div></div>
</div></div></div>'''

# ---------------------------------------------------------------- advanture: trail map
ADV = r"""
.sc-adv{--sb:#E9DEC6;--si:#2a2a1c}
.sc-adv svg{display:block;width:100%;height:auto}
.sc-adv .mob{display:none}
.sc-adv .contour{fill:none;stroke:#8d7a4f;stroke-opacity:.28;stroke-width:1.2}
.sc-adv .trail{fill:none;stroke:#1E3D34;stroke-width:5;stroke-linecap:round;stroke-dasharray:2 11}
.sc-adv .back{fill:none;stroke:#B58A4F;stroke-width:3;stroke-dasharray:8 7;stroke-linecap:round}
.sc-adv .wp circle{fill:var(--paper);stroke:#1E3D34;stroke-width:3}
.sc-adv .wp text{font:700 17px var(--sans);fill:#1E3D34}
.sc-adv .wp tspan{font-weight:500;font-size:14px;fill:#1E3D34b0}
.sc-adv .num{font:700 13px var(--code);fill:#1E3D34}
.sc-adv .hiker{offset-rotate:0deg;offset-distance:62%}
.sc-adv .summit text{font:700 17px var(--sans);fill:#1E3D34}
.sc-adv .summit tspan{font:500 14px var(--sans);fill:#1E3D34b0}
.sc-adv .map{position:relative}
.scene[data-anim].sc-adv .hiker{animation:walk var(--T) linear infinite}
@container (max-width:640px){.sc-adv .dsk{display:none}.sc-adv .mob{display:block}}
"""
D_PATH = "M70 290 C170 290 190 210 270 225 C350 240 360 300 450 270 C540 240 520 150 600 150 C680 150 700 100 740 70"
M_PATH = "M60 500 C130 500 210 480 280 425 C350 370 110 400 80 330 C50 260 230 300 280 235 C330 170 60 190 110 130"

def adv():
    contours = ''.join(f'<ellipse class="contour" cx="560" cy="150" rx="{40+i*38}" ry="{28+i*26}" transform="rotate(-14 560 150)"/>' for i in range(8))
    contours += ''.join(f'<ellipse class="contour" cx="150" cy="320" rx="{50+i*40}" ry="{30+i*24}" transform="rotate(12 150 320)"/>' for i in range(6))
    mcont = ''.join(f'<ellipse class="contour" cx="260" cy="130" rx="{30+i*30}" ry="{20+i*22}"/>' for i in range(6)) + ''.join(f'<ellipse class="contour" cx="70" cy="440" rx="{40+i*34}" ry="{26+i*20}"/>' for i in range(5))
    d_wp = [(70, 290, 'Storyboard', 'before any cutting', 0, 18, 330), (270, 225, 'Review-first edit', 'cut gets a look', 1, 270, 190),
            (450, 270, 'Pre-post checklist', 'privacy, link, keyword', 2, 450, 318), (600, 150, 'Post', 'in a chosen slot', 3, 600, 104)]
    dw = ''.join(f'<g class="wp l{n}"><circle cx="{x}" cy="{y}" r="15"/><text class="num" x="{x}" y="{y+5}" text-anchor="middle" style="font:700 13px var(--code)">{n+1}</text><text x="{tx}" y="{ty}" text-anchor="{"middle" if n else "start"}">{t}<tspan x="{tx}" dy="20">{s}</tspan></text></g>'
                 for x, y, t, s, n, tx, ty in d_wp)
    d_wp5 = '<g class="wp l4"><circle cx="740" cy="70" r="15"/><text class="num" x="740" y="75" text-anchor="middle" style="font:700 13px var(--code)">5</text></g>'
    m_wp = [(60, 500, 'Storyboard', 'before any cutting', 0), (280, 425, 'Review-first edit', 'the cut gets a look', 1), (80, 330, 'Pre-post checklist', 'privacy, link, keyword', 2),
            (280, 235, 'Post', 'in a chosen slot', 3), (110, 130, 'Keyword reply', 'free guide by DM', 4)]
    mw = ''
    for x, y, t, s, n in m_wp:
        anchor, tx = ('start', x + 26) if x < 200 else ('end', x - 26)
        mw += f'<g class="wp l{n}"><circle cx="{x}" cy="{y}" r="14"/><text class="num" x="{x}" y="{y+5}" text-anchor="middle" style="font:700 13px var(--code)">{n+1}</text><text x="{tx}" y="{y-2}" text-anchor="{anchor}" style="font-size:16px">{t}<tspan x="{tx}" dy="19" style="font-size:13px">{s}</tspan></text></g>'
    return f'''<div class="scene sc-adv" role="img" aria-label="A trail with five stops: storyboard, review-first edit, pre-post checklist, post, and a keyword reply that sends a guide by direct message. A Sunday review at the summit sends one idea back to the start."><div class="in"><div class="map">
<svg class="dsk" viewBox="0 0 820 380" aria-hidden="true">{contours}<path class="back d" d="M700 52 C650 20 420 20 300 70 C160 120 60 200 60 262" style="opacity:.9"/><path class="trail" d="{D_PATH}"/>{dw}{d_wp5}<g class="hiker" style="offset-path:path('{D_PATH}')"><circle r="17" fill="#2F5D5040"/><circle r="10" fill="#2F5D50"/></g>
<g class="summit l5"><text x="640" y="34" text-anchor="end" style="font:700 17px var(--sans)">Sunday review</text><text x="640" y="54" text-anchor="end" style="font:500 14px var(--sans);fill:#1E3D34b0">read-only: one idea back to the start</text></g><g class="wp l4"><text x="808" y="132" text-anchor="end" style="font:700 17px var(--sans)">Keyword reply<tspan x="808" dy="20" style="font:500 14px var(--sans);fill:#1E3D34b0">free guide by DM</tspan></text></g></svg>
<svg class="mob" viewBox="0 0 360 540" aria-hidden="true">{mcont}<path class="trail" d="{M_PATH}"/>{mw}<g class="hiker" style="offset-path:path('{M_PATH}')"><circle r="15" fill="#2F5D5040"/><circle r="9" fill="#2F5D50"/></g><text x="340" y="40" text-anchor="end" style="font:700 15px var(--sans)">Sunday review</text><text x="340" y="59" text-anchor="end" style="font:500 13px var(--sans);fill:#1E3D34b0">read-only: one idea back to the start</text></svg>
</div></div></div>'''

# ---------------------------------------------------------------- cash: forecast chart
CASH = r"""
.sc-cash{--sb:#F4F0E4}
.sc-cash .feeds{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center}
.sc-cash .feeds .chip{background:#fff;gap:8px}
.sc-cash .feeds .chip i{width:9px;height:9px;border-radius:50%;background:var(--pine)}
.sc-cash .stw{position:relative;display:inline-grid}
.sc-cash .stw>span{grid-area:1/1}
.sc-cash .stw .stale{background:#E9D3A4;color:#4a3410;opacity:0}.sc-cash .stw .stale i{background:var(--dune)}
.scene[data-anim].sc-cash .stw .stale{animation:stale var(--T) infinite backwards}
.scene[data-anim].sc-cash .stw .fresh{animation:fresh var(--T) infinite backwards}
@keyframes stale{0%,5%{opacity:1}22%,100%{opacity:0}}
@keyframes fresh{0%,22%{opacity:0}28%,100%{opacity:1}}
.sc-cash .hold{font-size:13px;opacity:.8}
.sc-cash .row2{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:22px;margin-top:20px;align-items:start}
.sc-cash svg{display:block;width:100%;height:auto;overflow:visible}
.sc-cash .gridl{stroke:#1E3D3418;stroke-width:1}
.sc-cash .act{fill:none;stroke:var(--deep);stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round}
.sc-cash .fc{fill:none;stroke:var(--pine);stroke-width:3;stroke-dasharray:3 9;stroke-linecap:round}
.sc-cash .band{fill:#2F5D5022}
.sc-cash .now{stroke:var(--dune);stroke-width:2;stroke-dasharray:4 5}
.sc-cash .axis{display:flex;justify-content:space-between;font-size:12px;opacity:.7;margin-top:6px}
.sc-cash .ex{display:grid;gap:10px}
.sc-cash .ex h4{margin:0;font:700 14px var(--sans)}
.sc-cash .ex div{background:#fff;border-radius:14px;padding:11px 14px;display:grid;gap:3px;box-shadow:0 1px 0 #1E3D3426}
.sc-cash .ex small{opacity:.7;font-size:12.5px}
.sc-cash .snap{display:inline-block;margin-top:10px}
@container (max-width:700px){.sc-cash .row2{grid-template-columns:minmax(0,1fr)}}
"""

def cash():
    return '''<div class="scene sc-cash" role="img" aria-label="Overnight feeds from bank, billing, payables and spend each carry an as-of date. A stale feed makes the run hold and retry instead of publishing. The forecast line is then drawn from today forward, a dated snapshot is saved, and a short list of exceptions is assigned to owners."><div class="in">
<div class="feeds"><span class="chip">Cash<i></i></span><span class="chip">Receivables<i></i></span><span class="stw"><span class="chip stale">Payables, stale <i></i></span><span class="chip fresh">Payables <i></i></span></span><span class="chip">Spend<i></i></span><span class="hold">A stale feed holds the run and retries</span></div>
<div class="row2"><div>
<svg viewBox="0 0 640 230" aria-hidden="true"><g class="gridl"><path d="M0 40H640M0 100H640M0 160H640M0 220H640"/></g>
<path class="band p5" d="M400 108 C450 90 500 70 560 78 L640 60 L640 160 L560 132 C500 128 450 150 400 128Z"/>
<path class="act d1" pathLength="1" d="M0 150 C40 120 70 170 110 140 C150 110 170 90 210 120 C250 150 280 100 320 110 C350 117 380 120 400 118"/>
<path class="now" d="M400 10V225"/>
<path class="fc d3" pathLength="1" d="M400 118 C450 110 500 100 560 105 C590 107 620 100 640 100" style="stroke-dasharray:3 9"/></svg>
<div class="axis"><span>Actuals, logged line by line</span><span>Today</span><span>Forecast</span></div>
<span class="chip dk snap p6">Dated snapshot saved</span></div>
<div class="ex p7"><h4>Exceptions only</h4><div class="p8"><b>Unusual payment</b><small>Likely cause proposed. Assigned to an owner.</small></div><div class="p9"><b>Late receivable</b><small>Likely cause proposed. Assigned to an owner.</small></div></div></div>
</div></div>'''

# ---------------------------------------------------------------- finance: ledger
FIN = r"""
.sc-fin{--sb:#F1EBDA}
.sc-fin .lw{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);gap:22px;align-items:start}
.sc-fin .led{background:#fffdf6;border-radius:14px;box-shadow:0 1px 0 #1E3D3426;overflow:hidden;background-image:repeating-linear-gradient(transparent 0 43px,#1E3D3414 43px 44px)}
.sc-fin .hd,.sc-fin .rw{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1.7fr) 128px;gap:12px;align-items:center;padding:0 16px;min-height:44px}
.sc-fin .hd{background:var(--deep);color:var(--paper);font-size:12.5px;font-weight:600}
.sc-fin .rw b{font-size:14px}.sc-fin .rw span{font-size:13.5px}
.sc-fin .tg{display:inline-flex;justify-content:center;padding:4px 10px;border-radius:999px;font-weight:700;font-size:12px;white-space:nowrap;position:relative}
.sc-fin .t-ex{background:#CFE0D3;color:#1d4034}
.sc-fin .t-lk{background:#EBD9AA;color:#4a3410}
.sc-fin .t-un{background:#E6C9B8;color:#5a2d17}
.sc-fin .tg.sw{position:relative;display:inline-grid;background:none;padding:0}.sc-fin .t-lk.sw>span{grid-area:1/1;display:inline-flex;justify-content:center;padding:4px 10px;border-radius:999px}
.sc-fin .sw .b2{background:#CFE0D3;color:#1d4034;opacity:1}
.sc-fin .sw .b1{background:#EBD9AA;color:#4a3410;opacity:0}
.scene[data-anim].sc-fin .sw .b1{animation:sw1 var(--T) infinite backwards}
.scene[data-anim].sc-fin .sw .b2{animation:sw2 var(--T) infinite backwards}
@keyframes sw1{0%,18%{opacity:1}44%,100%{opacity:0}}
@keyframes sw2{0%,44%{opacity:0}50%,100%{opacity:1}}
.sc-fin .brief{background:#fff;border-radius:14px;padding:16px;box-shadow:0 1px 0 #1E3D3426}
.sc-fin .brief h4{margin:0 0 10px;font:700 14px var(--sans)}
.sc-fin .brief ol{margin:0;padding:0;list-style:none;display:grid;gap:10px;counter-reset:n}
.sc-fin .brief li{counter-increment:n;display:grid;grid-template-columns:22px 1fr;gap:8px;font-size:13.5px;align-items:center}
.sc-fin .brief li::before{content:counter(n);display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--deep);color:var(--paper);font:700 12px var(--code)}
.sc-fin .brief small{display:block;opacity:.65;font-size:12px}
.sc-fin .note{margin-top:12px;font-size:12.5px;opacity:.7}
@container (max-width:760px){.sc-fin .lw{grid-template-columns:minmax(0,1fr)}.sc-fin .hd,.sc-fin .rw{grid-template-columns:minmax(0,1fr) auto;padding:10px 14px;gap:2px 8px}.sc-fin .hd span:nth-child(2),.sc-fin .rw span:nth-child(2){grid-column:1;grid-row:2}.sc-fin .hd{display:none}.sc-fin .rw{min-height:60px}}
"""

def fin():
    rows = [('Receivables', 'Won renewal with no invoice', '<span class="tg t-lk sw"><span class="b1">Likely cause</span><span class="b2">Explained</span></span>'),
            ('Recurring revenue', 'Contract and billing disagree', '<span class="tg t-ex">Explained</span>'),
            ('Payables and card spend', 'Card charge with no matching bill', '<span class="tg t-un">Unexplained</span>'),
            ('Close control', 'Open item before the cutoff', '<span class="tg t-ex">Explained</span>')]
    r = ''.join(f'<div class="rw p{i}"><b>{a}</b><span>{b}</span>{c}</div>' for i, (a, b, c) in enumerate(rows))
    return f'''<div class="scene sc-fin" role="img" aria-label="Specialist agents compare systems that should agree and tag each finding Explained, Likely cause or Unexplained. A second-opinion agent re-checks the likely-cause findings against fresh records. A brief writer sends one ranked daily brief."><div class="in"><div class="lw">
<div><div class="led"><div class="hd"><span>Area</span><span>What does not match</span><span>Tag</span></div>{r}</div><p class="note">Read-only agents. They never write to a system of record or contact anyone.</p></div>
<div class="brief p5"><h4>Daily brief, ranked</h4><ol><li class="p6"><span>Unexplained first<small>Needs a person to look</small></span></li><li class="p7"><span>Likely cause, re-checked<small>Second opinion each morning</small></span></li><li class="p8"><span>Explained, for the record<small>Money ties out and is paid</small></span></li></ol></div>
</div></div></div>'''

# ---------------------------------------------------------------- marketing: roundtable
MKT = r"""
.sc-mkt{--sb:#243F38;--si:#F1ECDF}
.sc-mkt .mw{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:24px;align-items:center}
.sc-mkt .ring{position:relative;aspect-ratio:1;max-width:420px;margin:0 auto;width:100%}
.sc-mkt .ring::before{content:"";position:absolute;inset:14%;border-radius:50%;border:2px dashed #F1ECDF40}
.sc-mkt .ctr{position:absolute;left:50%;top:50%;width:34%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:var(--paper);color:var(--deep);display:grid;place-items:center;text-align:center;font-weight:700;font-size:14px;line-height:1.15;padding:8px;box-shadow:0 0 0 8px #F1ECDF22}
.sc-mkt .sp{position:absolute;left:50%;top:50%;margin:-21px 0 0 -58px;width:116px;height:42px;text-align:center;line-height:1.1;padding:0 8px;border-radius:999px;background:#F1ECDF1f;color:var(--paper);display:grid;place-items:center;font-weight:600;font-size:12.5px;box-shadow:inset 0 0 0 1.5px #F1ECDF55;transform:rotate(var(--a)) translate(var(--r)) rotate(calc(var(--a)*-1))}
.sc-mkt .ring{--r:min(40cqw,176px)}
.sc-mkt .brief{background:var(--paper);color:var(--deep);border-radius:18px;padding:18px}
.sc-mkt .brief h4{margin:0 0 10px;font:700 15px var(--sans)}
.sc-mkt .brief ol{margin:0;padding:0;list-style:none;display:grid;gap:9px}
.sc-mkt .brief li{background:#fff;border-radius:12px;padding:10px 12px;display:grid;gap:7px}
.sc-mkt .brief li div{display:flex;gap:6px;flex-wrap:wrap}
.sc-mkt .brief li div i{font-style:normal;font-size:11.5px;font-weight:700;padding:3px 9px;border-radius:999px;background:#2F5D5018}
.sc-mkt .brief li div i.on{background:var(--pine);color:var(--paper)}
.sc-mkt .brief small{font-size:12.5px;opacity:.65;display:block;margin-top:8px}
.sc-mkt .full{display:inline}.sc-mkt .short{display:none}
@container (max-width:720px){.sc-mkt .mw{grid-template-columns:minmax(0,1fr)}.sc-mkt .ring{--r:min(36cqw,150px);max-width:340px}.sc-mkt .sp{width:74px;margin-left:-37px;height:32px;margin-top:-16px;font-size:11.5px;padding:0 4px}.sc-mkt .full{display:none}.sc-mkt .short{display:inline}.sc-mkt .ctr{font-size:12.5px}}
"""

def mkt():
    names = [('Marketing ops', 'Ops'), ('SEO', 'SEO'), ('Paid media', 'Paid'), ('Website', 'Web'), ('Content', 'Content'),
             ('Product marketing', 'Product'), ('Customer stories', 'Stories'), ('Project management', 'Projects')]
    sp = ''.join(f'<span class="sp l{i}" style="--a:{i*45-90}deg"><span class="full">{f}</span><span class="short">{s}</span></span>' for i, (f, s) in enumerate(names))
    return f'''<div class="scene sc-mkt" role="img" aria-label="Eight specialist agents report to a CMO strategist agent, which combines their work, resolves conflicts and ranks the priorities for the week. Named owners accept, decline or park each recommendation."><div class="in"><div class="mw">
<div class="ring">{sp}<div class="ctr">CMO strategist</div></div>
<div class="brief p9"><h4>Monday brief: the priorities</h4><ol><li class="p10">1. First priority<div><i class="on">Accept</i><i>Decline</i><i>Park</i></div></li><li class="p11">2. Second priority<div><i>Accept</i><i class="on">Decline</i><i>Park</i></div></li><li class="p12">3. Third priority<div><i>Accept</i><i>Decline</i><i class="on">Park</i></div></li></ol><small>Owners pick what to act on. The agents recommend only.</small></div>
</div></div></div>'''

# ---------------------------------------------------------------- quote builder
QTE = r"""
.sc-qte{--sb:#E5EAF0}
.sc-qte .qw{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:18px;align-items:stretch}
.sc-qte .pane{background:#fff;border-radius:16px;padding:18px;box-shadow:0 1px 0 #1E3D3426;display:grid;gap:14px;align-content:start}
.sc-qte h4{margin:0;font:700 14px var(--sans)}
.sc-qte .f{display:grid;gap:6px;font-size:12.5px;opacity:1}
.sc-qte .f>span{opacity:.65}
.sc-qte .f div{display:flex;gap:6px;flex-wrap:wrap}
.sc-qte .f i{font-style:normal;padding:7px 12px;border-radius:9px;background:#1E3D3410;font-weight:600;font-size:13px}
.sc-qte .f i.on{background:var(--deep);color:var(--paper)}
.sc-qte .ln{display:grid;grid-template-columns:minmax(0,1fr) 64px;gap:12px;align-items:center;padding:9px 0;border-bottom:1px solid #1E3D3418;font-size:13.5px}
.sc-qte .ln i{display:block;height:8px;border-radius:4px;background:#1E3D3426}
.sc-qte .ln.sp{background:#F4E6C6;border-radius:10px;padding:9px 10px;border:0;box-shadow:inset 0 0 0 1.5px var(--dune)}
.sc-qte .tags{display:flex;gap:6px;flex-wrap:wrap}
.sc-qte .tags .chip{font-size:12px;padding:5px 10px;background:#E5EAF0;box-shadow:none}
.sc-qte .tags .chip.eye{background:#fff;box-shadow:inset 0 0 0 1.5px #1E3D3440;opacity:.9}
.sc-qte .share{justify-self:start}
.sc-qte .btn2{display:inline-flex;gap:8px;padding:9px 16px;border-radius:10px;background:var(--deep);color:var(--paper);font-weight:700;font-size:13px}
@container (max-width:720px){.sc-qte .qw{grid-template-columns:minmax(0,1fr)}}
"""

def qte():
    return '''<div class="scene sc-qte" role="img" aria-label="A rep enters a package, users, term and reseller on the left. The quote on the right applies a volume tier, a term discount and a reseller margin from one rate card, shows any non-standard price as a visible special price, and ends in a shareable branded link."><div class="in"><div class="qw">
<div class="pane"><h4>The deal</h4>
<div class="f p0"><span>Package</span><div><i>Core</i><i class="on">Plus</i><i>Complete</i></div></div>
<div class="f p1"><span>Users</span><div><i class="on">Team</i><i>Department</i><i>Company</i></div></div>
<div class="f p2"><span>Term</span><div><i>1 year</i><i class="on">2 years</i><i>3 years</i></div></div>
<div class="f p3"><span>Reseller</span><div><i class="on">None</i><i>Partner</i></div></div></div>
<div class="pane"><h4>The quote</h4>
<div class="tags p4"><span class="chip">Volume tier</span><span class="chip">Term discount</span><span class="chip eye">Reseller margin: internal only</span></div>
<div><div class="ln p5"><span>Platform subscription</span><i></i></div><div class="ln p6"><span>Add-on module</span><i></i></div><div class="ln sp p7"><span><b>Special price</b> shown as an exception</span><i></i></div></div>
<div class="share p8"><span class="btn2">Share branded link</span></div></div>
</div></div></div>'''

# ---------------------------------------------------------------- rules: rulebook hub
RUL = r"""
.sc-rul{--sb:#E8E2EF;--si:#2b2638}
.sc-rul .rw3{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.25fr) minmax(0,.8fr);gap:18px;align-items:center}
.sc-rul .ask{display:grid;gap:14px}
.sc-rul .who{background:#fff;border-radius:14px;padding:12px 14px;box-shadow:0 1px 0 #2b263826;display:grid;gap:4px}
.sc-rul .who b{font-size:13.5px}.sc-rul .who span{font-size:12.5px;opacity:.7}
.sc-rul .book{background:#2b2638;color:#F1ECDF;border-radius:6px 16px 16px 6px;padding:18px 18px 18px 26px;box-shadow:inset 10px 0 0 #1b1726,0 14px 28px #2b263833;display:grid;gap:10px}
.sc-rul .book h4{margin:0;font:700 16px var(--sans)}
.sc-rul .ent{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:center;background:#F1ECDF14;border-radius:10px;padding:8px 10px;font-size:13.5px}
.sc-rul .ent i{font-style:normal;font-size:11.5px;font-weight:700;padding:3px 9px;border-radius:999px;background:#CFE0D3;color:#1d4034}
.sc-rul .ent i.inf{background:#EBD9AA;color:#4a3410}.sc-rul .ent i.pub{background:#D9D2EA;color:#2b2638}
.sc-rul .ent.gap{background:transparent;box-shadow:inset 0 0 0 1.5px #F1ECDF55;color:#F1ECDFc0}
.sc-rul .ent.gap i{background:transparent;color:#F1ECDFc0;box-shadow:inset 0 0 0 1.5px #F1ECDF55}
.sc-rul .fix{margin-top:16px;display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;font-size:13px}
@container (max-width:760px){.sc-rul .rw3{grid-template-columns:minmax(0,1fr)}.sc-rul .ask{grid-template-columns:repeat(3,minmax(0,1fr))}.sc-rul .who{padding:10px}}
@container (max-width:520px){.sc-rul .ask{grid-template-columns:minmax(0,1fr)}}
"""

def rul():
    return '''<div class="scene sc-rul" role="img" aria-label="A written rulebook of company definitions: sales, recurring revenue, churn and renewals, each tagged Confirmed, Inferred or Public. Different agents and analysts load it before answering, so they all count things the same way. A gap is marked not established until someone fills it, and each correction becomes a new rule."><div class="in"><div class="rw3">
<div class="ask"><div class="who p0"><b>Finance agent</b><span>Loads the rules first</span></div><div class="who p1"><b>Marketing agent</b><span>Loads the rules first</span></div><div class="who p2"><b>Leadership question</b><span>Same definitions, same answer</span></div></div>
<div class="book p3"><h4>How we count things</h4><div class="ent p4"><span>Sales</span><i>Confirmed</i></div><div class="ent p5"><span>Recurring revenue</span><i>Confirmed</i></div><div class="ent p6"><span>Churn</span><i class="inf">Inferred</i></div><div class="ent p7"><span>Renewals</span><i class="pub">Public</i></div><div class="ent gap p9"><span>A gap stays open</span><i>Not established</i></div></div>
<div class="ask"><div class="who p8"><b>When an answer is wrong</b><span>Leadership corrects it</span></div><div class="who p10"><b>The missing rule is added</b><span>Reviewed by a person</span></div><div class="who p11"><b>Every agent gets the fix</b><span>It holds from then on</span></div></div>
</div></div></div>'''

# ---------------------------------------------------------------- game processor: tickets
GAM = r"""
.sc-gam{--sb:#D9C49E;--si:#2c2310}
.sc-gam .lanes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;position:relative}
.sc-gam .lane{background:#F6EBD3;border-radius:14px;padding:14px;min-height:262px;position:relative;box-shadow:inset 0 0 0 1.5px #2c231018}
.sc-gam .lane h4{margin:0 0 4px;font:700 15px var(--sans)}
.sc-gam .lane p{margin:0;font-size:12.5px;opacity:.72;max-width:30ch}
.sc-gam .tk{position:absolute;left:14px;top:110px;width:calc(100% - 28px);background:#fffdf6;border-radius:10px;padding:10px 12px 10px 34px;box-shadow:0 2px 0 #2c231026;font-size:13px;font-weight:600;z-index:2}
.sc-gam .tk::before{content:"";position:absolute;left:11px;top:50%;width:11px;height:11px;margin-top:-5.5px;border-radius:50%;background:#D9C49E;box-shadow:inset 0 0 0 2px #2c231040}
.sc-gam .tk small{display:block;font-weight:500;opacity:.65;font-size:12px}
.sc-gam .stamp{position:absolute;right:12px;top:12px;font-weight:800;font-size:12px;padding:4px 9px;border-radius:6px;border:2px solid var(--pine);color:var(--pine);transform:rotate(6deg)}
.sc-gam .gplan{position:absolute;left:14px;right:14px;bottom:14px;border:2px dashed #2c231066;border-radius:10px;padding:8px 10px;font-size:12.5px;opacity:.85}
.sc-gam .gfoot{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:14px;align-items:center}
.sc-gam .gfoot .chip{background:#F6EBD3}
.scene[data-anim].sc-gam .tk.a{animation:tkA var(--T) cubic-bezier(.5,0,.2,1) infinite backwards}
.scene[data-anim].sc-gam .tk.b{animation:tkB var(--T) cubic-bezier(.5,0,.2,1) infinite backwards}
.scene[data-anim].sc-gam .tk.c{animation:tkC var(--T) cubic-bezier(.5,0,.2,1) infinite backwards}
@keyframes tkA{0%,10%{transform:translateX(-216%)}28%,36%{transform:translateX(-108%)}54%,92%{transform:none}98%,100%{transform:none;opacity:0}}
@keyframes tkB{0%,30%{transform:translateX(-108%);opacity:0}38%,50%{transform:translateX(-108%);opacity:1}66%,92%{transform:none;opacity:1}98%,100%{transform:none;opacity:0}}
@keyframes tkC{0%,55%{opacity:0}62%,92%{opacity:1}98%,100%{opacity:0}}
@container (max-width:640px){.sc-gam .lanes{grid-template-columns:minmax(0,1fr)}.sc-gam .lane{min-height:0;padding-bottom:14px}.sc-gam .tk{position:relative;left:0;top:auto;width:100%;margin-top:10px;transform:none!important;animation:none!important;opacity:1!important}.sc-gam .stamp{position:static;display:inline-block;margin-top:10px}.sc-gam .gplan{position:static;margin-top:10px}}
"""

def gam():
    return '''<div class="scene sc-gam" role="img" aria-label="Order tickets move across three stations: drop-off, the butcher queue, and ready for pickup. The butcher finalizes weights, which locks them and creates the invoice. Texting the customer and tap to pay are planned. A time clock and owner screens sit alongside."><div class="in"><div class="lanes">
<div class="lane"><h4>Drop-off</h4><p>Customer form on a phone or counter tablet, with a live estimate</p><div class="tk c"><span>Tag 3</span><small>Estimate shown</small></div></div>
<div class="lane"><h4>Butcher queue</h4><p>Claim an order, enter weights per cut</p><div class="tk b"><span>Tag 2</span><small>Weights going in</small></div></div>
<div class="lane"><h4>Ready for pickup</h4><p>Finalize locks the weights and makes the invoice</p><div class="tk a"><span>Tag 1</span><small>Invoice made</small></div><span class="stamp l10">Finalized</span><div class="gplan">Planned: text the customer, tap to pay</div></div>
</div><div class="gfoot"><span class="chip">Time clock with a PIN</span><span class="chip">Unpaid invoices</span><span class="chip">Pay periods</span><span class="chip">Price list</span></div></div></div>'''

# ---------------------------------------------------------------- command center: dashboard
CMD = r"""
.sc-cmd{--sb:#14291F;--si:#F1ECDF}
.sc-cmd .cw{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.25fr);gap:16px;align-items:start}
.sc-cmd .cpn{background:#F1ECDF10;border-radius:16px;padding:16px;box-shadow:inset 0 0 0 1px #F1ECDF22;display:grid;gap:10px;align-content:start}
.sc-cmd .cpn h4{margin:0;font:700 14px var(--sans)}
.sc-cmd .cpn li{list-style:none}
.sc-cmd ol,.sc-cmd ul{margin:0;padding:0;display:grid;gap:8px}
.sc-cmd .top3 li{background:#F1ECDF14;border-radius:10px;padding:9px 11px;font-size:13.5px}
.sc-cmd .hg{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:7px}
.sc-cmd .hg i{aspect-ratio:1;border-radius:8px;background:#7FB69A}
.sc-cmd .hg i.y{background:#E1B866}
.sc-cmd .lg{display:flex;gap:10px;font-size:12px;opacity:.75;flex-wrap:wrap}
.sc-cmd .lanes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.sc-cmd .ln{display:grid;gap:7px;align-content:start;min-height:96px;background:#F1ECDF0c;border-radius:10px;padding:8px}
.sc-cmd .ln b{font-size:11.5px;opacity:.75}
.sc-cmd .cardm{background:var(--paper);color:var(--deep);border-radius:8px;padding:7px 8px;font-size:12px;font-weight:700;line-height:1.15}
.sc-cmd .cardm.g{background:#C7D5CB}
.sc-cmd .gate{border:1.5px dashed #F1ECDF66;border-radius:8px;padding:6px 8px;font-size:11.5px;opacity:.85}
.scene[data-anim].sc-cmd .hg i{animation:hgon var(--T) infinite backwards}
.scene[data-anim].sc-cmd .hg i:nth-child(3n){animation-delay:.2s}.scene[data-anim].sc-cmd .hg i:nth-child(3n+1){animation-delay:.45s}.scene[data-anim].sc-cmd .hg i:nth-child(5n){animation-delay:.8s}
@keyframes hgon{0%,12%{opacity:.18}26%,92%{opacity:1}98%,100%{opacity:.18}}
@container (max-width:860px){.sc-cmd .cw{grid-template-columns:minmax(0,1fr)}}

"""

def cmd():
    hg = ''.join(f'<i class="{"y" if i == 7 else ""}"></i>' for i in range(18))
    return f'''<div class="scene sc-cmd" role="img" aria-label="A morning brief ranks the day's top three. A health grid shows every scheduled agent's last run as green or yellow, and a watchdog restarts stalled missions. Missions move across a board from planned to working to review to done, handled by a lead, a researcher, a builder and a reviewer."><div class="in"><div class="cw">
<div class="cpn p0"><h4>Morning brief</h4><ol class="top3"><li class="p1">Top priority today</li><li class="p2">Second priority</li><li class="p3">Third priority</li></ol><p class="lg">Plus proposed missions for multi-step work</p></div>
<div class="cpn p2"><h4>Every agent's last run</h4><div class="hg">{hg}</div><p class="lg"><span>Green: ran</span><span>Yellow: look closer</span></p></div>
<div class="cpn p4"><h4>Missions</h4><div class="lanes"><div class="ln"><b>Planned</b><span class="cardm g">Lead agent plans</span></div><div class="ln"><b>Working</b><span class="cardm l5">Researcher, read-only</span><span class="cardm l6">Builder, drafts only</span></div><div class="ln"><b>Review</b><span class="cardm l7">Reviewer checks work it did not make</span></div><div class="ln"><b>Done</b><span class="gate">Outward steps wait for a go-ahead</span></div></div></div>
</div></div></div>'''

# ---------------------------------------------------------------- home hero belt
HOME_CSS = r"""
.belt-wrap{margin-top:clamp(28px,4vw,48px)}
.belt{position:relative;overflow:hidden;border-radius:26px;background:var(--deep);color:var(--paper);padding:48px 0 26px}
.belt .lane{display:flex;gap:16px;width:max-content}
.belt .view{position:relative;height:64px}
.belt .layer{position:absolute;inset:0;overflow:hidden}
.belt .layer.todo{clip-path:inset(0 50% 0 0)}
.belt .layer.done{clip-path:inset(0 0 0 50%)}
.belt .it{flex:none;display:flex;align-items:center;gap:10px;height:56px;padding:0 22px;border-radius:999px;font-weight:700;font-size:17px;margin-top:4px}
.belt .todo .it{box-shadow:inset 0 0 0 2px #F1ECDF66;color:#F1ECDFd0}
.belt .done .it{background:var(--paper);color:var(--deep)}
.belt .done .it::before{content:"";width:18px;height:18px;border-radius:50%;background:var(--pine);box-shadow:inset 0 0 0 5px var(--paper),0 0 0 2px var(--pine)}
.belt .gate{position:absolute;left:50%;top:0;bottom:0;width:2px;background:#B58A4F;transform:translateX(-1px)}
.belt .gate::after{content:"Takt";position:absolute;left:50%;top:-6px;transform:translateX(-50%);background:var(--dune);color:#1b2a24;font-weight:800;font-size:12px;padding:3px 9px;border-radius:999px}
.belt .rail{height:8px;margin:12px 0 0;background:repeating-linear-gradient(90deg,#F1ECDF33 0 14px,transparent 14px 28px)}
.belt .dialrow{display:flex;justify-content:center;align-items:center;gap:12px;flex-wrap:wrap;margin-top:22px;padding:0 16px;font-size:14px}
.belt .dialrow .seg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:#F1ECDF1a;border-radius:999px;padding:4px;position:relative}
.belt .dialrow .seg span{position:relative;z-index:1;padding:8px 16px;border-radius:999px;font-weight:600;font-size:13.5px;text-align:center;white-space:nowrap}
.belt .dialrow .seg::before{content:"";position:absolute;left:4px;top:4px;bottom:4px;width:calc((100% - 8px)/3);border-radius:999px;background:var(--paper);transform:translateX(0)}
.belt .dialrow .seg span:first-child{color:var(--deep)}
@media (prefers-reduced-motion:no-preference){
 .js .belt .lane{animation:belt 26s linear infinite}
 .js .belt .gate::after{animation:beat 1.6s ease-in-out infinite}
 .js .belt .dialrow .seg::before{animation:dialmove 15s ease-in-out infinite}
 .js .belt[data-paused] *,.js .belt[data-paused] *::before,.js .belt[data-paused] *::after{animation-play-state:paused}
}
@media(max-width:600px){.belt .it{height:48px;padding:0 16px;font-size:15px}.belt .view{height:56px}.belt .dialrow .seg{width:min(100%,360px)}.belt .dialrow .seg span{white-space:normal;padding:8px 6px;font-size:12.5px;line-height:1.15}}
"""

def home_belt():
    items = ['Replies', 'Quotes', 'Reports', 'Posts', 'Schedules', 'Follow-ups', 'Time sheets', 'Invoices']
    seq = ''.join(f'<span class="it">{t}</span>' for t in items)
    lane = f'<div class="lane">{seq}{seq}{seq}{seq}</div>'
    return f'''<div class="belt-wrap"><div class="belt" role="img" aria-label="A steady belt of repeating jobs (replies, quotes, reports, posts, schedules, follow-ups, time sheets, invoices) passes a beat marker and comes out done. A control shows you choose how hands-on to be: review each item, spot-check, or let it run."><div class="view"><div class="layer todo">{lane}</div><div class="layer done">{lane}</div><span class="gate"></span></div><div class="rail"></div>
<div class="dialrow"><span>How hands-on you want to be</span><span class="seg"><span>Review each item</span><span>Spot-check</span><span>Runs on its own</span></span></div></div></div>'''


# ---------------------------------------------------------------- B2B overview: one foundation, four systems
HUBCSS = r"""
.sc-hub{--sb:#E6EBE3;--si:#1E3D34}
.sc-hub .hw{display:grid;gap:14px}
.sc-hub .top{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.sc-hub .sys{background:#fff;border-radius:16px;padding:14px;display:grid;gap:6px;align-content:start;box-shadow:0 1px 0 #1E3D3426;min-height:118px}
.sc-hub .sys b{font-size:15px}.sc-hub .sys span{font-size:12.5px;opacity:.72}
.sc-hub .sys i{font-style:normal;justify-self:start;font-size:11.5px;font-weight:700;padding:3px 10px;border-radius:999px;background:#CFE0D3;color:#1d4034;margin-top:4px}
.sc-hub .sys.q i{background:#DCE3EC;color:#22303f}
.sc-hub .base{background:var(--deep);color:var(--paper);border-radius:16px;padding:16px 18px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 18px;align-items:center}
.sc-hub .base b{font-size:16px}.sc-hub .base span{font-size:13px;opacity:.85}
.sc-hub .rail{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;height:22px;margin:-2px 0}
.sc-hub .rail i{width:2px;height:100%;background:var(--pine);opacity:.5;border-radius:2px;justify-self:center}
.sc-hub .out{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center}
.sc-hub .out .chip{background:var(--paper)}.sc-hub .out .chip.dk{background:var(--deep);color:var(--paper)}
@container (max-width:640px){.sc-hub .top{grid-template-columns:repeat(2,minmax(0,1fr))}.sc-hub .base{grid-template-columns:minmax(0,1fr)}.sc-hub .rail{display:none}}
"""

def hub():
    return '''<div class="scene sc-hub" role="img" aria-label="One written set of business rules sits under four systems: a daily cash forecast, a finance agent team, a marketing agent team with a strategist, and a quote builder app. Their findings arrive as short ranked briefs for the people who decide."><div class="in"><div class="hw">
<div class="top"><div class="sys p1"><b>Cash forecast</b><span>Rebuilds every morning, holds on stale data</span><i>Agent</i></div><div class="sys p2"><b>Finance agents</b><span>Compare systems that should agree</span><i>Agents</i></div><div class="sys p3"><b>Marketing agents</b><span>A strategist ranks the priorities</span><i>Agents</i></div><div class="sys q p4"><b>Quote builder</b><span>One rate card, visible special prices</span><i>App</i></div></div>
<div class="rail p5" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<div class="base p0"><b>Shared business rules</b><span>Written definitions every agent loads before it answers</span></div>
<div class="out"><span class="chip p6">Short ranked briefs in team chat</span><span class="chip dk p7">People decide what happens next</span></div>
</div></div></div>'''

SCENES = {'nomadio': nom, 'video-pipeline': vid, 'advanture-season': adv, 'cash-forecast': cash, 'finance-agents': fin,
          'marketing-agents': mkt, 'quote-builder': qte, 'business-rules': rul, 'reporting-agents': hub, 'game-processor': gam, 'command-center': cmd}
ALL_CSS = BASE + keyframes() + slot_rules() + NOM + VID + ADV + CASH + FIN + MKT + QTE + RUL + HUBCSS + GAM + CMD + HOME_CSS
