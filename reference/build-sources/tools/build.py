#!/usr/bin/env python3
"""Builds the Takt Labs site into ../site. Content lives in content.py."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import PAGES, PROOFS, TILES
from b2b import TEAM_SLUGS

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')

LIGHT = """--bg:#F1ECDF;--ink:#1E3D34;--muted:#1E3D34C9;--line:#1E3D3430;--panel:#E7E3D7;--raised:#F6F2E8;
--nf:#F1ECDF;--lit:#2F5D50;--litink:#F1ECDF;--edge:#1E3D3470;--pk:#1E3D34;--btn:#1E3D34;--btnink:#F1ECDF;
--topo:url(../assets/topo-standin_onlight.svg);color-scheme:light"""
DARK = """--bg:#1E3D34;--ink:#F1ECDF;--muted:#F1ECDFC9;--line:#F1ECDF30;--panel:#19342C;--raised:#244A3F;
--nf:#2F5D50;--lit:#F1ECDF;--litink:#1E3D34;--edge:#F1ECDF70;--pk:#F1ECDF;--btn:#F1ECDF;--btnink:#1E3D34;
--topo:url(../assets/topo-standin_ondark.svg);color-scheme:dark"""
DARK_EXTRA = ".lg-l{display:none!important}.lg-d{display:block!important}"

CSS = r"""/* VOICE a capable friend who has done this before: plain, steady, a little dry
   IDEA a survey sheet: title blocks, corner registration marks, contour lines, plates with figures
   PICTURE each proof page carries one large system plate: agents, tools and approval gates, with work moving through
   COLOUR Paper and Deep Pine grounds, Pine for lit parts, Copper only on the one main button per screen, Dune for hairlines
   TYPE JetBrains Mono for heads, labels and numbers; Space Grotesk for text
   LAYOUT title across the top, the plate full width beneath it; columns stack below 600px, plates re-lay vertically */
:root{__LIGHT__;--copper:#D9622B;--dune:#B58A4F;--deep:#1E3D34;--paper:#F1ECDF;--pine:#2F5D50;
--mono:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace;--sans:"Space Grotesk",system-ui,-apple-system,"Segoe UI",sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){__DARK__}:root:not([data-theme=light]) __DX__}
:root[data-theme=dark]{__DARK__}
:root[data-theme=dark] .lg-l{display:none!important}:root[data-theme=dark] .lg-d{display:block!important}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:88px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.625 var(--sans);overflow-x:clip;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
h1,h2,h3{font-family:var(--mono);font-weight:700;margin:0;text-wrap:balance}
h1{font-size:clamp(32px,5.4vw,52px);line-height:1.06;letter-spacing:-.02em}
h2{font-size:clamp(26px,3.6vw,36px);line-height:1.12;letter-spacing:-.01em}
h3{font-size:19px;line-height:1.3}
p{margin:0}
a{color:inherit;text-underline-offset:3px;text-decoration-thickness:1px}
a:hover{text-decoration-color:var(--dune)}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px;border-radius:2px}
.wrap{max-width:1180px;margin:0 auto}
.band{padding:clamp(44px,6vw,88px) max(5vw,16px)}
.band+.band{border-top:1px solid var(--line)}
.lede{font-size:18px;line-height:28px;color:var(--muted);max-width:62ch;margin-top:16px}
.label{font:700 12px/16px var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}
.small{font-size:14px;line-height:22px;color:var(--muted)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:10px 20px;border-radius:4px;font:700 16px/1.2 var(--mono);text-decoration:none;background:var(--btn);color:var(--btnink);border:1.5px solid var(--btn);cursor:pointer;text-align:center}
.btn:hover{filter:brightness(1.12)}
.btn.ghost{background:transparent;color:var(--ink);border-color:currentColor}
.btn.cta{background:var(--copper);border-color:var(--copper);color:#1E3D34;font-size:19px;min-height:56px;padding:12px 24px}
.btn.cta:focus-visible{outline-color:var(--ink)}
.acts{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;margin-top:28px}
.more{font:700 16px/1.3 var(--mono);text-decoration:none;border-bottom:1.5px solid var(--dune);padding:10px 0 2px}
.skip{position:absolute;left:-999px;top:8px;background:var(--btn);color:var(--btnink);padding:10px 14px;z-index:50}
.skip:focus{left:8px}

/* header */
.top{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
.top .in{max-width:1180px;margin:0 auto;display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:8px 20px;padding:10px max(5vw,16px)}
.brand{display:flex;align-items:center;min-height:44px}
.brand img{height:30px;width:auto}
.lg-d{display:none}
.nav{display:flex;gap:2px;justify-content:flex-end;flex-wrap:nowrap}
.nav a{font:400 15px/1 var(--mono);text-decoration:none;padding:15px 10px;white-space:nowrap;color:var(--muted)}
.nav a:hover{color:var(--ink);text-decoration:underline;text-decoration-color:var(--dune);text-underline-offset:6px}
.nav a[aria-current]{color:var(--ink);text-decoration:underline;text-decoration-color:var(--dune);text-decoration-thickness:2px;text-underline-offset:6px}
.top .btn{min-height:44px;padding:8px 16px;font-size:15px;white-space:nowrap}
@media(max-width:860px){.top .in{grid-template-columns:minmax(0,1fr) auto;padding-bottom:0}.nav{grid-column:1/-1;grid-row:2;justify-content:flex-start;overflow-x:auto;scrollbar-width:none;margin:0 -10px;border-top:1px solid var(--line)}.nav::-webkit-scrollbar{display:none}.nav a{padding:13px 10px}}
@media(max-width:380px){.brand img{height:26px}.top .btn{padding:8px 12px;font-size:14px}}

/* topo ground */
.topo{position:relative;isolation:isolate}
.topo::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--topo) right top/1200px auto no-repeat;opacity:.9;pointer-events:none}
@media(max-width:600px){.topo::before{background-size:760px auto}}

/* corner registration marks */
.brk{position:relative}
.brk::after{content:"";position:absolute;inset:-1px;pointer-events:none;
background:linear-gradient(var(--ink),var(--ink)) 0 0/14px 2px no-repeat,linear-gradient(var(--ink),var(--ink)) 0 0/2px 14px no-repeat,
linear-gradient(var(--ink),var(--ink)) 100% 0/14px 2px no-repeat,linear-gradient(var(--ink),var(--ink)) 100% 0/2px 14px no-repeat,
linear-gradient(var(--ink),var(--ink)) 0 100%/14px 2px no-repeat,linear-gradient(var(--ink),var(--ink)) 0 100%/2px 14px no-repeat,
linear-gradient(var(--ink),var(--ink)) 100% 100%/14px 2px no-repeat,linear-gradient(var(--ink),var(--ink)) 100% 100%/2px 14px no-repeat}

/* hero */
.hero{padding:clamp(40px,6vw,80px) max(5vw,16px) clamp(36px,5vw,64px)}
.hero .wrap>p.lede{font-size:clamp(18px,2vw,20px);line-height:1.5;max-width:60ch}
.crumb{font:400 14px/20px var(--mono);color:var(--muted);margin-bottom:18px}
.crumb a{color:var(--muted)}
.hero .plate{margin-top:clamp(28px,4vw,48px)}

/* diagram plate */
.plate{background:var(--panel);border:1px solid var(--line);padding:clamp(14px,2.4vw,28px)}
.plate-h{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px 20px;margin-bottom:14px}
.plate-h h2,.plate-h h3{font-size:17px;line-height:1.3}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;list-style:none;margin:0;padding:0;font-size:13px;color:var(--muted)}
.legend li{display:flex;align-items:center;gap:6px;white-space:nowrap}
.legend svg{width:22px;height:16px;flex:none}
.legend .s,.legend .s2{fill:var(--nf);stroke:var(--ink);stroke-width:1.4}
.legend .g{fill:none;stroke:var(--ink);stroke-width:1.4}
.dg{width:100%}
.dg svg{display:block;width:100%;height:auto;max-width:var(--vbw,100%);margin:0 auto;overflow:visible}
.dg[data-mode=h] svg{max-width:calc(var(--vbw) * 1.3)}
.dg[data-mode=v] svg{max-width:min(100%,470px)}
.cap{font:400 14px/20px var(--mono);margin-top:14px;min-height:40px;color:var(--ink);border-top:1px dashed var(--line);padding-top:12px}
.dg .e{fill:none;stroke:var(--edge);stroke-width:1.6;transition:stroke .4s}
.dg .e.done{stroke:var(--ink)}
.dg .e.b{stroke-dasharray:5 5}
.dg .ah{fill:var(--ink)}
.dg .s{fill:var(--nf);stroke:var(--ink);stroke-width:1.5;transition:fill .45s}
.dg .s2{fill:none;stroke:var(--ink);stroke-width:1}
.dg .k-tool .s{stroke-dasharray:5 3.5}
.dg .k-gate .s{stroke-width:2}
.dg .brk{fill:none;stroke:var(--ink);stroke-width:1.6}
.dg .l{font-family:var(--mono);font-weight:700;fill:var(--ink);transition:fill .45s}
.dg .sb{font-family:var(--sans);fill:var(--muted);transition:fill .45s}
.dg .g{fill:none;stroke:var(--ink);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;transition:stroke .45s}
.dg .gf{fill:var(--ink);stroke:none}
.dg .gk{display:none}
.dg .ok .gk{display:inline}.dg .ok .gp{display:none}
.dg .k-check.ok .gd{fill:var(--litink)}
.dg .on .s{fill:var(--lit)}
.dg .on .s2{stroke:var(--litink)}
.dg .on .l,.dg .on .sb{fill:var(--litink)}
.dg .on .g{stroke:var(--litink)}.dg .on .gf{fill:var(--litink)}
.dg .ring{fill:none;stroke:var(--dune);stroke-width:3;opacity:0}
.dg .wait .ring{animation:pulse 1.1s ease-in-out infinite}
.paused .dg .ring{animation-play-state:paused}
@keyframes pulse{0%,100%{opacity:.15}50%{opacity:1}}
.dg .pk{fill:var(--pk);stroke:var(--panel);stroke-width:2.5}
.mini .dg .pk{stroke-width:2}
.mini .dg .l{font-family:var(--sans)}
.mini .dg svg{max-width:none}
.static-note{display:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.static-note{display:inline}}

/* title block (survey sheet) */
.tblock{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--ink);margin-top:28px;background:var(--bg)}
.tblock div{padding:10px 14px;border-left:1px solid var(--line)}
.tblock div:first-child{border-left:0}
.tblock dt{font:700 12px/16px var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}
.tblock dd{margin:4px 0 0;font-size:15px;line-height:1.4}
@media(max-width:860px){.tblock{grid-template-columns:repeat(2,minmax(0,1fr))}.tblock div:nth-child(3){border-left:0}.tblock div:nth-child(n+3){border-top:1px solid var(--line)}}
@media(max-width:420px){.tblock{grid-template-columns:minmax(0,1fr)}.tblock div{border-left:0}.tblock div+div{border-top:1px solid var(--line)}}

/* sections */
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:start}
@media(max-width:760px){.two{grid-template-columns:minmax(0,1fr)}}
.quote{font:700 clamp(20px,2.6vw,26px)/1.35 var(--mono);margin-top:18px;padding-left:18px;border-left:3px solid var(--dune);max-width:40ch}
.para{font-size:13px;color:var(--muted);margin-top:10px;padding-left:21px}
.steps{list-style:none;margin:24px 0 0;padding:0;counter-reset:s}
.steps li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;padding:16px 0;border-top:1px solid var(--line)}
.steps li::before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:40px;height:40px;border:2px solid var(--ink);border-radius:50%;font:700 17px/1 var(--mono)}
.steps li p{max-width:64ch}
.ticks{list-style:none;margin:20px 0 0;padding:0}
.ticks li{position:relative;padding:10px 0 10px 30px;border-top:1px solid var(--line)}
.ticks li::before{content:"";position:absolute;left:4px;top:17px;width:12px;height:12px;border:2px solid var(--ink);transform:rotate(45deg)}
.out{display:grid;gap:12px;margin-top:20px}
.out div{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 14px;align-items:baseline;padding:14px 16px;background:var(--raised);border:1px solid var(--line)}
.tag{font:700 12px/16px var(--mono);text-transform:uppercase;letter-spacing:.06em;border:1px solid var(--ink);padding:3px 7px;white-space:nowrap}
.tag.q{border-style:dashed;color:var(--muted);border-color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:28px}
@media(max-width:900px){.cards{grid-template-columns:minmax(0,1fr)}}
.card{background:var(--raised);border:1px solid var(--line);padding:22px;display:flex;flex-direction:column;gap:10px}
.card h3{font-size:18px}
.card p{color:var(--muted)}
.team{columns:2 260px;column-gap:32px;margin:18px 0 0;padding:0;list-style:none}
.team li{break-inside:avoid;padding:8px 0;border-top:1px solid var(--line)}
.team b{font-family:var(--mono);font-size:15px}
.team span{display:block;font-size:14px;color:var(--muted)}
.pn{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;margin-top:8px}
.pn a{font:700 15px/1.4 var(--mono);text-decoration:none;padding:12px 0;border-bottom:1.5px solid var(--dune)}

/* proof tiles */
.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:28px}
@media(max-width:980px){.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.tiles{grid-template-columns:minmax(0,1fr)}}
.tile{display:flex;flex-direction:column;gap:10px;background:var(--raised);border:1px solid var(--line);padding:18px;text-decoration:none;color:inherit;transition:border-color .2s}
.tile:hover{border-color:var(--ink)}
.tile .mini{background:var(--panel);border:1px solid var(--line);padding:10px 8px}
@media(max-width:620px){.tile{padding:14px}.tile .mini{padding:8px 4px}.plate{padding:12px 10px}}
.tile .mini .cap{display:none}
.tile h3{font-size:18px}
.tile p{font-size:15px;line-height:1.5;color:var(--muted)}
.tile .ind{font:400 13px/18px var(--mono);color:var(--muted)}
.tile .go{margin-top:auto;font:700 14px/1.3 var(--mono)}
.group{margin-top:clamp(36px,5vw,56px)}
.group h2{font-size:clamp(22px,2.6vw,28px)}
.group>p{color:var(--muted);margin-top:6px;max-width:64ch}
.group .tiles{margin-top:18px}

/* three ways */
.ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:32px;border:1px solid var(--ink);background:var(--bg)}
.way{padding:24px;display:flex;flex-direction:column;gap:12px}
.way+.way{border-left:1px solid var(--line)}
.way .n{font:700 13px/1 var(--mono);color:var(--muted)}
.way p{color:var(--muted)}
.way .more{margin-top:auto;align-self:flex-start}
@media(max-width:860px){.ways{grid-template-columns:minmax(0,1fr)}.way+.way{border-left:0;border-top:1px solid var(--line)}}
.hsteps{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);counter-reset:s}
.hsteps li{padding:24px 20px 4px 0}
.hsteps li+li{padding-left:20px;border-left:1px solid var(--line)}
.hsteps.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.hsteps li::before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:42px;height:42px;border:2px solid var(--ink);border-radius:50%;font:700 18px/1 var(--mono);margin-bottom:16px}
.hsteps p{color:var(--muted);margin-top:8px}
@media(max-width:860px){.hsteps.three{grid-template-columns:minmax(0,1fr)}.hsteps.three li,.hsteps.three li+li{padding:20px 0;border-left:0;border-top:1px solid var(--line)}.hsteps.three li:first-child{border-top:0}.hsteps{grid-template-columns:repeat(2,minmax(0,1fr))}.hsteps li:nth-child(3){padding-left:0;border-left:0}.hsteps li:nth-child(n+3){border-top:1px solid var(--line)}}
@media(max-width:560px){.hsteps{grid-template-columns:minmax(0,1fr)}.hsteps li,.hsteps li+li{padding:20px 0;border-left:0}.hsteps li+li{border-top:1px solid var(--line)}}

/* services */
.svc{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(20px,4vw,56px);padding:clamp(28px,4vw,44px) 0;border-top:1px solid var(--line)}
.svc:first-of-type{border-top:1px solid var(--ink)}
.svc .meta{display:flex;flex-direction:column;gap:12px}
.svc .meta p{color:var(--muted)}
.svc .cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px}
.svc h4{font:700 12px/16px var(--mono);text-transform:uppercase;letter-spacing:.08em;margin:0 0 8px;color:var(--muted)}
.svc ul{margin:0;padding-left:18px}
.svc li{margin:5px 0}
.svc .yours{background:var(--raised);border:1px solid var(--line);padding:14px 16px}
.svc .see{font-size:14px;color:var(--muted)}
@media(max-width:860px){.svc{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.svc .cols{grid-template-columns:minmax(0,1fr)}}

/* app page (kept from the reviewed draft) */
.inbuild{background:var(--pine);color:var(--paper);font:400 13px/20px var(--mono);text-align:center;padding:8px 16px}
.grid4{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:16px;margin-top:32px}
.tool{background:var(--raised);border:1px solid var(--line);border-radius:4px;padding:22px;display:flex;flex-direction:column;gap:10px}
.tool.opt{border-style:dashed}
.tool .row{display:flex;justify-content:space-between;gap:8px;font:400 13px/18px var(--mono);color:var(--muted)}
.tool p{color:var(--muted)}
.tool .give{font-size:14px;line-height:22px;border-top:1px solid var(--line);padding-top:10px;margin-top:auto}
.tool .give b{display:block;font:700 12px/16px var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--ink);margin-bottom:4px}
.pq{list-style:none;margin:24px 0 0;padding:0;border-top:1px solid var(--line)}
.pq li{display:grid;grid-template-columns:56px minmax(0,1fr);gap:12px;align-items:baseline;padding:16px 0;border-bottom:1px solid var(--line)}
.pq .t{font:400 13px/18px var(--mono);color:var(--muted)}
.pq .q{font:700 clamp(18px,2.4vw,22px)/1.3 var(--mono)}
.plans{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:24px;max-width:860px}
.plan{border:1px solid var(--line);padding:24px;background:var(--raised)}
.plan.main{border:2px solid var(--ink)}
.price{font:700 clamp(40px,7vw,52px)/1 var(--mono);letter-spacing:-.02em;margin:14px 0 4px;white-space:nowrap}
.price small{font-size:16px;font-weight:400;letter-spacing:0;color:var(--muted)}
.plan ul{margin:14px 0 0;padding:0;list-style:none}
.plan li{padding:8px 0;border-top:1px solid var(--line)}
.extras{max-width:860px;margin-top:20px;border-top:1px solid var(--line)}
.extras div{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 16px;padding:14px 0;border-bottom:1px solid var(--line)}
.extras b{font:700 15px/1.4 var(--mono)}
.extras .p{font:700 15px/1.4 var(--mono);white-space:nowrap}
.extras .d{flex-basis:100%;color:var(--muted)}
.planning{display:inline-block;margin-top:18px;font:700 13px/18px var(--mono);border:1px dashed var(--ink);padding:8px 12px}
@media(max-width:640px){.plans{grid-template-columns:minmax(0,1fr)}}
.faq{max-width:820px;margin-top:28px;border-top:1px solid var(--line)}
details{border-bottom:1px solid var(--line)}
summary{list-style:none;cursor:pointer;min-height:56px;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 0;font:700 17px/1.35 var(--mono)}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-size:22px;flex:none}
details[open] summary::after{content:"\2212"}
details p{padding:0 0 18px;color:var(--muted);max-width:66ch}

/* CTA band (dark in both themes) */
.ctab{background:#1E3D34;color:#F1ECDF;--ink:#F1ECDF;--muted:#F1ECDFC9;--line:#F1ECDF30;--topo:url(../assets/topo-standin_ondark.svg)}
.ctab .wrap{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:24px 48px;align-items:end}
.ctab .acts{margin-top:0;justify-content:flex-end}
.ctab :focus-visible{outline-color:#F1ECDF}
@media(max-width:760px){.ctab .wrap{grid-template-columns:minmax(0,1fr)}.ctab .acts{justify-content:flex-start}}

/* audit form */
.form{display:grid;gap:18px;background:var(--raised);border:1px solid var(--line);padding:clamp(20px,4vw,32px)}
.form label{display:grid;gap:6px;font:700 14px/18px var(--mono)}
.form input,.form textarea,.form select{font:16px/1.5 var(--sans);color:#1E3D34;background:#FBF8F1;border:1.5px solid #1E3D3499;border-radius:4px;padding:11px 12px;min-height:48px;width:100%}
.form textarea{min-height:130px;resize:vertical}
.form .hint{font:400 13px/18px var(--mono);color:var(--muted)}
.form .btn.cta{justify-self:start}
.msg{font:700 15px/1.5 var(--mono);border:1.5px solid var(--ink);padding:12px 14px}
.msg[hidden]{display:none}
@media(max-width:560px){.form .btn.cta{justify-self:stretch}}

/* about */
.facts{list-style:none;margin:20px 0 0;padding:0;border-top:1px solid var(--ink)}
.facts li{display:grid;grid-template-columns:minmax(0,9em) minmax(0,1fr);gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.facts b{font:700 13px/22px var(--mono);text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
@media(max-width:480px){.facts li{grid-template-columns:minmax(0,1fr);gap:2px}}

/* footer */
.foot{background:#1E3D34;color:#F1ECDF;padding:48px max(5vw,16px) 36px;border-top:1px solid #F1ECDF30}
.foot .wrap{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:28px 48px}
.foot img{height:34px;width:auto}
.foot .tl{font:400 14px/22px var(--mono);color:#F1ECDFC9;margin-top:14px}
.foot nav{display:grid;grid-template-columns:repeat(2,auto);gap:2px 28px;align-content:start}
.foot nav a{font:400 15px/1 var(--mono);text-decoration:none;padding:12px 0;color:#F1ECDF}
.foot nav a:hover{text-decoration:underline;text-decoration-color:#B58A4F}
.foot .fine{grid-column:1/-1;border-top:1px solid #B58A4F99;padding-top:16px;font:400 13px/20px var(--mono);color:#F1ECDFC9;display:flex;flex-wrap:wrap;gap:4px 24px}
.foot :focus-visible{outline-color:#F1ECDF}
@media(max-width:600px){.foot .wrap{grid-template-columns:minmax(0,1fr)}}
"""

LEGEND_SVG = {
    'agent': '<svg viewBox="0 0 22 16" aria-hidden="true"><rect class="s" x="1" y="1" width="20" height="14" rx="4"/><circle cx="7" cy="8" r="2" fill="currentColor"/></svg>',
    'tool': '<svg viewBox="0 0 22 16" aria-hidden="true"><rect class="s" x="1" y="1" width="20" height="14" rx="4" stroke-dasharray="3 2"/></svg>',
    'check': '<svg viewBox="0 0 22 16" aria-hidden="true"><rect class="s" x="1" y="1" width="20" height="14" rx="2"/><path class="g" d="M8 4l4 4-4 4-4-4z"/></svg>',
    'gate': '<svg viewBox="0 0 22 16" aria-hidden="true"><path class="s" d="M5 1H17L21 5V11L17 15H5L1 11V5Z"/><path class="g" d="M9 5v6M13 5v6"/></svg>',
    'person': '<svg viewBox="0 0 22 16" aria-hidden="true"><rect class="s" x="1" y="1" width="20" height="14" rx="7"/></svg>',
    'out': '<svg viewBox="0 0 22 16" aria-hidden="true"><rect class="s" x="3" y="3" width="16" height="10" rx="1"/><path class="g" d="M1 5V1H5M17 1H21V5M21 11V15H17M5 15H1V11"/></svg>',
}
LEGEND_TXT = {'agent': 'AI agent', 'tool': 'Tool or data', 'check': 'Automatic check', 'gate': 'Human approval',
              'person': 'Person', 'out': 'Result'}


def hwidth(spec):
    cols = max(n['h'][0] for n in spec['nodes']) if all('h' in n for n in spec['nodes']) else len(spec['nodes']) - 1
    return round(36 + cols * 172 + 148)


def legend(spec):
    used = []
    for k in ['agent', 'check', 'tool', 'person', 'gate', 'out']:
        if any(n['k'] == k for n in spec['nodes']):
            used.append(k)
    return '<ul class="legend" aria-label="Legend">' + ''.join(
        f'<li>{LEGEND_SVG[k]}{LEGEND_TXT[k]}</li>' for k in used) + '</ul>'


def diagram(spec, title, mini=False, hlevel='h2'):
    spec = dict(spec)
    if not mini:
        spec['hw'] = hwidth(spec)
    js = json.dumps(spec, ensure_ascii=False).replace('</', '<\\/')
    if mini:
        return (f'<div class="dfig mini" aria-hidden="true"><div class="dg"></div><p class="cap"></p>'
                f'<script type="application/json">{js}</script></div>')
    return (f'<figure class="plate brk dfig" style="margin-inline:0">'
            f'<div class="plate-h"><{hlevel}>{title}</{hlevel}>{legend(spec)}</div>'
            f'<div class="dg"></div>'
            f'<figcaption class="cap" aria-live="off">{spec.get("say0", "")}</figcaption>'
            f'<script type="application/json">{js}</script></figure>')


def head(title, desc, search, prefix):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<link rel="icon" type="image/svg+xml" href="{prefix}assets/takt_favicon_v2.svg">
<link rel="icon" type="image/svg+xml" sizes="16x16" href="{prefix}assets/takt_favicon_16_v2.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


NAV = [('services.html', 'Services', 'services'), ('proof/index.html', 'Proof', 'proof'),
       ('app.html', 'Takt app', 'app'), ('about.html', 'About', 'about')]


def header(prefix, active):
    cur = ' aria-current="page"'
    links = ''.join(
        f'<a href="{prefix}{h}"{cur if a == active else ""}>{t}</a>' for h, t, a in NAV)
    return f'''<header class="top"><div class="in">
<a class="brand" href="{prefix}index.html" aria-label="Takt Labs home"><img class="lg-l" src="{prefix}assets/takt_logo_horizontal_onlight_v2.svg" width="145" height="30" alt="Takt Labs"><img class="lg-d" src="{prefix}assets/takt_logo_horizontal_ondark_v2.svg" width="145" height="30" alt="Takt Labs"></a>
<nav class="nav" aria-label="Main">{links}</nav>
<a class="btn" href="{prefix}audit.html">Free audit</a>
</div></header>
<main id="main">
'''


def footer(prefix):
    return f'''</main>
<footer class="foot"><div class="wrap">
<div><img src="{prefix}assets/takt_logo_horizontal_ondark_v2.svg" width="164" height="34" alt="Takt Labs"><p class="tl">Steady pace, higher ground.<br>AI consulting and implementation for small, owner-run businesses.</p></div>
<nav aria-label="Footer"><a href="{prefix}index.html">Home</a><a href="{prefix}services.html">Services</a><a href="{prefix}proof/index.html">Proof</a><a href="{prefix}app.html">Takt app</a><a href="{prefix}about.html">About</a><a href="{prefix}audit.html">Free audit</a></nav>
<p class="fine"><span>Contact: the audit form. It isn't connected yet.</span><span>Privacy and terms: in legal review.</span><span>Takt app prices are planning numbers, not final.</span></p>
</div></footer>
<script src="{prefix}js/site.js"></script>
</body>
</html>
'''


def cta(prefix, head_txt='Tell me what eats your week.',
        body='A free workflow audit: a short call to map the repetitive work in your business and see what is worth building. No sign-up, no obligation.'):
    return f'''<section class="band ctab topo" aria-labelledby="h-cta"><div class="wrap">
<div><h2 id="h-cta">{head_txt}</h2><p class="lede">{body}</p></div>
<div class="acts"><a class="btn cta" href="{prefix}audit.html">Get a free workflow audit</a></div>
</div></section>
'''


def tile(t, prefix):
    return (f'<a class="tile" href="{prefix}{t["href"]}">{diagram(t["mini"], "", mini=True)}'
            f'<span class="ind">{t["industry"]}</span><h3>{t["title"]}</h3><p>{t["line"]}</p>'
            f'<span class="go">See how it works</span></a>')


def proof_page(p):
    prefix = '../'
    steps = ''.join(f'<li><p>{s}</p></li>' for s in p['steps'])
    human = ''.join(f'<li>{s}</li>' for s in p['human'])
    outs = ''.join(f'<div><span class="tag{" q" if q else ""}">{t}</span><p>{s}</p></div>' for t, s, q in p['outcomes'])
    yours = ''.join(f'<article class="card"><h3>{h}</h3><p>{s}</p></article>' for h, s in p['yours'])
    tb = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p['tblock'])
    extra = p.get('extra', '')
    body = f'''<section class="hero topo" aria-labelledby="h1"><div class="wrap">
<p class="crumb"><a href="index.html">Proof</a> / {p['group']}</p>
<h1 id="h1">{p['h1']}</h1>
<p class="lede">{p['dek']}</p>
<dl class="tblock">{tb}</dl>
{diagram(p['spec'], 'What was built')}
</div></section>
<section class="band" aria-labelledby="h-prob"><div class="wrap two">
<div><h2 id="h-prob">The problem</h2><p class="quote">{p['problem']}</p><p class="para">{"The problem as the team described it, paraphrased." if p['slug'] in TEAM_SLUGS else "My words, written for this page."}</p></div>
<div><h2>How it works</h2><ol class="steps">{steps}</ol></div>
</div></section>
{extra}
<section class="band" aria-labelledby="h-human"><div class="wrap two">
<div><h2 id="h-human">What stays human</h2><ul class="ticks">{human}</ul></div>
<div><h2>What changed</h2><p class="small" style="margin-top:12px">{p['outnote']}</p><div class="out">{outs}</div></div>
</div></section>
<section class="band" aria-labelledby="h-yours"><div class="wrap">
<h2 id="h-yours">What this could look like in your business</h2>
<p class="lede">Examples of the same pattern adapted to other owner-run businesses. These are ideas, not past clients.</p>
<div class="cards">{yours}</div>
<nav class="pn" aria-label="More proof" style="margin-top:36px"><a href="{p['prev'][0]}">Previous: {p['prev'][1]}</a><a href="{p['next'][0]}">Next: {p['next'][1]}</a></nav>
</div></section>
{cta(prefix, 'Something like this in your business?', 'Start with a free workflow audit. We map where the hours go, then decide together whether a build like this is worth it.')}'''
    return head(p['title'], p['desc'], p['search'], prefix) + header(prefix, 'proof') + body + footer(prefix)


def topo(color, opacity, seed):
    rnd = random.Random(seed)
    W, H = 1200, 900
    centers = [(860, 260, 1.0), (1120, 700, .8), (420, 820, .7)]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" fill="none" stroke="{color}" stroke-opacity="{opacity}" stroke-width="1.2">']
    for cx, cy, sc in centers:
        ph = [rnd.uniform(0, 6.28) for _ in range(4)]
        for i in range(1, 15):
            r0 = 26 * i * sc
            pts = []
            for j in range(73):
                a = j / 72 * 2 * math.pi
                r = r0 * (1 + .16 * math.sin(2 * a + ph[0] + i * .07) + .09 * math.sin(3 * a + ph[1]) + .05 * math.sin(5 * a + ph[2] + i * .11))
                pts.append((cx + r * math.cos(a) * 1.25, cy + r * math.sin(a)))
            d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'
            out.append(f'<path d="{d}"/>')
    out.append('</svg>')
    return ''.join(out)


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text)


def main():
    css = CSS.replace('__LIGHT__', LIGHT).replace('__DARK__', DARK).replace('__DX__', DARK_EXTRA.replace('}', '}:root:not([data-theme=light]) ', 1))
    write('css/site.css', css)
    write('assets/topo-standin_onlight.svg', topo('#1E3D34', .16, 7))
    write('assets/topo-standin_ondark.svg', topo('#F1ECDF', .12, 7))
    ctx = dict(diagram=diagram, tile=tile, cta=cta, TILES=TILES)
    for rel, page in PAGES.items():
        prefix = '../' * rel.count('/')
        body = page['body'](prefix, ctx)
        write(rel, head(page['title'], page['desc'], page['search'], prefix) + header(prefix, page['active']) + body + footer(prefix))
    for p in PROOFS:
        write('proof/' + p['slug'] + '.html', proof_page(p))
    print('built', len(PAGES) + len(PROOFS), 'pages')


if __name__ == '__main__':
    main()
