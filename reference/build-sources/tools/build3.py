#!/usr/bin/env python3
"""Takt Labs site, v3 look: soft, varied, one bespoke animated scene per proof."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import build as B
from content import PAGES, PROOFS, TILES, GROUPS
import content as C
from scenes_css import SCENES, ALL_CSS, home_belt
SB = {'nomadio':'#DDE7DF','video-pipeline':'#15302A','advanture-season':'#E9DEC6','cash-forecast':'#F4F0E4','finance-agents':'#F1EBDA','marketing-agents':'#243F38','quote-builder':'#E5EAF0','business-rules':'#E8E2EF','reporting-agents':'#E6EBE3','game-processor':'#D9C49E','command-center':'#14291F'}
from v3data import V, DIAL, TILE_LINES, GROUP_LINES, PAGE_REP
from b2b import TEAM_SLUGS

ROOT = B.ROOT
HREF2SLUG = lambda h: h.split('/')[-1].replace('.html', '')

V3_CSS = r"""
:root{--code:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace;--mono:var(--sans);--rad:22px}
body{font-size:17px;line-height:1.62}
h1,h2,h3{font-family:var(--sans);font-weight:700;letter-spacing:-.025em}
h1{font-size:clamp(38px,6.6vw,84px);line-height:1;letter-spacing:-.04em}
h2{font-size:clamp(28px,3.9vw,44px);line-height:1.08}
h3{font-size:20px;line-height:1.25;letter-spacing:-.015em}
.lede{font-size:clamp(18px,1.9vw,21px);line-height:1.55;max-width:60ch}
.label,.tag,.svc h4,.tool .give b,.facts b,.tblock dt{text-transform:none;letter-spacing:0;font-family:var(--sans)}
.band+.band{border-top:0}
main>section.band:not(.ctab):nth-of-type(even){background:var(--panel)}
.brk::after{display:none}
.hero.topo::before,.ctab.topo::before{opacity:.5}
.btn{border-radius:999px;font-family:var(--sans);font-weight:700;letter-spacing:-.005em}
.btn.cta{font-size:19px;padding:12px 28px}
.more{font-family:var(--sans);font-weight:600;border-bottom-width:2px}
.nav a{font-family:var(--sans);font-weight:500;font-size:15.5px;border-radius:999px}
.top{background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:saturate(1.2) blur(10px);-webkit-backdrop-filter:saturate(1.2) blur(10px)}
.crumb{font-family:var(--sans);font-size:15px}
.js .reveal{opacity:1}
.small{font-size:15px}

/* home hero */
.hhero{padding:clamp(44px,7vw,96px) max(5vw,16px) clamp(40px,5vw,72px)}
.hhero h1{max-width:13ch;font-size:clamp(46px,9vw,112px)}
.hhero .lede{margin-top:22px;max-width:52ch}

/* three ways */
.ways{border:0;gap:16px;background:none}
.way{border-radius:var(--rad);padding:28px;border:0;gap:14px}
.way+.way{border-left:0}
.way:nth-child(1){background:#EADFC8;color:#1E3D34}.way:nth-child(1) p{color:#1E3D34cc}
.way:nth-child(2){background:#C7D5CB;color:#1E3D34}.way:nth-child(2) p{color:#1E3D34cc}
.way:nth-child(3){background:var(--deep);color:var(--paper)}.way:nth-child(3) p{color:#F1ECDFcc}.way:nth-child(3) .more{border-color:var(--dune)}
.way .n{font-family:var(--sans);font-weight:600;font-size:14px;opacity:.75;color:inherit}
.way h3{font-size:26px}
.way .more{color:inherit}
@media(max-width:860px){.way+.way{border-top:0}}

/* dial section */
.dialc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;background:var(--panel);padding:6px;border-radius:26px;max-width:620px;margin-top:22px}
.dialc span{display:grid;place-items:center;text-align:center;padding:13px 8px;border-radius:20px;font-weight:600;font-size:15px;line-height:1.2;color:var(--muted);min-height:52px}
.dialc span.on{background:var(--ink);color:var(--bg)}
.band .dialc{background:var(--bg)}
.dialcap{margin-top:10px;font-size:15px;color:var(--muted)}
.dialcap b{color:var(--ink)}
.dial3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:30px}
.dial3 article{border-radius:var(--rad);padding:24px;background:var(--raised);display:grid;gap:8px;align-content:start}
.dial3 article:nth-child(2){background:#C7D5CB;color:#1E3D34}.dial3 article:nth-child(2) p{color:#1E3D34cc}
.dial3 article:nth-child(3){background:var(--deep);color:var(--paper)}.dial3 article:nth-child(3) p{color:#F1ECDFcc}
.dial3 p{color:var(--muted)}
@media(max-width:860px){.dial3{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.dialc span{font-size:13.5px;padding:10px 4px}}

/* how it works */
.hsteps{border-top:0;gap:14px}
.hsteps li,.hsteps li+li{border:0;background:var(--raised);border-radius:var(--rad);padding:24px}
.hsteps li::before{border:0;background:var(--ink);color:var(--bg);font-family:var(--sans)}
@media(max-width:860px){.hsteps.three li,.hsteps.three li+li{border:0;padding:24px}.hsteps li:nth-child(3){padding-left:24px}}

/* tiles with scene thumbnails */
.tiles{gap:22px}
.tile{padding:0;border:0;background:none;gap:14px;border-radius:var(--rad)}
.tile:hover h3{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px;text-decoration-color:var(--dune)}
.thumb{position:relative;overflow:hidden;border-radius:var(--rad);aspect-ratio:16/10;background:var(--panel);isolation:isolate;box-shadow:0 1px 0 var(--line);transition:transform .25s}
.tile:hover .thumb{transform:translateY(-3px)}
.thumb .scene{position:absolute;left:0;top:0;width:1000px;border-radius:0;transform-origin:0 0;transform:translateY(var(--ty,0px)) scale(var(--s,.34));pointer-events:none}
.tile .tb{display:grid;gap:6px;padding:0 4px}
.tile .ind{font:500 14px/1.3 var(--sans);color:var(--muted)}
.tile h3{font-size:22px}
.tile p{font-size:16px;line-height:1.5}
.tile .go{font-family:var(--sans);font-weight:600;margin-top:2px}
.tiles.feat{grid-template-columns:repeat(6,minmax(0,1fr))}
.tiles.feat .tile{grid-column:span 2}
.tiles.feat .tile:nth-child(1),.tiles.feat .tile:nth-child(4){grid-column:span 4}
.tiles.feat .tile:nth-child(2),.tiles.feat .tile:nth-child(3){grid-column:span 2}
.tiles.feat .tile:nth-child(5),.tiles.feat .tile:nth-child(6){grid-column:span 3}
.tiles.feat .tile:nth-child(1) .thumb,.tiles.feat .tile:nth-child(4) .thumb{aspect-ratio:2.1/1}.tiles.feat .tile:nth-child(5) .thumb,.tiles.feat .tile:nth-child(6) .thumb{aspect-ratio:16/9}
@media(max-width:980px){.tiles.feat{grid-template-columns:repeat(2,minmax(0,1fr))}.tiles.feat .tile,.tiles.feat .tile:nth-child(n){grid-column:span 1}.tiles.feat .tile .thumb,.tiles.feat .tile:nth-child(n) .thumb{aspect-ratio:16/10}}
@media(max-width:620px){.tiles.feat{grid-template-columns:minmax(0,1fr)}}
.group h2{font-size:clamp(26px,3vw,36px)}

/* services */
.svc{border:0;background:var(--raised);border-radius:var(--rad);padding:clamp(22px,3.4vw,40px);margin-top:16px}
.svc:first-of-type{border:0}
.svc .yours{background:var(--bg);border:0;border-radius:16px;padding:18px 20px}
.svc h4{font-weight:700;font-size:14px;color:var(--ink)}

/* app, form, faq */
.tool{border-radius:var(--rad);border:0}.tool.opt{border:2px dashed var(--line)}
.tool .row{font-family:var(--sans)}
.plan{border-radius:var(--rad);border:0}.plan.main{border:0;background:var(--deep);color:var(--paper)}
.plan.main .price small{color:#F1ECDFb0}.plan.main li{border-color:#F1ECDF30}
.price{font-family:var(--sans)}
.planning{border-radius:999px;font-family:var(--sans)}
.pq .q{font-family:var(--sans)}
.inbuild{font-family:var(--sans)}
.form{border-radius:var(--rad);border:0}
.form label,.form .hint,.msg{font-family:var(--sans)}
.form input,.form textarea{border-radius:14px}
.msg{border-radius:14px}
summary{font-family:var(--sans)}
details{border-bottom-color:var(--line)}
.extras b,.extras .p{font-family:var(--sans)}
.facts li{border-color:var(--line)}
.facts{border-top-color:var(--line)}
.ctab{border-radius:0}
.foot .tl,.foot nav a,.foot .fine{font-family:var(--sans)}

/* proof pages */
.ph{padding:clamp(34px,5vw,60px) max(5vw,16px) 0;position:relative}
.ph .crumb{margin-bottom:20px}
.ph h1{font-size:clamp(36px,6vw,72px);max-width:17ch}
.ph .lede{margin-top:18px}
.frow{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 26px;margin:0}
.frow div{border-top:2px solid currentColor;padding-top:9px;border-color:var(--line)}
.frow dt{font-size:13.5px;color:var(--muted);font-weight:500}
.frow dd{margin:2px 0 0;font-size:15.5px;line-height:1.4;font-weight:500}
.swrap{margin:clamp(28px,4vw,44px) auto 0;max-width:1180px;position:relative}
.pz{display:block;margin:10px 0 0 auto;border:0;background:none;color:var(--muted);font:500 14px var(--sans);text-decoration:underline;text-underline-offset:3px;padding:6px 2px;cursor:pointer;min-height:36px}
.pz:hover{color:var(--ink)}
.ph.C .pz{color:#F1ECDFc9}
.btn:active{transform:translateY(1px)}
.pz{display:none}.js .pz{display:block}
.ph.A .top2{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.8fr);gap:28px clamp(28px,6vw,80px);align-items:end}
.ph.A .frow{grid-template-columns:minmax(0,1fr)}
.ph.B .top2{text-align:center;display:grid;justify-items:center;gap:6px}
.ph.B h1{max-width:16ch}
.ph.B .lede{margin-inline:auto}
.ph.B .frow{margin-top:26px;text-align:left;width:100%;max-width:1000px;grid-template-columns:repeat(4,minmax(0,1fr))}
.ph.B .crumb{justify-self:center}
.ph.C{background:#1E3D34;color:#F1ECDF;--ink:#F1ECDF;--muted:#F1ECDFc9;--line:#F1ECDF40;padding-bottom:0}
.ph.C .crumb a{color:#F1ECDFc9}
.ph.C .top2{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:28px clamp(28px,6vw,80px);align-items:end}
.ph.C .frow{grid-template-columns:minmax(0,1fr)}
.ph.C .swrap{margin-bottom:clamp(-84px,-7vw,-48px)}
.ph.C+.band{padding-top:clamp(110px,12vw,170px)}
.ph:not(.C){padding-bottom:0}
.ph.A+.band,.ph.B+.band{padding-top:clamp(56px,7vw,96px)}
@media(max-width:900px){.ph.A .top2,.ph.C .top2{grid-template-columns:minmax(0,1fr)}.ph.B .frow{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.frow{grid-template-columns:minmax(0,1fr)}.ph.B .frow{grid-template-columns:minmax(0,1fr)}.ph.C .swrap{margin-bottom:-36px}}
.prob{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:start}
.prob .bigq{font:500 clamp(22px,2.8vw,32px)/1.3 var(--sans);letter-spacing:-.02em;margin-top:14px;text-wrap:pretty}
.prob .bigq::before{content:"\201C";display:block;font:700 84px/.7 var(--sans);color:var(--dune);height:40px;margin-bottom:6px}
.prob .para{margin-top:14px;font-size:14.5px;color:var(--muted)}
@media(max-width:860px){.prob{grid-template-columns:minmax(0,1fr)}}
.tl{list-style:none;margin:22px 0 0;padding:0;counter-reset:s;position:relative}
.tl::before{content:"";position:absolute;left:19px;top:20px;bottom:20px;width:2px;background:var(--line)}
.tl li{position:relative;padding:0 0 22px 60px;counter-increment:s}
.tl li::before{content:counter(s);position:absolute;left:0;top:0;width:40px;height:40px;border-radius:50%;background:var(--ink);color:var(--bg);display:grid;place-items:center;font:700 16px var(--sans)}
.tl li p{max-width:60ch;padding-top:6px}
.tl li:last-child{padding-bottom:0}
.sc{list-style:none;margin:0;padding:0;counter-reset:s;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.sc li{counter-increment:s;background:var(--raised);border-radius:var(--rad);padding:22px 22px 22px 70px;position:relative}
.sc li::before{content:counter(s);position:absolute;left:20px;top:20px;width:36px;height:36px;border-radius:12px;background:var(--ink);color:var(--bg);display:grid;place-items:center;font:700 16px var(--sans)}
.sc li:nth-child(even){background:color-mix(in srgb,var(--raised) 70%,var(--panel))}
@media(max-width:760px){.sc{grid-template-columns:minmax(0,1fr)}}
.stepsec .sc{margin-top:26px}
.stepsec h2{max-width:20ch}
.dialsec .two{align-items:start}
.dialsec ul.ticks{margin-top:6px}
.dialsec .ticks li{border-top:1px solid var(--line);padding:13px 0 13px 6px}
.dialsec .ticks li::before{display:none}
.out div{border-radius:16px;border:0;background:var(--bg)}
.band:not(:nth-of-type(even)) .out div{background:var(--raised)}
.tag{border:0;border-radius:999px;background:var(--ink);color:var(--bg);padding:4px 11px;font-weight:600;font-size:13px}
.tag.q{background:transparent;box-shadow:inset 0 0 0 1.5px var(--muted);color:var(--muted)}
.card{border:0;border-radius:var(--rad);padding:26px}
.cards.yrs .card{position:relative;overflow:hidden}
.cards.yrs .card::before{content:"";position:absolute;left:0;top:0;right:0;height:8px;background:var(--dune)}
.cards.yrs .card:nth-child(2)::before{background:var(--moss,#5E8374)}
.cards.yrs .card:nth-child(3)::before{background:var(--pine)}
.team{column-gap:40px}
.team li{border-top-color:var(--line)}
.team b{font-family:var(--sans);font-size:16px}
.pn a{font-family:var(--sans);font-weight:600}
@media (prefers-reduced-motion:reduce){.pz{display:none!important}}
[data-userpause] .scene *,[data-userpause] .belt,[data-userpause] .belt *,[data-userpause] .belt *::before,[data-userpause] .belt *::after{animation-play-state:paused!important}
.js .scene .hiker{offset-distance:62%}
.focus-ring:focus-visible{outline:3px solid var(--ink)}
"""

INLINE_JS_HEAD = "<script>document.documentElement.classList.add('js')</script>"

SITE_JS = r"""/* Takt Labs site script: runs the scenes only while visible, scales tile thumbnails, handles the pause button and the audit form.
   Without scripting every scene shows its finished state. Under prefers-reduced-motion nothing moves. */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const live = new Set();
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => {
    es.forEach(e => {
      const el = e.target;
      if (e.isIntersecting) { if (!RM.matches && el.classList.contains('scene')) el.setAttribute('data-anim', ''); el.removeAttribute('data-paused'); }
      else el.setAttribute('data-paused', '');
    });
  }, { threshold: 0.12 }) : null;
  document.querySelectorAll('.swrap .scene, .belt').forEach(el => { if (io) io.observe(el); });
  RM.addEventListener && RM.addEventListener('change', () => { if (RM.matches) document.querySelectorAll('.scene[data-anim]').forEach(s => s.removeAttribute('data-anim')); });
  document.querySelectorAll('.pz').forEach(b => b.addEventListener('click', () => {
    const w = b.closest('[data-scene-wrap]'); if (!w) return;
    const on = w.toggleAttribute('data-userpause');
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
    b.textContent = on ? 'Play motion' : 'Pause motion';
  }));
  const fit = () => document.querySelectorAll('.thumb').forEach(t => { const s = Math.max(t.clientWidth / 1000, t.clientWidth < 600 ? 0.6 : 0); t.style.setProperty('--s', s.toFixed(4)); const sc = t.querySelector('.scene'); if (sc) t.style.setProperty('--ty', Math.max(0, (t.clientHeight - sc.offsetHeight * s) / 2).toFixed(1) + 'px'); });
  fit(); addEventListener('resize', fit);
  if ('ResizeObserver' in window) document.querySelectorAll('.thumb').forEach(t => new ResizeObserver(fit).observe(t));
  const f = document.getElementById('audit-form');
  if (f) {
    const msg = document.getElementById('audit-msg');
    f.addEventListener('submit', e => {
      e.preventDefault();
      msg.hidden = false;
      if (!f.checkValidity()) {
        const bad = f.querySelector(':invalid');
        msg.textContent = 'Fill in every field, with a working email, and try again.';
        if (bad) bad.focus();
        return;
      }
      msg.textContent = "This form isn't connected yet, so nothing was sent. Nothing you typed was stored.";
    });
  }
})();
"""


def rep(s, pairs, where=''):
    for a, b in pairs:
        if a not in s:
            print('  MISSING in', where, ':', a[:70])
            continue
        s = s.replace(a, b)
    return s


def rep_obj(o, pairs, where):
    if isinstance(o, str):
        return rep(o, pairs, where) if False else _silent(o, pairs)
    if isinstance(o, list):
        return [rep_obj(x, pairs, where) for x in o]
    if isinstance(o, tuple):
        return tuple(rep_obj(x, pairs, where) for x in o)
    if isinstance(o, dict):
        return {k: (v if k in ('spec', 'prev', 'next', 'slug') else rep_obj(v, pairs, where)) for k, v in o.items()}
    return o


def _silent(s, pairs):
    for a, b in pairs:
        s = s.replace(a, b)
    return s



STAMP = """/* Hallmark · shape: scene-per-proof · genre: modern-minimal · theme: brand (Takt brand book, locked) · redesign: full
 * paper: oklch(0.94 0.02 90) · accent: oklch(0.66 0.16 45) · display: Space Grotesk · body: Space Grotesk · hero: Settled · nav: edge · footer: mast · signature: a belt of repeating jobs with a hands-on dial
 * axes: warm/grotesk/copper · posture: settled · contrast: pass · fold: pass · v2.0.0 */
/* Hallmark · pre-emit critique: P4 H4 E4 S3 R4 V4 · weakest: S, scene palettes are local tints of the five brand colours rather than root tokens */
"""


def clean_css(css):
    keep = []
    for ln in css.split('\n'):
        if re.match(r'^\.(plate|dg|dfig|legend|cap|tblock|static-note|brk)\b', ln) or ln.startswith('@keyframes pulse'):
            continue
        keep.append(ln)
    css = '\n'.join(keep)
    css = re.sub(r'text-transform:uppercase;?', '', css)
    css = re.sub(r'letter-spacing:\.0\d+em;?', '', css)
    css = css.replace('html{scroll-padding-top:88px;', 'html{overflow-x:clip;scroll-padding-top:88px;')
    return css



def smart(html):
    """Typographic quotes in text nodes only (never in tags, scripts or styles)."""
    out = []
    parts = re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', html, flags=re.S)
    for p in parts:
        if p.startswith('<'):
            out.append(p)
            continue
        p = re.sub(r"(?<=[A-Za-z0-9])'(?=[A-Za-z])", "\u2019", p)
        p = re.sub(r"(?<=[a-z])'(?=\s|$|[.,;:!?)])", "\u2019", p)
        p = re.sub(r'"([^"<>]{1,80})"', "\u201c\\1\u201d", p)
        out.append(p)
    return ''.join(out)


def head(title, desc, search, prefix):
    h = B.head(title, desc, search, prefix)
    h = h.replace('family=JetBrains+Mono:wght@400;700&family=Space+Grotesk:wght@400;500;700', 'family=JetBrains+Mono:wght@500&family=Space+Grotesk:wght@400;500;600;700')
    h = h.replace('</head>', INLINE_JS_HEAD + '\n</head>')
    return h


def scene_html(slug, thumb=False):
    s = SCENES[slug]()
    if thumb:
        s = re.sub(r' role="img" aria-label="[^"]*"', '', s, count=1)
    return s


def dial_html(idx):
    return '<div class="dialc" role="img" aria-label="Review level: ' + DIAL[idx] + '">' + ''.join(
        f'<span class="{"on" if i == idx else ""}">{d}</span>' for i, d in enumerate(DIAL)) + '</div>'


def tile(t, prefix):
    slug = HREF2SLUG(t['href'])
    return (f'<a class="tile" href="{prefix}{t["href"]}"><div class="thumb" aria-hidden="true" style="background:{SB[slug]}">{scene_html(slug, True)}</div>'
            f'<div class="tb"><span class="ind">{t["industry"]}</span><h3>{t["title"]}</h3><p>{t["line"]}</p><span class="go">See how it works</span></div></a>')


def proof_page(p):
    v = V[p['slug']]
    prefix = '../'
    pp = rep_obj(p, v['rep'] + [('what stays human', 'how hands-on it is'), ('Daily drafts from the approved plan', 'Daily drafts from the weekly plan'), ('an agent would stall without an approved plan', 'an agent would stall without a plan to work from')], p['slug'])
    pp['slug'] = p['slug']
    steps = ''.join(f'<li><p>{s}</p></li>' for s in pp['steps'])
    stepin = ''.join(f'<li>{s}</li>' for s in v['stepin'])
    outs = ''.join(f'<div><span class="tag{" q" if q else ""}">{t}</span><p>{s}</p></div>' for t, s, q in pp['outcomes'])
    yours = ''.join(f'<article class="card"><h3>{h}</h3><p>{s}</p></article>' for h, s in pp['yours'])
    facts = ''.join(f'<div><dt>{k}</dt><dd>{x}</dd></div>' for k, x in pp['tblock'])
    extra = pp.get('extra', '')
    crumb = ('B2B software company' if p['slug']=='reporting-agents' else (f'<a href="reporting-agents.html">B2B software company</a> / {pp["group"]}' if p['slug'] in ('cash-forecast','finance-agents','marketing-agents','quote-builder','business-rules') else pp['group']))
    who = "The problem as the team described it, paraphrased." if p['slug'] in TEAM_SLUGS else "My words, written for this page."
    if v['steps'] == 'tl':
        probsec = f'''<section class="band" aria-labelledby="h-prob"><div class="wrap prob">
<div><h2 id="h-prob">The problem</h2><p class="bigq">{pp['problem']}</p><p class="para">{who}</p></div>
<div><h2>How it works</h2><ol class="tl">{steps}</ol></div></div></section>'''
    else:
        probsec = f'''<section class="band" aria-labelledby="h-prob"><div class="wrap">
<div class="prob"><div><h2 id="h-prob">The problem</h2></div><div><p class="bigq" style="margin-top:0">{pp['problem']}</p><p class="para">{who}</p></div></div>
<div class="stepsec" style="margin-top:clamp(36px,5vw,64px)"><h2>How it works</h2><ol class="sc">{steps}</ol></div></div></section>'''
    body = f'''<section class="ph {v['hero']}" aria-labelledby="h1"><div class="wrap">
<div class="top2"><div><p class="crumb"><a href="index.html">Proof</a> / {crumb}</p><h1 id="h1">{pp['h1']}</h1><p class="lede">{pp['dek']}</p></div>
<dl class="frow">{facts}</dl></div></div>
<div class="swrap" data-scene-wrap>{scene_html(p['slug'])}<button class="pz" type="button" aria-pressed="false">Pause motion</button></div></section>
{probsec}
{extra}
<section class="band dialsec" aria-labelledby="h-dial"><div class="wrap two">
<div><h2 id="h-dial">How hands-on is up to you</h2><p class="lede" style="font-size:18px">{v['note']}</p>{dial_html(v['dial'])}<p class="dialcap"><b>How it runs today:</b> {DIAL[v['dial']].lower()}. You can set yours anywhere on this dial.</p></div>
<div><h3>Where it checks in today</h3><ul class="ticks">{stepin}</ul></div>
</div></section>
<section class="band" aria-labelledby="h-out"><div class="wrap">
<h2 id="h-out">What changed</h2><p class="small" style="margin-top:10px;max-width:70ch">{pp['outnote']}</p><div class="out" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{outs}</div></div></section>
<section class="band" aria-labelledby="h-yours"><div class="wrap">
<h2 id="h-yours">What this could look like in your business</h2>
<p class="lede">Examples of the same pattern adapted to other owner-run businesses. These are ideas, not past clients.</p>
<div class="cards yrs">{yours}</div>
<nav class="pn" aria-label="More proof" style="margin-top:36px"><a href="{pp['prev'][0]}">Previous: {pp['prev'][1]}</a><a href="{pp['next'][0]}">Next: {pp['next'][1]}</a></nav>
</div></section>
{B.cta(prefix, 'Something like this in your business?', 'Start with a free workflow audit. We map where the hours go, then decide together whether a build like this is worth it.')}'''
    return head(pp['title'], pp['desc'], pp['search'], prefix) + B.header(prefix, 'proof') + body + B.footer(prefix)


def home(prefix, ctx):
    return f'''<section class="hhero topo" aria-labelledby="h1"><div class="wrap">
<h1 id="h1">Hand off the work that repeats.</h1>
<p class="lede">Takt Labs is AI consulting and implementation for small, owner-run businesses. I find the jobs that eat your week and build agents and tools that do them, as hands-on or hands-off as you like.</p>
<div class="acts"><a class="btn cta" href="{prefix}audit.html">Get a free workflow audit</a><a class="more" href="{prefix}proof/index.html">See what I've built</a></div>
<div data-scene-wrap style="position:relative">{home_belt()}<button class="pz" type="button" aria-pressed="false">Pause motion</button></div>
</div></section>

<section class="band" aria-labelledby="h-ways"><div class="wrap">
<h2 id="h-ways">Three ways to work together</h2>
<p class="lede">Start small. Most owners start with the audit and decide from there.</p>
<div class="ways">
<article class="way"><span class="n">Start here</span><h3>Workflow audit</h3><p>A free, short call to map where your hours go: leads, quotes, scheduling, reporting, content. You get a plain list of what AI could take on, and what it shouldn't.</p><a class="more" href="{prefix}audit.html">Request an audit</a></article>
<article class="way"><span class="n">Custom</span><h3>Build it for you</h3><p>Agent teams, automations and internal apps built around how your business already runs, with you choosing how hands-on it is from day one. Quoted after the audit.</p><a class="more" href="{prefix}services.html">See services</a></article>
<article class="way"><span class="n">Packaged</span><h3>Run it with you: the Takt app</h3><p>The repeatable version: quotes, lead follow-up and a knowledge assistant, set up for you for a flat monthly fee. In build now, with planning prices.</p><a class="more" href="{prefix}app.html">About the Takt app</a></article>
</div></div></section>

<section class="band" aria-labelledby="h-proof"><div class="wrap">
<h2 id="h-proof">Proof: things I've built and run</h2>
<p class="lede">Each one is something I built for my own businesses, a family business, or the company I work for. Every page shows the system working, how hands-on it is today, and an honest status.</p>
<div class="tiles feat" style="margin-top:32px">{''.join(ctx['tile'](TILES[k], prefix) for k in ['nomadio', 'fin', 'hub', 'quote', 'command', 'polk'])}</div>
<p style="margin-top:28px"><a class="more" href="{prefix}proof/index.html">All proof, grouped by type</a></p>
</div></section>

<section class="band" aria-labelledby="h-dial"><div class="wrap">
<h2 id="h-dial">You choose how hands-on it is</h2>
<p class="lede">Every build has a dial. Most people start on the left and move right as they learn what they trust. You can change it later.</p>
<div class="dial3">
<article><h3>Review each item</h3><p>Nothing goes out until you've looked at it. A good place to start, and the right answer for anything high-stakes.</p></article>
<article><h3>Spot-check</h3><p>It runs, and you look at a sample plus anything unusual. Good once the first weeks have gone well.</p></article>
<article><h3>Runs on its own</h3><p>For routine work you've learned to trust. It still keeps a log, and you can pull it back any time.</p></article>
</div></div></section>

<section class="band" aria-labelledby="h-how"><div class="wrap">
<h2 id="h-how">From first call to hand-off</h2>
<ol class="hsteps">
<li><h3>Audit</h3><p>A short call about how your week runs. We pick the one job that costs you the most time.</p></li>
<li><h3>Define it first</h3><p>We write down what "done" means and how hands-on you want to be, before anything is built.</p></li>
<li><h3>Build and test</h3><p>I build it and test it with you on real examples from your business, then fix what misses.</p></li>
<li><h3>Run and hand off</h3><p>It runs in the background with health checks, so nothing fails quietly. You learn how to pause, hold or change it.</p></li>
</ol></div></section>
{ctx['cta'](prefix)}'''


def build():
    _w = B.write
    B.write = lambda rel, text: _w(rel, smart(text) if rel.endswith('.html') else text)
    # copy tweaks onto shared data
    for k, line in TILE_LINES.items():
        TILES[k]['line'] = line
    new_groups = []
    for name, line, keys in GROUPS:
        new_groups.append((name, GROUP_LINES.get(name, line), keys))
    C.GROUPS[:] = new_groups
    css = B.CSS.replace('__LIGHT__', B.LIGHT).replace('__DARK__', B.DARK).replace('__DX__', B.DARK_EXTRA.replace('}', '}:root:not([data-theme=light]) ', 1))
    css = clean_css(css) + V3_CSS + ALL_CSS
    css = STAMP + css
    B.write('css/site.css', css)
    B.write('js/site.js', SITE_JS)
    B.write('assets/topo-standin_onlight.svg', B.topo('#1E3D34', .16, 7))
    B.write('assets/topo-standin_ondark.svg', B.topo('#F1ECDF', .12, 7))
    ctx = dict(diagram=B.diagram, tile=tile, cta=B.cta, TILES=TILES)
    for rel, page in PAGES.items():
        prefix = '../' * rel.count('/')
        if rel == 'index.html':
            body = home(prefix, ctx)
        else:
            body = page['body'](prefix, ctx)
            body = rep(body, PAGE_REP.get(rel, []), rel)
        meta = _silent(page['search'], [('approval-first pattern', 'hands-on dial'), ('animated diagram', 'animated belt'), ('mini diagrams', 'animated thumbnails'),
                                     ('monospace headings', 'friendly sans headings'), ('Survey-sheet styling with paper and deep pine colours.', 'Paper and deep pine colours with soft, rounded panels.'), ('Paper and deep pine survey-sheet look.', 'Paper and deep pine colours with soft panels.')])
        B.write(rel, head(page['title'], page['desc'], meta, prefix) + B.header(prefix, page['active']) + body + B.footer(prefix))
    for p in PROOFS:
        B.write('proof/' + p['slug'] + '.html', proof_page(p))
    print('built', len(PAGES) + len(PROOFS), 'pages')


if __name__ == '__main__':
    build()
