#!/usr/bin/env python3
"""Darzi Khata ULTRA README assets: Duolingo clay skeuomorphism + tailor craft.
Run: python3 tools/generate_readme_assets.py  (writes docs/assets/**.svg)
All numbers verified from repo pack; visuals conceptual, not screenshots."""
import os, math
ROOT = os.path.join(os.path.dirname(__file__), "..")
GREEN="#58CC02"; DGREEN="#46A302"; SKY="#1CB0F6"; DSKY="#1899D6"; SUN="#FFC800"; DSUN="#E5A800"
CORAL="#FF4B4B"; DCORAL="#D33131"; PURPLE="#CE82FF"; DPURPLE="#A560E8"; TEAL="#14D4C4"
CREAM="#FFF6E9"; INK="#3C3C3C"; BROWN="#8B5E34"
FONT="ui-rounded,'SF Pro Rounded',system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif"
MONO="ui-monospace,'SF Mono',Consolas,monospace"

TH={
 "dark":dict(bg1="#0B201B",bg2="#131F24",panel="#17332C",card="#1C3A32",card2="#23463B",
   ink="#FFF6E9",mut="#B9D8CE",line="#2E5A4E",glow="#7CFC5A"),
 "light":dict(bg1="#FFF6E9",bg2="#E8F7D9",panel="#FFFFFF",card="#FFFFFF",card2="#FFF1D6",
   ink="#3C3C3C",mut="#6B7A6E",line="#E3D9C4",glow="#46A302"),
}
def esc(s): return s.replace("&","&amp;")
def svg(w,h,body,t,title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<linearGradient id="holo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TEAL}" stop-opacity=".55"/><stop offset=".5" stop-color="{PURPLE}" stop-opacity=".35"/><stop offset="1" stop-color="{SUN}" stop-opacity=".45"/></linearGradient>
<linearGradient id="title" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GREEN}"/><stop offset=".55" stop-color="{TEAL}"/><stop offset="1" stop-color="{SKY}"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C08A52"/><stop offset=".5" stop-color="#9A683A"/><stop offset="1" stop-color="#7A4E28"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#BDEBFF"/><stop offset=".55" stop-color="#6FC7E8"/><stop offset="1" stop-color="#2E8FB8"/></linearGradient>
<radialGradient id="bulbGlow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{SUN}" stop-opacity=".55"/><stop offset="1" stop-color="{SUN}" stop-opacity="0"/></radialGradient>
<linearGradient id="skinGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFD9AE"/><stop offset=".55" stop-color="#F2B880"/><stop offset="1" stop-color="#D98E56"/></linearGradient>
<linearGradient id="clothSheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".38"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".20"/></linearGradient>
<linearGradient id="evening" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2A5E"/><stop offset=".55" stop-color="#7A3B6E"/><stop offset="1" stop-color="#FF9A5A"/></linearGradient>
<radialGradient id="mesh1" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{TEAL}" stop-opacity=".20"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
<radialGradient id="mesh2" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".18"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
<radialGradient id="mesh3" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{SUN}" stop-opacity=".16"/><stop offset="1" stop-color="{SUN}" stop-opacity="0"/></radialGradient>
<linearGradient id="awning" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GREEN}"/><stop offset=".5" stop-color="#8BE84D"/><stop offset="1" stop-color="{DGREEN}"/></linearGradient>
<pattern id="weave" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.6" fill="{t['ink']}" opacity=".07"/><circle cx="10" cy="10" r="1.6" fill="{t['ink']}" opacity=".07"/></pattern>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#000" flood-opacity=".28"/></filter>
<filter id="glowf" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<style>
text{{font-family:{FONT}}}
.fade{{animation:fadeUp .9s ease-out both}} .d1{{animation-delay:.12s}} .d2{{animation-delay:.24s}} .d3{{animation-delay:.36s}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:none}}}}
.float{{animation:float 3.6s ease-in-out infinite}} .float2{{animation:float 4.4s ease-in-out infinite reverse}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-9px)}}}}
.flow{{stroke-dasharray:9 8;animation:dash 1.1s linear infinite}} @keyframes dash{{to{{stroke-dashoffset:-17}}}}
.tw{{animation:tw 2.4s ease-in-out infinite}} @keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
.bob{{animation:bob 2.2s ease-in-out infinite}} @keyframes bob{{0%,100%{{transform:translateY(0) rotate(-3deg)}}50%{{transform:translateY(-6px) rotate(4deg)}}}}
.blink{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
.spin{{transform-origin:center;transform-box:fill-box;animation:spin 14s linear infinite}} @keyframes spin{{to{{transform:rotate(360deg)}}}}
.press{{animation:press 2.8s ease-in-out infinite}} @keyframes press{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(4px)}}}}
.needle{{animation:needle .55s ease-in-out infinite}} @keyframes needle{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(7px)}}}}
.glowPulse{{animation:glowPulse 2.6s ease-in-out infinite}} @keyframes glowPulse{{0%,100%{{opacity:.45}}50%{{opacity:1}}}}
.pop{{transform-box:fill-box;transform-origin:20% 100%;animation:pop 3.2s ease-in-out infinite}} @keyframes pop{{0%,18%{{transform:scale(.6);opacity:0}}30%,82%{{transform:scale(1);opacity:1}}94%,100%{{transform:scale(.85);opacity:0}}}}
.eye{{transform-box:fill-box;transform-origin:center;animation:eyeBlink 4.6s ease-in-out infinite}} @keyframes eyeBlink{{0%,92%,100%{{transform:scaleY(1)}}95%{{transform:scaleY(.12)}}}}
.coinDrop{{animation:coinDrop 2.8s ease-in infinite}} @keyframes coinDrop{{0%{{transform:translateY(-26px);opacity:0}}25%{{opacity:1}}75%{{transform:translateY(30px);opacity:1}}100%{{transform:translateY(44px);opacity:0}}}}
.walk{{animation:walk 1.1s ease-in-out infinite}} @keyframes walk{{0%,100%{{transform:translateY(0) rotate(-1.6deg)}}50%{{transform:translateY(-7px) rotate(1.6deg)}}}}
.steam{{animation:steam 2.2s ease-out infinite}} @keyframes steam{{0%{{transform:translateY(4px);opacity:0}}40%{{opacity:.9}}100%{{transform:translateY(-12px);opacity:0}}}}
.sway{{transform-box:fill-box;transform-origin:50% 0;animation:sway 3.8s ease-in-out infinite}} @keyframes sway{{0%,100%{{transform:rotate(-2deg)}}50%{{transform:rotate(2deg)}}}}
.fan{{transform-box:fill-box;transform-origin:center;animation:spin 1.6s linear infinite}}
.neon{{animation:neon 2.8s ease-in-out infinite}} @keyframes neon{{0%,100%{{opacity:.35}}50%{{opacity:.95}}}}
.rick{{animation:rick 9s ease-in-out infinite}} @keyframes rick{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(46px)}}}}
.bird{{animation:bird 5s ease-in-out infinite}} @keyframes bird{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(26px,-10px)}}}}
.trail{{animation:trail 1.8s ease-in-out infinite}} @keyframes trail{{0%,100%{{opacity:.15;transform:translateY(3px)}}50%{{opacity:1;transform:translateY(-4px)}}}}
.packet{{animation:packet 3s ease-in-out infinite}} @keyframes packet{{0%{{transform:translate(0,0);opacity:0}}15%{{opacity:1}}85%{{opacity:1}}100%{{transform:translate(512px,-14px);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style></defs>
<rect width="{w}" height="{h}" rx="36" fill="url(#bg)"/><rect width="{w}" height="{h}" rx="36" fill="url(#weave)"/>
{body}</svg>'''

def T(x,y,s,size,fill,weight=800,anchor="start",mono=False,ls=None,op=None):
    a=f' text-anchor="{anchor}"' if anchor!="start" else ""
    l=f' letter-spacing="{ls}"' if ls else ""; o=f' opacity="{op}"' if op else ""
    f=f' font-family="{MONO}"' if mono else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{a}{l}{o}{f}>{esc(s)}</text>'
def clay(x,y,w,h,fill,edge,r=24,sw=0):
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y+7}" width="{w}" height="{h}" rx="{r}" fill="{edge}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'
            f'<rect x="{x+10}" y="{y+6}" width="{w-20}" height="{min(24,max(9,h*0.26))}" rx="{max(6,r-8)}" fill="#fff" opacity=".17"/></g>')
def card(t,x,y,w,h,r=26):
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y+7}" width="{w}" height="{h}" rx="{r}" fill="{t["line"]}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{t["card"]}"/>'
            f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="{r-8}" fill="none" stroke="{t["mut"]}" stroke-width="2" stroke-dasharray="7 7" opacity=".45"/></g>')
def chip(x,y,label,fill,edge,fg="#fff",size=17,w=None):
    w=w or (len(label)*size*0.68+34)
    return clay(x,y,w,40,fill,edge,20)+T(x+w/2,y+27,label,size,fg,900,"middle")
def badge_num(x,y,n,fill,edge):
    return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y+4}" r="24" fill="{edge}"/><circle cx="{x}" cy="{y}" r="24" fill="{fill}"/><ellipse cx="{x-10}" cy="{y-12}" rx="7" ry="4" fill="#fff" opacity=".45"/></g>'+T(x,y+8,str(n),22,"#fff",900,"middle")
def sparkles(pts,colors=(GREEN,SUN,SKY,PURPLE,TEAL)):
    return "".join(f'<circle class="tw" style="animation-delay:{i*0.35}s" cx="{x}" cy="{y}" r="{r}" fill="{colors[i%len(colors)]}"/>' for i,(x,y,r) in enumerate(pts))
def spool(x,y,c,s=1,label="thread"):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <ellipse cx="0" cy="38" rx="30" ry="6" fill="#000" opacity=".22"/>
    <rect x="-27" y="-36" width="54" height="13" rx="6" fill="#D9A05B"/><rect x="-27" y="23" width="54" height="13" rx="6" fill="#C78F45"/>
    <rect x="-27" y="-36" width="54" height="5" rx="2.5" fill="#F0C078"/>
    <rect x="-20" y="-25" width="40" height="50" rx="8" fill="{c}"/>
    <rect x="-20" y="-25" width="12" height="50" rx="6" fill="#fff" opacity=".22"/>
    <path d="M-20 -16 H20 M-20 -7 H20 M-20 12 H20 M-20 20 H20" stroke="#000" stroke-opacity=".20" stroke-width="3"/>
    <rect x="-20" y="-3" width="40" height="13" fill="#FFF6E9"/>
    {T(0,7,label,8.5,INK,900,"middle")}
    <path d="M20 14 q34 8 30 32" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/></g>'''
def button4(x,y,c,r=17):
    holes="".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="3.2" fill="#000" opacity=".35"/>' for dx,dy in [(-6,-6),(6,-6),(-6,6),(6,6)])
    return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y+4}" r="{r}" fill="#000" opacity=".25"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r-5}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2.5"/>{holes}</g>'
def scissors(x,y,s=1,rot=0):
    return f'''<g transform="translate({x},{y}) rotate({rot}) scale({s})" class="bob">
    <path d="M0 0 L44 -34 M0 0 L46 30" stroke="#C7D2DC" stroke-width="7" stroke-linecap="round"/>
    <circle cx="-14" cy="-16" r="13" fill="none" stroke="{CORAL}" stroke-width="7"/>
    <circle cx="-13" cy="18" r="13" fill="none" stroke="{CORAL}" stroke-width="7"/>
    <circle cx="2" cy="0" r="5" fill="{SUN}"/></g>'''
def fabric(x,y,w,h,c):
    return f'''<g filter="url(#sh)"><rect x="{x}" y="{y+6}" width="{w}" height="{h}" rx="14" fill="#000" opacity=".22"/>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{c}"/>
    <rect x="{x}" y="{y}" width="{w*0.34:.0f}" height="{h}" rx="14" fill="#fff" opacity=".20"/>
    <rect x="{x+w*0.72:.0f}" y="{y}" width="{w*0.28:.0f}" height="{h}" rx="14" fill="#000" opacity=".16"/>
    <path d="M{x+14} {y+14} V{y+h-8} M{x+w-14} {y+14} V{y+h-8}" stroke="#fff" stroke-opacity=".4" stroke-width="3" stroke-dasharray="6 6"/>
    <ellipse cx="{x+w/2}" cy="{y+9}" rx="{w/2-4}" ry="10" fill="{c}"/>
    <ellipse cx="{x+w/2}" cy="{y+9}" rx="{w/2-12}" ry="7" fill="#fff" opacity=".45"/>
    <ellipse cx="{x+w/2}" cy="{y+9}" rx="{w/4:.0f}" ry="3.6" fill="#000" opacity=".22"/>
    <path d="M{x+8} {y+h-16} q{w/2-8:.0f} 10 {w-16} 0" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="3"/></g>'''
def mini_kurta(x,y,c,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <path d="M0 -34 q3-10 12-10" fill="none" stroke="#C7D2DC" stroke-width="4" stroke-linecap="round"/>
    <path d="M-34 -18 L0 -32 L34 -18 L46 14 L30 20 L26 2 V64 q0 8-8 8 h-36 q-8 0-8-8 V2 L-30 20 L-46 14Z" fill="{c}"/>
    <path d="M-34 -18 L0 -32 L34 -18 L38 -6 L0 -20 L-38 -6Z" fill="#fff" opacity=".25"/>
    <path d="M0 -24 V66" stroke="#000" stroke-opacity=".22" stroke-width="3.5"/>
    <circle cx="0" cy="-8" r="3.6" fill="{SUN}"/><circle cx="0" cy="8" r="3.6" fill="{SUN}"/><circle cx="0" cy="24" r="3.6" fill="{SUN}"/>
    <rect x="-16" y="38" width="32" height="20" rx="5" fill="#000" opacity=".14"/>
    <path d="M-24 62 h48" stroke="#fff" stroke-opacity=".55" stroke-width="3" stroke-dasharray="6 5"/></g>'''
def bulb(x,y):
    return f'''<g><path d="M{x} {y} V{y+44}" stroke="#8AA79B" stroke-width="4"/>
    <circle class="glowPulse" cx="{x}" cy="{y+72}" r="46" fill="url(#bulbGlow)"/>
    <circle cx="{x}" cy="{y+72}" r="34" fill="{SUN}" opacity=".20"/>
    <circle cx="{x}" cy="{y+72}" r="19" fill="#FFE58A" filter="url(#glowf)"/>
    <rect x="{x-9}" y="{y+40}" width="18" height="16" rx="4" fill="#5B6B63"/>
    <path d="M{x-7} {y+78} q7-12 14 0" fill="none" stroke="{DSUN}" stroke-width="3.5"/></g>'''
def machine(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <ellipse cx="4" cy="66" rx="92" ry="10" fill="#000" opacity=".22"/>
    <rect x="-84" y="48" width="182" height="15" rx="7" fill="{BROWN}"/>
    <rect x="-84" y="48" width="182" height="5" rx="2.5" fill="#C08A52"/>
    <path d="M-64 48 V-8 q0-27 29-27 h64 q25 0 25 23 v20 h-36 v-15 h-50 v55 z" fill="{SKY}"/>
    <path d="M-64 48 V-8 q0-27 29-27 h64 q25 0 25 23 v7 h-118z" fill="#fff" opacity=".22"/>
    <rect x="-64" y="18" width="14" height="30" fill="#000" opacity=".14"/>
    <circle cx="-18" cy="-16" r="8" fill="{SUN}"/><circle cx="-18" cy="-16" r="3.4" fill="{DSUN}"/>
    <path d="M-28 -35 V-50" stroke="#C7D2DC" stroke-width="4" stroke-linecap="round"/>
    <rect x="-38" y="-64" width="20" height="17" rx="4" fill="{CORAL}"/><path d="M-38 -58 h20 M-38 -52 h20" stroke="#000" stroke-opacity=".2" stroke-width="2.5"/>
    <path d="M-18 -56 q40-6 54 26 q4 26 8 46" fill="none" stroke="{CORAL}" stroke-width="2.8"/>
    <g class="needle"><rect x="36" y="6" width="13" height="34" rx="4" fill="#334155"/>
    <rect x="39" y="34" width="7" height="12" fill="#94A3B8"/>
    <path d="M42.5 46 v10" stroke="#E5E7EB" stroke-width="3.4" stroke-linecap="round"/></g>
    <path d="M34 52 h18" stroke="#64748B" stroke-width="5" stroke-linecap="round"/>
    <g class="spin"><circle cx="74" cy="-4" r="18" fill="none" stroke="{SUN}" stroke-width="8"/>
    <path d="M74 -20 V12 M58 -4 H90 M63 -15 L85 7 M85 -15 L63 7" stroke="{DSUN}" stroke-width="4"/></g>
    <circle cx="74" cy="-4" r="5" fill="{DSUN}"/>
    <path d="M-60 36 h104 l8 12 h-120z" fill="{CREAM}"/>
    <path d="M-54 42 h96" stroke="{CORAL}" stroke-width="3" stroke-dasharray="7 6"/>
    <rect x="-16" y="40" width="52" height="7" rx="3" fill="#CBD5E1"/></g>'''
def character(x,y,s=1,kurta=GREEN,edge=DGREEN,skin="#F2B880"):
    """Friendly tailor mascot: topi cap, beard, kurta, draped measuring tape, scissors."""
    # measuring-tape strips hanging from neck, with ticks + numbers
    tape=""
    for side,nums in [(-1,["10","20","30"]),(1,["40","50","60"])]:
        x0=side*13; x1=side*33
        rx=-36 if side<0 else 16
        tape+=f'<rect x="{rx}" y="-28" width="20" height="148" rx="8" fill="{SUN}"/>'
        tape+=f'<rect x="{rx}" y="-28" width="20" height="148" rx="8" fill="none" stroke="{DSUN}" stroke-width="2.6"/>'
        for j in range(9):
            yy=-12+j*14; ln=11 if j%3==0 else 6
            tape+=f'<path d="M{side*30} {yy} h{-side*ln}" stroke="{INK}" stroke-width="2.4" opacity=".75"/>'
        for j,n in enumerate(nums):
            tape+=T(side*22,8+j*42,n,10.5,INK,900,"middle",mono=True)
    tape+=f'<path d="M-33 -28 q33 26 66 0 l-4 14 q-29 20-58 0z" fill="{SUN}"/><path d="M-30 -24 q30 22 60 0" fill="none" stroke="{DSUN}" stroke-width="3"/>'
    return f'''<g transform="translate({x},{y}) scale({s})">
    <ellipse cx="0" cy="198" rx="78" ry="15" fill="#000" opacity=".25"/>
    <rect x="-42" y="112" width="34" height="68" rx="13" fill="#31556E"/><rect x="9" y="112" width="34" height="68" rx="13" fill="#28465C"/>
    <rect x="-42" y="160" width="34" height="13" fill="#E8F1F5"/><rect x="9" y="160" width="34" height="13" fill="#E8F1F5"/>
    <path d="M-50 178 h46 q12 0 12 12 h-62 q-7-12 4-12z" fill="#3C3C3C"/><path d="M4 178 h46 q12 0 12 12 H-2 q-7-12 6-12z" fill="#3C3C3C"/>
    <rect x="-52" y="188" width="56" height="7" rx="3.5" fill="#fff"/><rect x="2" y="188" width="58" height="7" rx="3.5" fill="#fff"/>
    <path d="M-58 6 q0-25 27-29 h62 q27 4 27 29 l8 114 q1 17-17 17 h-98 q-18 0-17-17z" fill="{kurta}"/>
    <path d="M-58 6 q0-25 27-29 h62 q27 4 27 29 l8 114 q1 17-17 17 h-98 q-18 0-17-17z" fill="url(#weave)"/>
    <path d="M-58 6 q0-25 27-29 h62 q27 4 27 29 l2 24 h-120z" fill="#fff" opacity=".20"/>
    <path d="M40 20 q14 60 12 112" fill="none" stroke="#000" stroke-opacity=".14" stroke-width="10"/>
    <path d="M-50 104 v30 M52 104 v30" stroke="{edge}" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M-14 -22 h28 v62 h-28z" fill="{edge}" opacity=".38"/>
    <circle cx="0" cy="-8" r="4.6" fill="{CREAM}"/><circle cx="0" cy="12" r="4.6" fill="{CREAM}"/><circle cx="0" cy="32" r="4.6" fill="{CREAM}"/>
    <path d="M0 44 V132" stroke="{edge}" stroke-width="4"/>
    <rect x="-48" y="86" width="34" height="34" rx="9" fill="{edge}" opacity=".5"/>
    <path d="M-48 96 h34" stroke="{CREAM}" stroke-width="3" stroke-dasharray="6 5" opacity=".7"/>
    <path d="M-56 0 q-36 30-32 80 q2 19 21 17 q17-2 19-23 l6-52z" fill="{kurta}"/>
    <path d="M56 0 q42 15 54 52 q7 19-10 25 q-16 6-25-12 l-21-43z" fill="{kurta}"/>
    <rect x="-88" y="72" width="26" height="15" rx="7" transform="rotate(14 -75 80)" fill="{edge}"/>
    <rect x="76" y="48" width="26" height="15" rx="7" transform="rotate(38 89 55)" fill="{edge}"/>
    <circle cx="-72" cy="100" r="17" fill="{skin}"/><circle cx="97" cy="72" r="17" fill="{skin}"/>
    <path d="M-84 94 q10 8 22 2" stroke="#D98E56" stroke-width="3.4" fill="none" stroke-linecap="round"/>
    {tape}
    <circle cx="-47" cy="-68" r="11" fill="{skin}"/><circle cx="47" cy="-68" r="11" fill="{skin}"/>
    <circle cx="-47" cy="-68" r="5" fill="#D98E56"/><circle cx="47" cy="-68" r="5" fill="#D98E56"/>
    <circle cx="0" cy="-70" r="47" fill="{skin}"/>
    <path d="M-40 -44 q6 26 40 27 q34-1 40-27 q-14 10-40 10 q-26 0-40-10z" fill="#4A3220"/>
    <path d="M-47 -82 q4-42 47-42 q43 0 47 42 q-47-13-94 0z" fill="#28465C"/>
    <path d="M-47 -82 q47-13 94 0 l-2 11 q-45-12-90 0z" fill="#1B3547"/>
    <path d="M-36 -84 l10 8 M-12 -88 l10 8 M12 -88 l10 8" stroke="{SKY}" stroke-width="3" opacity=".8"/>
    <path d="M0 -124 v34 M-26 -116 q8 16 10 30 M26 -116 q-8 16-10 30" stroke="#1B3547" stroke-width="3.4" fill="none" opacity=".65"/>
    <circle cx="0" cy="-123" r="6" fill="{SUN}"/><circle cx="0" cy="-123" r="2.4" fill="{DSUN}"/>
    <path d="M-44 -96 q44-24 88 0" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="5"/>
    <g class="eye"><ellipse cx="-17" cy="-70" rx="8.6" ry="10" fill="#fff"/><circle cx="-16" cy="-69" r="5" fill="#263238"/><circle cx="-14" cy="-72" r="1.9" fill="#fff"/></g>
    <g class="eye"><ellipse cx="17" cy="-70" rx="8.6" ry="10" fill="#fff"/><circle cx="18" cy="-69" r="5" fill="#263238"/><circle cx="20" cy="-72" r="1.9" fill="#fff"/></g>
    <path d="M-29 -86 q11-7 22-1 M7 -87 q11-6 22 1" stroke="#4A3220" stroke-width="5.5" fill="none" stroke-linecap="round"/>
    <path d="M1 -66 q6 9-2 14" stroke="#D98E56" stroke-width="4" fill="none" stroke-linecap="round"/>
    <ellipse cx="-31" cy="-54" rx="10" ry="6" fill="{CORAL}" opacity=".42"/><ellipse cx="31" cy="-54" rx="10" ry="6" fill="{CORAL}" opacity=".42"/>
    <path d="M-22 -44 q11-8 22-1 q11-7 22 1 q-8 9-22 6 q-14 3-22-6z" fill="#4A3220"/>
    <path d="M-15 -34 q15 13 30 0 q-3 12-15 12 q-12 0-15-12z" fill="#7A3B2E"/>
    <path d="M-12 -33 q12 8 24 0 l-2 6 h-20z" fill="#fff"/>
    <path d="M-56 -6 q-6 70 2 132" fill="none" stroke="#D9FFB0" stroke-width="5" opacity=".55" stroke-linecap="round"/>
    <path d="M-40 -96 q-12 30-6 58" fill="none" stroke="#FFE3C2" stroke-width="5" opacity=".7" stroke-linecap="round"/>
    <ellipse cx="-18" cy="-88" rx="20" ry="12" fill="#fff" opacity=".20" transform="rotate(-18 -18 -88)"/>
    {scissors(116,56,0.88,18)}
    <circle cx="100" cy="66" r="13" fill="{skin}"/>
    <path d="M90 58 q12-4 20 4 M90 70 q12 5 20-1" stroke="#D98E56" stroke-width="3.6" fill="none" stroke-linecap="round"/>
    </g>'''
def customer(x,y,s=1):
    """Grahak: younger, purple kurta, hair, holding folded fabric, big smile."""
    return f'''<g transform="translate({x},{y}) scale({s})">
    <ellipse cx="0" cy="198" rx="72" ry="14" fill="#000" opacity=".25"/>
    <rect x="-40" y="112" width="33" height="66" rx="13" fill="#E8F1F5"/><rect x="8" y="112" width="33" height="66" rx="13" fill="#DCE9F0"/>
    <rect x="-40" y="158" width="33" height="12" fill="{PURPLE}"/><rect x="8" y="158" width="33" height="12" fill="{PURPLE}"/>
    <path d="M-48 176 h44 q12 0 12 12 h-60 q-7-12 4-12z" fill="#5B3A8E"/><path d="M4 176 h44 q12 0 12 12 H-2 q-7-12 6-12z" fill="#5B3A8E"/>
    <rect x="-50" y="186" width="54" height="7" rx="3.5" fill="#fff"/><rect x="2" y="186" width="56" height="7" rx="3.5" fill="#fff"/>
    <path d="M-56 8 q0-26 28-30 h56 q28 4 28 30 l7 110 q1 17-17 17 h-92 q-18 0-17-17z" fill="{PURPLE}"/>
    <path d="M-56 8 q0-26 28-30 h56 q28 4 28 30 l7 110 q1 17-17 17 h-92 q-18 0-17-17z" fill="url(#weave)"/>
    <path d="M-56 8 q0-26 28-30 h56 q28 4 28 30 l2 22 h-116z" fill="#fff" opacity=".22"/>
    <path d="M38 22 q12 56 10 104" fill="none" stroke="#000" stroke-opacity=".14" stroke-width="9"/>
    <path d="M-12 -22 h24 v56 h-24z" fill="{DPURPLE}" opacity=".45"/>
    <circle cx="0" cy="-8" r="4.4" fill="{CREAM}"/><circle cx="0" cy="12" r="4.4" fill="{CREAM}"/><circle cx="0" cy="32" r="4.4" fill="{CREAM}"/>
    <path d="M0 44 V128" stroke="{DPURPLE}" stroke-width="4"/>
    <path d="M-48 100 v28 M50 100 v28" stroke="{DPURPLE}" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M-54 2 q-34 26-36 66 q-1 18 17 18 q17 0 21-19 l6-44z" fill="{PURPLE}"/>
    <path d="M54 2 q36 20 42 54 q4 18-13 22 q-16 4-24-13 l-14-41z" fill="{PURPLE}"/>
    <circle cx="-70" cy="92" r="16" fill="#E8A06A"/>
    <!-- folded fabric bundle held in front -->
    <g filter="url(#sh)"><rect x="-6" y="66" width="86" height="58" rx="13" fill="{SKY}"/>
    <rect x="-6" y="66" width="86" height="16" rx="8" fill="#fff" opacity=".30"/>
    <path d="M-6 92 h86 M-6 108 h86" stroke="{DSKY}" stroke-width="4"/>
    <path d="M10 66 v58 M64 66 v58" stroke="#fff" stroke-opacity=".45" stroke-width="3.4" stroke-dasharray="6 6"/></g>
    <circle cx="82" cy="84" r="15" fill="#E8A06A"/>
    <path d="M70 76 q12-5 22 3 M70 90 q12 6 22-1" stroke="#C47A42" stroke-width="3.4" fill="none" stroke-linecap="round"/>
    <circle cx="-45" cy="-66" r="11" fill="#E8A06A"/><circle cx="45" cy="-66" r="11" fill="#E8A06A"/>
    <circle cx="0" cy="-68" r="46" fill="#E8A06A"/>
    <path d="M-46 -78 q-4-46 46-48 q50 2 46 48 q-10-26-30-30 q6 10 2 16 q-16-18-40-14 q-18 3-24 28z" fill="#2B2118"/>
    <path d="M-34 -104 q30-16 62-4" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="5" stroke-linecap="round"/>
    <g class="eye"><ellipse cx="-16" cy="-68" rx="8.6" ry="10.4" fill="#fff"/><circle cx="-15" cy="-67" r="5" fill="#263238"/><circle cx="-13" cy="-70" r="1.9" fill="#fff"/></g>
    <g class="eye"><ellipse cx="17" cy="-68" rx="8.6" ry="10.4" fill="#fff"/><circle cx="18" cy="-67" r="5" fill="#263238"/><circle cx="20" cy="-70" r="1.9" fill="#fff"/></g>
    <path d="M-28 -85 q11-7 21-1 M7 -86 q11-6 21 1" stroke="#2B2118" stroke-width="5.5" fill="none" stroke-linecap="round"/>
    <path d="M1 -64 q6 9-2 14" stroke="#C47A42" stroke-width="4" fill="none" stroke-linecap="round"/>
    <ellipse cx="-30" cy="-50" rx="10.5" ry="6.5" fill="{CORAL}" opacity=".5"/><ellipse cx="31" cy="-50" rx="10.5" ry="6.5" fill="{CORAL}" opacity=".5"/>
    <path d="M-17 -38 q17 17 34 0 q-3 15-17 15 q-14 0-17-15z" fill="#7A3B2E"/>
    <path d="M-14 -37 q14 10 28 0 l-2.4 7 h-23z" fill="#fff"/>
    <path d="M-54 -4 q-6 66 2 126" fill="none" stroke="#F3D9FF" stroke-width="5" opacity=".6" stroke-linecap="round"/>
    <ellipse cx="-17" cy="-86" rx="19" ry="11" fill="#fff" opacity=".20" transform="rotate(-18 -17 -86)"/>
    </g>'''
def clock(x,y,r=34):
    return f'''<g filter="url(#sh)"><circle cx="{x}" cy="{y+4}" r="{r}" fill="#000" opacity=".22"/>
    <circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}"/><circle cx="{x}" cy="{y}" r="{r-6}" fill="none" stroke="{BROWN}" stroke-width="5"/>
    {''.join(f'<path d="M{x+(r-13)*math.sin(math.radians(a)):.1f} {y-(r-13)*math.cos(math.radians(a)):.1f} L{x+(r-18)*math.sin(math.radians(a)):.1f} {y-(r-18)*math.cos(math.radians(a)):.1f}" stroke="{INK}" stroke-width="3"/>' for a in range(0,360,30))}
    <path d="M{x} {y} L{x-4} {y-r+16} M{x} {y} L{x+r-17} {y+7}" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>
    <circle cx="{x}" cy="{y}" r="4.5" fill="{CORAL}"/></g>'''
def price_board(x,y,w=150):
    rows=[("silai","Rs demo"),("naap","free*"),("urgent","Rs demo")]
    s=clay(x,y,w,108,"#17332C","#0B201B",16)+T(x+w/2,y+30,"RATE LIST",15,SUN,900,"middle",ls="1.5")
    for i,(a,b) in enumerate(rows):
        s+=T(x+16,y+56+i*20,a,13.5,"#E9FFD9",800)+T(x+w-16,y+56+i*20,b,13.5,"#fff",800,"end")
    return s
def window_awning(x,y,w=210,h=150):
    stripes="".join(f'<path d="M{x+i*(w/6):.0f} {y} h{w/6:.0f} l6 34 h-{w/6+6:.0f}z" fill="{GREEN if i%2==0 else CREAM}"/>' for i in range(6))
    return f'''<g filter="url(#sh)"><rect x="{x}" y="{y+30}" width="{w}" height="{h}" rx="14" fill="url(#glass)"/>
    <path d="M{x+14} {y+h+16} L{x+w*0.42:.0f} {y+44} h34 L{x+58} {y+h+16}z" fill="#fff" opacity=".35"/>
    <rect x="{x}" y="{y+30}" width="{w}" height="{h}" rx="14" fill="none" stroke="{BROWN}" stroke-width="8"/>
    <path d="M{x+w/2} {y+30} V{y+h+30} M{x} {y+30+h/2} H{x+w}" stroke="{BROWN}" stroke-width="6"/>
    {stripes}<path d="M{x-4} {y+34} h{w+8}" stroke="{DGREEN}" stroke-width="5" stroke-linecap="round"/></g>'''
def plant(x,y,s=1):
    leaves="".join(f'<path d="M0 0 q{dx} {-34-abs(dx)} {dx*1.7:.0f} {-58+abs(dx)//2}" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linecap="round"/>' for dx in (-26,-13,0,13,26))
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="52" rx="34" ry="7" fill="#000" opacity=".2"/>{leaves}<path d="M-26 6 h52 l-7 44 h-38z" fill="#C65D3B"/><rect x="-29" y="-2" width="58" height="14" rx="6" fill="#E07B52"/></g>'
def counter(x,y,w=560):
    """Shop counter front with khata book, coins, receipt printer on top."""
    s=f'''<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="104" rx="16" fill="url(#wood)"/>
    <rect x="{x-12}" y="{y-16}" width="{w+24}" height="26" rx="12" fill="#D9A05B"/>
    <rect x="{x-12}" y="{y-16}" width="{w+24}" height="8" rx="4" fill="#F0C078"/>
    {''.join(f'<rect x="{x+26+i*(w-52)//5}" y="{y+24}" width="{(w-52)//5-20}" height="62" rx="10" fill="#000" opacity=".16"/>' for i in range(5))}
    <path d="M{x+10} {y+16} h{w-20}" stroke="#5E3D1E" stroke-width="3" stroke-dasharray="8 7" opacity=".6"/>
    {''.join(f'<path d="M{x+20} {y+36+i*22} q{(w-40)/4:.0f} {-7+i*3} {(w-40)/2:.0f} 0 q{(w-40)/4:.0f} {7-i*3} {(w-40)/2:.0f} 0" fill="none" stroke="#5E3D1E" stroke-width="2.6" opacity=".30"/>' for i in range(3))}</g>'''
    # khata book open on counter
    bx=x+54
    s+=f'''<g filter="url(#sh)"><path d="M{bx} {y-14} q40-16 80 0 v-34 q-40-14-80 0z" fill="#FFFDF4"/>
    <path d="M{bx+80} {y-14} q40-16 80 0 v-34 q-40-14-80 0z" fill="#FFF6E9"/>
    <path d="M{bx+80} {y-48} v34" stroke="#D8C7A8" stroke-width="3.4"/>
    <path d="M{bx+14} {y-36} h52 M{bx+14} {y-24} h52 M{bx+94} {y-36} h52 M{bx+94} {y-24} h52" stroke="{SKY}" stroke-width="3" opacity=".55"/></g>'''
    s+=f'<rect x="{bx+8}" y="{y-66}" width="64" height="20" rx="10" fill="#FFFDF4"/><rect x="{bx+88}" y="{y-66}" width="64" height="20" rx="10" fill="#FFFDF4"/>'+T(bx+40,y-52,"UDAAR",11,DCORAL,900,"middle")+T(bx+120,y-52,"WASOLI",11,DGREEN,900,"middle")
    # coins stack
    kk=w/560.0; cx=x+int(364*kk)+60
    for k in range(3):
        s+=f'<ellipse cx="{cx}" cy="{y-20-k*9}" rx="27" ry="9.5" fill="{DSUN}"/><ellipse cx="{cx}" cy="{y-23-k*9}" rx="27" ry="9.5" fill="{SUN}"/>'
    s+=f'<g class="float"><circle cx="{cx+26}" cy="{y-56}" r="21" fill="{SUN}"/><circle cx="{cx+44}" cy="{y-38}" r="15" fill="none" stroke="#fff" stroke-opacity=".65" stroke-width="3"/></g>'+T(cx+26,y-50,"Rs",13,"#7A5200",900,"middle")
    # receipt printer with curling receipt
    px=x+w-int(108*kk)-8
    s+=f'''<g filter="url(#sh)"><path d="M{px+16} {y-52} q22-20 44-6 l-4 30 h-36z" fill="#fff"/>
    <path d="M{px+24} {y-46} h28 M{px+24} {y-36} h28" stroke="#9AB" stroke-width="3.4"/>
    <rect x="{px}" y="{y-30}" width="76" height="34" rx="11" fill="#334155"/>
    <rect x="{px+10}" y="{y-38}" width="56" height="12" rx="5" fill="#1E293B"/>
    <circle cx="{px+60}" cy="{y-14}" r="5" fill="{GREEN}"/></g>'''
    k=w/548.0; s+=brass_bell(x+262*k,y-30*k,0.82*k)+button_jar(x+322*k,y-52*k,0.72*k)+scissors(x+372*k,y-34*k,0.55*k,-16)
    return s

def scene_bg(t,w,h):
    panels="".join(f'<path d="M{x} 0 V{h*0.72:.0f}" stroke="{t["line"]}" stroke-width="3" opacity=".35"/>' for x in range(120,w,160))
    rays=f'<polygon points="{w*0.62:.0f},0 {w*0.82:.0f},0 {w*0.55:.0f},{h} {w*0.30:.0f},{h}" fill="#FFE58A" opacity=".07"/><polygon points="{w*0.86:.0f},0 {w:.0f},0 {w*0.78:.0f},{h} {w*0.62:.0f},{h}" fill="#BDEBFF" opacity=".06"/>'
    return f'''<ellipse cx="{w*0.16:.0f}" cy="{h*0.20:.0f}" rx="{w*0.34:.0f}" ry="{h*0.42:.0f}" fill="url(#mesh1)"/><ellipse cx="{w*0.86:.0f}" cy="{h*0.24:.0f}" rx="{w*0.32:.0f}" ry="{h*0.40:.0f}" fill="url(#mesh2)"/><ellipse cx="{w*0.52:.0f}" cy="{h*0.88:.0f}" rx="{w*0.40:.0f}" ry="{h*0.34:.0f}" fill="url(#mesh3)"/><rect x="0" y="{h*0.72:.0f}" width="{w}" height="{h*0.28:.0f}" fill="{t['panel']}" opacity=".55"/>
    <path d="M0 {h*0.72:.0f} H{w}" stroke="{t['line']}" stroke-width="4" opacity=".6"/>{panels}{rays}
    <ellipse cx="{w/2}" cy="{h-26}" rx="{w*0.36:.0f}" ry="20" fill="{CORAL}" opacity=".08"/>
'''
def bunting(x,y,w):
    cols=[GREEN,SKY,SUN,CORAL,PURPLE,TEAL]; out=f'<path d="M{x} {y} Q{x+w/2} {y+44} {x+w} {y}" fill="none" stroke="#8AA79B" stroke-width="3.5"/>'
    for i in range(9):
        fx=x+18+i*(w-36)/8; fy=y+8+22*math.sin(math.pi*i/8)
        out+=f'<path d="M{fx-17:.0f} {fy:.0f} h34 l-17 30z" fill="{cols[i%6]}"/><path d="M{fx-17:.0f} {fy:.0f} h34 l-6 11 h-22z" fill="#fff" opacity=".25"/>'
    return out
def bulb_string(x,y,w,n=6):
    out=f'<path d="M{x} {y} Q{x+w/2} {y+52} {x+w} {y}" fill="none" stroke="#5B6B63" stroke-width="3.5"/>'
    for i in range(n):
        fx=x+(i+0.5)*w/n; fy=y+10+34*math.sin(math.pi*(i+0.5)/n)
        out+=f'<path d="M{fx:.0f} {fy:.0f} v14" stroke="#5B6B63" stroke-width="3"/><circle class="glowPulse" cx="{fx:.0f}" cy="{fy+28:.0f}" r="27" fill="url(#bulbGlow)"/><circle cx="{fx:.0f}" cy="{fy+28:.0f}" r="11" fill="#FFE58A" filter="url(#glowf)"/><rect x="{fx-6:.0f}" y="{fy+12:.0f}" width="12" height="10" rx="3" fill="#5B6B63"/>'
    return out
def hand(x,y,s=1,skin="#F2B880",rot=0):
    fingers="".join(f'<rect x="{-13+i*8}" y="-24" width="7" height="20" rx="3.5" fill="{skin}" transform="rotate({-10+i*6} {-10+i*8} -6)"/>' for i in range(4))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="2" rx="17" ry="15" fill="{skin}"/>{fingers}<ellipse cx="16" cy="4" rx="6" ry="11" fill="{skin}" transform="rotate(-38 16 4)"/><path d="M-10 0 q10 7 20 0" stroke="#D98E56" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
def cat(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="18" rx="52" ry="10" fill="#000" opacity=".2"/>
    <path d="M38 8 q34-4 30-30" fill="none" stroke="#E8913A" stroke-width="11" stroke-linecap="round"/>
    <path d="M62 -16 q4 6 2 12" stroke="#B45F16" stroke-width="5" fill="none"/>
    <ellipse cx="0" cy="2" rx="48" ry="24" fill="#F5A742"/><ellipse cx="-8" cy="-4" rx="34" ry="16" fill="#FFBE6B"/>
    <path d="M-22 -18 q4 12 0 22 M0 -22 q4 14 0 26 M22 -18 q4 12 0 22" stroke="#D97E22" stroke-width="5" fill="none" opacity=".7"/>
    <circle cx="-42" cy="-8" r="21" fill="#F5A742"/>
    <path d="M-58 -22 l-4-16 16 8z M-30 -26 l6-15 10 13z" fill="#F5A742"/><path d="M-56 -24 l-2-8 8 4z M-28 -27 l3-8 5 7z" fill="#FFC4C4"/>
    <path d="M-52 -8 q5 5 10 0 M-36 -8 q5 5 10 0" stroke="#7A4A12" stroke-width="3.4" fill="none" stroke-linecap="round"/>
    <path d="M-44 0 l4 4 l4-4" stroke="#B45F16" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path d="M-62 2 h-14 M-60 8 l-13 4 M-24 2 h13" stroke="#FFF" stroke-width="2.4" opacity=".8"/>
    <ellipse cx="-30" cy="18" rx="15" ry="7" fill="#FFBE6B"/><ellipse cx="22" cy="18" rx="15" ry="7" fill="#FFBE6B"/>
    <text x="18" y="-34" font-size="17" font-weight="900" fill="#B9D8CE" class="float">z z</text></g>'''
def karigar(x,y,s=1):
    # small worker seated at machine: head, torso, arms to machine
    return f'''<g transform="translate({x},{y}) scale({s})">
    <ellipse cx="10" cy="92" rx="78" ry="11" fill="#000" opacity=".22"/>
    <rect x="-52" y="34" width="16" height="52" rx="7" fill="{BROWN}"/><rect x="-62" y="24" width="42" height="14" rx="7" fill="#9A683A"/>
    <path d="M-38 88 q-4-52 8-78 q4-16 26-16 h30 q20 2 22 24 l4 70z" fill="{TEAL}"/>
    <path d="M-38 88 q-4-52 8-78 q4-16 26-16 h30 q20 2 22 24 l4 70z" fill="url(#weave)"/>
    <path d="M8 -4 v72" stroke="#0E9B8F" stroke-width="4"/><circle cx="8" cy="12" r="3.6" fill="{CREAM}"/><circle cx="8" cy="30" r="3.6" fill="{CREAM}"/>
    <path d="M38 8 q34 8 48 30" fill="none" stroke="{TEAL}" stroke-width="19" stroke-linecap="round"/>
    <path d="M-24 10 q-22 22-16 46" fill="none" stroke="{TEAL}" stroke-width="18" stroke-linecap="round"/>
    <circle cx="-38" cy="60" r="11" fill="#C47A42"/>
    <circle cx="-2" cy="-34" r="11" fill="#C47A42"/><circle cx="34" cy="-34" r="11" fill="#C47A42"/>
    <circle cx="16" cy="-36" r="34" fill="#C47A42"/>
    <path d="M-18 -44 q0-34 34-36 q34 2 34 36 q-34-12-68 0z" fill="#2B2118"/>
    <path d="M-18 -44 q34-12 68 0 l-2 9 q-32-11-64 0z" fill="#1E150E"/>
    <g class="eye"><ellipse cx="4" cy="-34" rx="6.4" ry="7.6" fill="#fff"/><circle cx="6" cy="-33" r="3.8" fill="#263238"/><circle cx="7.4" cy="-35.4" r="1.4" fill="#fff"/></g>
    <g class="eye"><ellipse cx="28" cy="-34" rx="6.4" ry="7.6" fill="#fff"/><circle cx="30" cy="-33" r="3.8" fill="#263238"/><circle cx="31.4" cy="-35.4" r="1.4" fill="#fff"/></g>
    <path d="M-5 -47 q8-5 16-1 M21 -48 q8-4 16 1" stroke="#2B2118" stroke-width="4.4" fill="none" stroke-linecap="round"/>
    <path d="M17 -31 q5 7-1 11" stroke="#9A5A2A" stroke-width="3.4" fill="none" stroke-linecap="round"/>
    <ellipse cx="-7" cy="-21" rx="8" ry="4.6" fill="{CORAL}" opacity=".45"/><ellipse cx="39" cy="-21" rx="8" ry="4.6" fill="{CORAL}" opacity=".45"/>
    <path d="M6 -14 q10 9 21 0 q-2 9-10.5 9 q-8.5 0-10.5-9z" fill="#7A3B2E"/><path d="M8.5 -13.4 q8 5.6 16 0 l-1.6 4.6 h-12.8z" fill="#fff"/>
    </g>'''
def shopping_bag(x,y,s=1,c=CORAL):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <path d="M-16 -28 q0-20 16-20 q16 0 16 20" fill="none" stroke="{BROWN}" stroke-width="6"/>
    <path d="M-30 -30 h60 l6 72 q1 12-12 12 h-48 q-13 0-12-12z" fill="{c}"/>
    <path d="M-30 -30 h60 l2 18 h-64z" fill="#fff" opacity=".28"/>
    <path d="M-30 -30 l8 84 M30 -30 l-8 84" stroke="#000" stroke-opacity=".14" stroke-width="5"/>
    <circle cx="0" cy="8" r="15" fill="#fff" opacity=".92"/><path d="M-7 12 L7 -6 M-7 -2 L7 12" stroke="{c}" stroke-width="4" stroke-linecap="round"/>
    <circle cx="-16" cy="-24" r="4.5" fill="{SUN}"/><circle cx="16" cy="-24" r="4.5" fill="{SUN}"/></g>'''
def poster(x,y,w,h,title,lines,c):
    out=clay(x,y,w,h,"#FFFDF4","#D8C7A8",10)+f'<rect x="{x+8}" y="{y+8}" width="{w-16}" height="30" rx="8" fill="{c}"/>'+T(x+w/2,y+29,title,12,"#fff",900,"middle",ls="0.5")
    for i,ln in enumerate(lines): out+=T(x+w/2,y+62+i*21,ln,12,INK,800,"middle")
    out+=f'<circle cx="{x+14}" cy="{y+6}" r="5" fill="{CORAL}"/><circle cx="{x+w-14}" cy="{y+6}" r="5" fill="{SKY}"/>'
    return out
def folded_stack(x,y,s=1):
    cols=[TEAL,PURPLE,SUN,SKY]; out=f'<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">'
    for i,c in enumerate(cols):
        yy=-i*22; out+=f'<rect x="-46" y="{yy-20}" width="92" height="22" rx="9" fill="{c}"/><rect x="-46" y="{yy-20}" width="92" height="7" rx="3.5" fill="#fff" opacity=".3"/><path d="M-34 {yy-9} h68" stroke="#fff" stroke-opacity=".5" stroke-width="3" stroke-dasharray="6 5"/>'
    return out+"</g>"
def button_jar(x,y,s=1):
    btns="".join(f'<circle cx="{dx}" cy="{dy}" r="10" fill="{c}"/>' for dx,dy,c in [(-18,16,CORAL),(4,20,SUN),(22,10,SKY),(-8,0,PURPLE),(16,-8,GREEN),(-22,-4,TEAL)])
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <rect x="-34" y="-34" width="68" height="74" rx="16" fill="#BDEBFF" opacity=".45"/>
    {btns}<rect x="-34" y="-34" width="68" height="74" rx="16" fill="none" stroke="#EAF6FF" stroke-width="4"/>
    <rect x="-38" y="-46" width="76" height="15" rx="7" fill="{CORAL}"/><rect x="-38" y="-46" width="76" height="5" rx="2.5" fill="#fff" opacity=".35"/>
    <path d="M-24 -26 v56" stroke="#fff" stroke-width="6" opacity=".45" stroke-linecap="round"/></g>'''
def brass_bell(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <ellipse cx="0" cy="16" rx="30" ry="7" fill="#000" opacity=".22"/>
    <path d="M-26 14 a26 26 0 0 1 52 0z" fill="{SUN}"/><path d="M-26 14 a26 26 0 0 1 52 0" fill="none" stroke="{DSUN}" stroke-width="3.4"/>
    <ellipse cx="-10" cy="-2" rx="9" ry="13" fill="#fff" opacity=".45" transform="rotate(-18 -10 -2)"/>
    <rect x="-30" y="12" width="60" height="8" rx="4" fill="{DSUN}"/><circle cx="0" cy="-15" r="7" fill="{DSUN}"/><circle cx="0" cy="-15" r="3" fill="{SUN}"/></g>'''
def glass_chip(x,y,label,c):
    w=len(label)*11+38
    return f'''<g class="float" filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="42" rx="21" fill="{c}" opacity=".34"/>
    <rect x="{x}" y="{y}" width="{w}" height="42" rx="21" fill="url(#holo)" opacity=".55"/>
    <rect x="{x}" y="{y}" width="{w}" height="42" rx="21" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2.4"/>
    <rect x="{x+9}" y="{y+5}" width="{w-18}" height="13" rx="6.5" fill="#fff" opacity=".35"/></g>'''+T(x+w/2,y+28,label,15.5,"#fff",900,"middle")
def chalk(x,y,rot=24):
    return f'<g transform="translate({x},{y}) rotate({rot})" filter="url(#sh)"><path d="M-6 -26 h13 l4 44 q-10 8-21 0z" fill="#FFFFFF"/><path d="M-6 -26 h13 l1.4 14 h-15.8z" fill="{SKY}"/><path d="M-8 6 h17" stroke="#D8E2DC" stroke-width="3.4"/></g>'

def tape_stretch(x1,y1,x2,y2):
    ticks="".join(f'<path d="M{x1+(x2-x1)*i/10:.0f} {y1+(y2-y1)*i/10-7:.0f} v{13 if i%5==0 else 8}" stroke="{INK}" stroke-width="2.6" opacity=".8"/>' for i in range(1,10))
    return f'''<g filter="url(#sh)"><path d="M{x1} {y1} L{x2} {y2}" stroke="{SUN}" stroke-width="17" stroke-linecap="round"/>
    <path d="M{x1} {y1-8} L{x2} {y2-8} M{x1} {y1+8} L{x2} {y2+8}" stroke="{DSUN}" stroke-width="2.6"/>{ticks}</g>'''
def calculator(x,y,s=1):
    keys="".join(f'<rect x="{-34+(i%4)*19}" y="{-6+(i//4)*19}" width="14" height="14" rx="4" fill="{[GREEN,SKY,SUN,CORAL][i%4]}"/>' for i in range(12))
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <rect x="-48" y="-64" width="96" height="132" rx="16" fill="#334155"/>
    <rect x="-38" y="-54" width="76" height="34" rx="8" fill="#D9F99D"/>
    {T(30,-30,"Rs demo",14,INK,900,"end",mono=True)}{keys}</g>'''
def phone(x,y,w=230,h=400,t=None,scale=1,notify=False):
    sc=w/230.0
    tabs=[("Home",GREEN),("Grahak",SKY),("Orders",SUN),("Khata",PURPLE),("Report",CORAL)]
    glyphs=[
      "M-8 2 L0 -8 L8 2 M-5 0 V8 H5 V0",
      "M0 -8 a5 5 0 1 1 0 10 a5 5 0 1 1 0-10 M-8 10 q3-7 8-7 q5 0 8 7",
      "M-3 -3 L9 -9 M-3 3 L9 9 M-7 -6 a3.4 3.4 0 1 1 0 6.8 a3.4 3.4 0 1 1 0-6.8 M-7 0 a3.4 3.4 0 1 1 0 6.8 a3.4 3.4 0 1 1 0-6.8",
      "M-7 -9 H7 V9 H-7 Z M-3 -4 H3 M-3 1 H3",
      "M-8 9 V1 M0 9 V-7 M8 9 V-2",
    ]
    nav=""; tw=(230-24)/5
    for i,(lab,c) in enumerate(tabs):
        cx=12+tw*i+tw/2
        if i==0: nav+=f'<rect x="{12+tw*i+2}" y="326" width="{tw-4}" height="60" rx="16" fill="#fff" opacity=".14"/>'
        nav+=f'<circle cx="{cx}" cy="346" r="13" fill="{c}"/><ellipse cx="{cx-4}" cy="341" rx="4.5" ry="2.6" fill="#fff" opacity=".55"/>'
        nav+=f'<path d="{glyphs[i]}" transform="translate({cx},346)" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        nav+=T(cx,378,lab,10.5,"#fff",800,"middle")
    rows=""
    for i,(lab,c,val) in enumerate([("Aaj Ki Wasoli",GREEN,"Rs demo"),("Total Udaar",CORAL,"ledger")]):
        ry=166+i*60
        rows+=clay(18,ry,194,50,"#FFFFFF","#D8E2DC",16)+f'<circle cx="46" cy="{ry+25}" r="14" fill="{c}"/><ellipse cx="41" cy="{ry+20}" rx="5" ry="3" fill="#fff" opacity=".55"/>'+T(72,ry+23,lab,15.5,INK,900)+T(72,ry+42,val,12.5,"#7A8A80",700)
    notif=""
    if notify:
        notif=(f'<g class="pop" filter="url(#sh)"><rect x="-118" y="-34" width="196" height="56" rx="20" fill="#FFFFFF"/>'
               f'<path d="M38 20 l16 18 l4-20z" fill="#FFFFFF"/>'
               f'<circle cx="-92" cy="-6" r="15" fill="{GREEN}"/><path d="M-99 -6 l5 5 l9-10" stroke="#fff" stroke-width="3.6" fill="none" stroke-linecap="round"/>'
               +T(-68,-12,"Order ready ✓",16.5,INK,900)+T(-68,9,"demo notification",12,"#7A8A80",700)+"</g>")
    return f'''<g transform="translate({x},{y}) scale({sc})" class="float" filter="url(#sh)">
    <rect x="0" y="10" width="230" height="400" rx="40" fill="#1E3A34"/>
    <rect x="0" y="0" width="230" height="400" rx="40" fill="#24473E"/>
    <rect x="4" y="4" width="222" height="392" rx="36" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>
    <rect x="10" y="10" width="210" height="380" rx="32" fill="#F4FBF2"/>
    <rect x="10" y="10" width="210" height="92" rx="32" fill="{GREEN}"/>
    <rect x="10" y="72" width="210" height="30" fill="{GREEN}"/>
    <path d="M10 62 q60-26 110 0 q55 24 100 2 v38 h-210z" fill="#fff" opacity=".14"/>
    <rect x="81" y="18" width="68" height="9" rx="4.5" fill="#17332C" opacity=".55"/>
    <circle cx="44" cy="62" r="19" fill="{SUN}"/><circle cx="44" cy="56" r="8" fill="#F2B880"/>
    <path d="M30 78 q14-13 28 0z" fill="{DGREEN}"/><path d="M36 50 q8-7 16 0" stroke="#28465C" stroke-width="5" fill="none" stroke-linecap="round"/>
    {T(72,58,"Darzi Khata",21,"#fff",900)}{T(72,82,"درزی کھاتا · demo UI",13,"#E9FFD9",800)}
    <rect x="18" y="112" width="194" height="38" rx="19" fill="#FFFFFF"/>
    <circle cx="42" cy="131" r="8" fill="none" stroke="#7A8A80" stroke-width="3.4"/>
    <path d="M48 137 l7 7" stroke="#7A8A80" stroke-width="3.4" stroke-linecap="round"/>
    {T(64,138,"Grahak dhundo…",14.5,"#7A8A80",700)}
    {rows}
    {clay(18,286,194,26,"#FFFFFF","#D8E2DC",13)}
    <rect x="26" y="294" width="118" height="10" rx="5" fill="{TEAL}"/>
    {''.join(f'<circle cx="{34+i*26}" cy="299" r="4" fill="#fff" opacity=".85"/>' for i in range(5))}
    {T(204,303,"4/6",12.5,INK,900,"end")}
    <rect x="10" y="320" width="210" height="70" rx="26" fill="#24473E"/>{nav}{notif}</g>'''
def header(t,kicker,title,sub,w=1200):
    tsize=min(54,int((w-150)/(len(title)*0.60))) if len(title)>30 else 54
    ssize=min(22,int((w-150)/(len(sub)*0.52))) if len(sub)>62 else 22
    return (chip(56,40,kicker,GREEN,DGREEN,size=16)
            +T(56,140,title,tsize,t["ink"],900,ls="-0.5")
            +f'<path d="M58 158 h{min(560,60+len(title)*13)}" stroke="url(#title)" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 9" class="flow"/>'
            +T(56,192,sub,ssize,t["mut"],700)
            +sparkles([(w-70,58,5),(w-120,92,4),(w-44,116,4)]))
def save(rel,content):
    p=os.path.join(ROOT,rel); os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,"w").write(content); print(rel,len(content))


def speech(x,y,label,c=GREEN,tail="left"):
    w=len(label)*10.5+36
    tx = x+18 if tail=="left" else x+w-42
    return (f'<g class="pop" filter="url(#sh)"><rect x="{x}" y="{y}" width="{w:.0f}" height="44" rx="22" fill="#FFFFFF"/>'
            f'<path d="M{tx:.0f} {y+40} l-6 20 l26-16z" fill="#FFFFFF"/>'
            f'<circle cx="{x+24}" cy="{y+22}" r="11" fill="{c}"/><path d="M{x+18} {y+22} l4 4 l8-9" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round"/></g>'
            +T(x+44,y+29,label,16,INK,900))
def ceiling_fan(x,y,s=1):
    blades="".join(f'<ellipse cx="0" cy="-34" rx="15" ry="36" fill="#8AA79B" opacity=".85" transform="rotate({a})"/>' for a in (0,120,240))
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -58 V-6" stroke="#5B6B63" stroke-width="5"/><g class="fan">{blades}</g><circle cx="0" cy="0" r="13" fill="{SUN}"/><circle cx="0" cy="0" r="5" fill="{DSUN}"/><circle cx="0" cy="18" r="8" fill="#FFE58A" filter="url(#glowf)"/></g>'
def chai_cup(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <path class="steam" d="M-8 -34 q6-10 0-20" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>
    <path class="steam" style="animation-delay:.7s" d="M8 -34 q6-10 0-20" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>
    <ellipse cx="0" cy="22" rx="30" ry="7" fill="#000" opacity=".2"/>
    <path d="M-24 -22 h48 l-6 40 q-1 9-11 9 h-14 q-10 0-11-9z" fill="#FFFFFF"/>
    <ellipse cx="0" cy="-22" rx="24" ry="7" fill="#B06A2E"/><ellipse cx="-6" cy="-23" rx="10" ry="3" fill="#E8B078"/>
    <path d="M22 -14 q18 2 13 16 q-4 12-19 9" fill="none" stroke="#FFFFFF" stroke-width="6"/>
    <path d="M-24 -6 h46" stroke="{GREEN}" stroke-width="5"/></g>'''
def steam_iron(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <path class="steam" d="M6 -52 q7-11 0-22" fill="none" stroke="#DFF4FF" stroke-width="4.5" stroke-linecap="round"/>
    <path class="steam" style="animation-delay:.6s" d="M24 -50 q7-11 0-22" fill="none" stroke="#DFF4FF" stroke-width="4.5" stroke-linecap="round"/>
    <ellipse cx="0" cy="26" rx="48" ry="8" fill="#000" opacity=".2"/>
    <path d="M-46 20 L28 20 q22 0 18-12 q-3-10-20-12 l-44-2 q-20 1-27 14 q-4 12 1 12z" fill="{SKY}"/>
    <path d="M-46 20 L28 20 q22 0 18-12 l-92 2z" fill="#C7D2DC"/>
    <path d="M-28 -6 q4-20 26-20 h18 q16 2 16 14" fill="none" stroke="{DSKY}" stroke-width="10" stroke-linecap="round"/>
    <circle cx="8" cy="-2" r="6" fill="{SUN}"/></g>'''
def mannequin(x,y,s=1,c=CORAL):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <ellipse cx="0" cy="118" rx="40" ry="9" fill="#000" opacity=".22"/>
    <path d="M0 52 V108 M-30 118 L0 104 L30 118" stroke="{BROWN}" stroke-width="8" stroke-linecap="round" fill="none"/>
    <path d="M-30 -52 q30-16 60 0 l10 34 l-16 6 v58 q0 10-10 10 h-28 q-10 0-10-10 v-58 l-16-6z" fill="{c}"/>
    <path d="M-30 -52 q30-16 60 0 l10 34 l-16 6 v58 q0 10-10 10 h-28 q-10 0-10-10 v-58 l-16-6z" fill="url(#clothSheen)"/>
    <path d="M0 -58 v108" stroke="#000" stroke-opacity=".2" stroke-width="4"/>
    <circle cx="0" cy="-34" r="4.4" fill="{SUN}"/><circle cx="0" cy="-12" r="4.4" fill="{SUN}"/><circle cx="0" cy="10" r="4.4" fill="{SUN}"/>
    <path d="M-14 -66 h28 l-4 14 h-20z" fill="{BROWN}"/><circle cx="0" cy="-72" r="8" fill="{SUN}"/>
    <path d="M-22 44 h44" stroke="#fff" stroke-opacity=".6" stroke-width="3.4" stroke-dasharray="6 5"/></g>'''
def calendar(x,y,s=1):
    cells="".join(f'<rect x="{-30+(i%7)*10}" y="{-6+(i//7)*11}" width="7" height="7" rx="2" fill="{[GREEN,SKY,SUN,CORAL][i%4]}" opacity=".8"/>' for i in range(28))
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#sh)">
    <rect x="-42" y="-52" width="84" height="104" rx="10" fill="#FFFDF4"/>
    <rect x="-42" y="-52" width="84" height="26" rx="10" fill="{CORAL}"/>
    {T(0,-34,"DEMO",13,"#fff",900,"middle",ls="2")}{cells}
    <circle cx="-24" cy="-56" r="5" fill="#94A3B8"/><circle cx="24" cy="-56" r="5" fill="#94A3B8"/></g>'''
def sparkle_trail(x1,y1,x2,y2):
    out=""
    for i in range(7):
        fx=x1+(x2-x1)*i/6; fy=y1+(y2-y1)*i/6-16-8*math.sin(i)
        out+=f'<path class="trail" style="animation-delay:{i*0.22}s" d="M{fx:.0f} {fy-9:.0f} l3 7 l7 3 l-7 3 l-3 7 l-3-7 l-7-3 l7-3z" fill="{SUN}"/>'
    return out
def rickshaw(x,y,s=1):
    return f'''<g class="rick" transform="translate({x},{y}) scale({s})">
    <ellipse cx="0" cy="52" rx="96" ry="11" fill="#000" opacity=".35"/>
    <path d="M-72 34 q-8-52 30-66 q52-18 84 8 q20 16 22 58z" fill="#17332C"/>
    <path d="M-58 30 q-4-40 24-52 q40-14 66 6 q16 13 18 46z" fill="#FFE9B8" opacity=".9"/>
    <path d="M-84 34 h168 l-8 18 h-152z" fill="{GREEN}"/>
    <path d="M64 -18 q34 4 40 30 l4 22 h-44z" fill="{DGREEN}"/>
    <circle cx="104" cy="6" r="9" fill="#FFE58A" filter="url(#glowf)"/>
    <circle cx="-52" cy="52" r="19" fill="#1E293B"/><circle cx="-52" cy="52" r="8" fill="#94A3B8"/>
    <circle cx="62" cy="52" r="19" fill="#1E293B"/><circle cx="62" cy="52" r="8" fill="#94A3B8"/>
    <path d="M-30 -52 q28-10 52 2" fill="none" stroke="{SUN}" stroke-width="5" stroke-linecap="round"/></g>'''
def street_lamp(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M0 120 V-70 q0-18 20-18 h22" fill="none" stroke="#334155" stroke-width="9" stroke-linecap="round"/>
    <circle class="glowPulse" cx="48" cy="-78" r="52" fill="url(#bulbGlow)"/>
    <circle cx="48" cy="-78" r="17" fill="#FFE58A" filter="url(#glowf)"/>
    <path d="M28 -96 h40 l-6-14 h-28z" fill="#334155"/><rect x="-13" y="112" width="26" height="16" rx="6" fill="#334155"/></g>'''
def birds(x,y):
    return "".join(f'<path class="bird" style="animation-delay:{i*0.8}s" d="M{x+i*74} {y+(i%2)*22} q11-11 22 0 q11-11 22 0" fill="none" stroke="#1B2A5E" stroke-width="4.5" stroke-linecap="round"/>' for i in range(4))

def hero(theme,mobile=False):
    t=TH[theme]
    if mobile:
        body=f'''
        {sparkles([(842,92,6),(790,300,4),(842,404,4)])}
        <g class="fade">{chip(56,44,"TAILOR SHOP PWA · درزی کھاتا",GREEN,DGREEN,size=17)}</g>
        <g class="fade d1">{T(56,160,"Darzi Khata",76,t["ink"],900,ls="-1")}
        <text x="56" y="232" font-size="54" font-weight="900" letter-spacing="-0.5" fill="url(#title)">paper khata,</text>
        <text x="56" y="300" font-size="54" font-weight="900" letter-spacing="-0.5" fill="url(#title)">now in your pocket</text>
        <path d="M58 322 h520" stroke="url(#title)" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 9" class="flow"/>
        {T(56,360,"Grahak · Naap · Orders · Udaar/Wasoli",24,t["mut"],800)}
        {T(56,394,"Roman Urdu friendly · Supabase",22,t["mut"],700)}</g>
        <g class="fade d2">{card(t,56,424,788,430,34)}
        <path d="M90 840 L810 840 L760 470 L140 470Z" fill="url(#holo)" opacity=".30"/>
        <path d="M90 840 L810 840 L780 760 L120 760Z" fill="{t['panel']}" opacity=".55"/>
        {''.join(f'<path d="M{150+i*110} 840 L{190+i*96} 762" stroke="{t["line"]}" stroke-width="3.4"/>' for i in range(6))}
        {bulb_string(470,432,330,4)}
        {window_awning(88,448,186,104)}
        {clock(330,500,32)}
        {fabric(560,462,58,112,SKY)}{fabric(626,462,58,112,CORAL)}{fabric(692,462,58,112,SUN)}
        <rect x="548" y="576" width="216" height="14" rx="7" fill="{BROWN}"/>
        <rect x="552" y="434" width="104" height="26" rx="13" fill="{t['panel']}"/>{T(560,452,"fabric shelf",15,t["mut"],900)}
        <path d="M104 624 h196" stroke="#8AA79B" stroke-width="5" stroke-linecap="round"/>
        <g class="sway">{mini_kurta(152,664,TEAL,0.72)}</g><g class="sway">{mini_kurta(248,664,PURPLE,0.72)}</g>
        {bulb(812,424)}
        <ellipse cx="540" cy="828" rx="280" ry="22" fill="{CORAL}" opacity=".22"/>
        {karigar(338,618,0.44)}
        {character(468,582,0.94)}
        {customer(672,600,0.82)}
        {tape_stretch(556,654,716,664)}
        {hand(556,654,0.8)}{shopping_bag(772,712,0.78)}
        {machine(238,642,0.6)}
        {counter(150,742,600)}
        {cat(768,820,0.6)}
        {clay(322,762,176,66,"#17332C","#0B201B",16)}{T(410,790,"RATE LIST · demo",14.5,SUN,900,"middle",ls="1")}{T(410,814,"silai Rs demo · naap free*",13,"#E9FFD9",800,"middle")}
        {plant(112,786,0.9)}
        {spool(430,716,PURPLE,0.8)}
        {ceiling_fan(706,448,0.42)}
    {chai_cup(638,716,0.66)}
    {speech(96,448,"Naap ho gaya ✓",GREEN,"left")}
    {chip(600,700,"Order ready ✓ demo",GREEN,DGREEN,size=14)}
        </g>
        <g class="fade d3">
        {clay(56,884,382,104,GREEN,DGREEN,26)}{T(88,932,"5 tabs",34,"#fff",900)}{T(88,966,"Home → Report",19,"#E9FFD9",800)}
        {clay(462,884,382,104,SKY,DSKY,26)}{T(494,932,"6 stages",34,"#fff",900)}{T(494,966,"Pending → Delivered",19,"#E3F4FF",800)}
        {clay(56,1012,788,64,"#17332C","#0B201B",20)}{T(88,1054,"$ grahak → naap → order → khata ✓",21,"#B9FF9E",800,mono=True)}
        </g>'''
        return svg(900,1120,body,t,"Darzi Khata mobile hero — tailor measuring a customer in a clay shop, conceptual illustration")
    body=f'''
    {sparkles([(70,60,5),(760,54,5),(1540,70,6),(1546,580,5),(820,596,4)])}
    <g class="fade">{chip(64,52,"TAILOR SHOP PWA · درزی کھاتا · CONCEPTUAL ART",GREEN,DGREEN,size=16)}</g>
    <g class="fade d1">{T(64,168,"Darzi Khata",88,t["ink"],900,ls="-1")}
    <text x="64" y="244" font-size="56" font-weight="900" letter-spacing="-0.5" fill="url(#title)">paper khata,</text>
    <text x="64" y="310" font-size="56" font-weight="900" letter-spacing="-0.5" fill="url(#title)">now in your pocket</text>
    <path d="M66 330 h520" stroke="url(#title)" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 9" class="flow"/>
    {T(64,368,"Customers (Grahak), measurements (Naap),",24,t["mut"],700)}
    {T(64,402,"orders, credit ledger (Udaar / Wasoli),",24,t["mut"],700)}
    {T(64,436,"karigars and 80mm receipts — zero build.",24,t["mut"],700)}</g>
    <g class="fade d2">
    {chip(64,462,"Grahak",SKY,DSKY,size=17)}{chip(196,462,"Naap",SUN,DSUN,size=17)}{chip(310,462,"Orders",CORAL,DCORAL,size=17)}{chip(448,462,"Khata",PURPLE,DPURPLE,size=17)}
    {clay(64,522,330,72,"#17332C","#0B201B",20)}{T(92,568,"$ order → khata ✓",22,"#B9FF9E",800,mono=True)}
    <rect x="356" y="542" width="14" height="30" rx="3" fill="{GREEN}" class="blink"/>
    {clay(420,522,128,32,GREEN,DGREEN,16)}{T(484,544,"5 tabs ✓",16,"#fff",900,"middle")}
    {clay(420,562,128,32,SKY,DSKY,16)}{T(484,584,"6 stages",16,"#fff",900,"middle")}
    {clay(562,522,128,72,SUN,DSUN,20)}{T(626,554,"10",26,"#fff",900,"middle")}{T(626,580,"naap fields",14,"#fff",900,"middle")}
    {T(64,626,"Muhammad Ayan Ali · @Ayyano · Vanilla JS PWA",18,t["mut"],800)}</g>
    <g class="fade d2">{card(t,720,52,816,536,38)}
    {''.join(f'<path d="M{x} 66 V470" stroke="{t["line"]}" stroke-width="3" opacity=".4"/>' for x in range(820,1520,116))}
    <polygon points="1010,66 1160,66 940,574 800,574" fill="#FFE58A" opacity=".10"/>
    <polygon points="1240,66 1340,66 1180,574 1080,574" fill="#BDEBFF" opacity=".08"/>
    {bulb_string(1080,58,420,5)}
    <path d="M762 574 L1494 574 L1406 108 L850 108Z" fill="url(#holo)" opacity=".26"/>
    <path d="M762 574 L1494 574 L1450 486 L806 486Z" fill="{t['panel']}" opacity=".60"/>
    {''.join(f'<path d="M{820+i*112} 574 L{856+i*100} 490" stroke="{t["line"]}" stroke-width="3.2"/>' for i in range(6))}
    <ellipse cx="1128" cy="548" rx="330" ry="30" fill="{CORAL}" opacity=".18"/>
    <ellipse cx="1128" cy="548" rx="252" ry="20" fill="none" stroke="{SUN}" stroke-width="3.4" stroke-dasharray="10 8" opacity=".55"/>
    <polygon points="820,574 1040,574 980,500 860,500" fill="#fff" opacity=".07"/>
    <polygon points="1180,574 1420,574 1360,506 1240,506" fill="#FFE58A" opacity=".08"/>
    {window_awning(758,84,196,112)}
    {poster(960,196,100,118,"NAAP",["lambai·chaati","kamar·kandha","demo chart"],SKY)}
    {clock(1006,122,33)}
    
    {bulb(1492,52)}
    {fabric(772,252,56,112,SKY)}{fabric(836,252,56,112,CORAL)}{fabric(900,252,56,112,SUN)}
    <rect x="760" y="366" width="210" height="14" rx="7" fill="{BROWN}"/><rect x="760" y="366" width="210" height="5" rx="2.5" fill="#C08A52"/>
    {T(772,240,"fabric shelf",15,t["mut"],900)}
    <path d="M776 402 h188" stroke="#8AA79B" stroke-width="5" stroke-linecap="round"/>
    <g class="sway">{mini_kurta(824,438,TEAL,0.70)}</g><g class="sway">{mini_kurta(918,438,PURPLE,0.70)}</g>
    {karigar(884,332,0.55)}
    {machine(952,380,0.55)}
    {character(1126,278,1.08)}
    {customer(1270,306,0.94)}
    {tape_stretch(1204,352,1328,366)}
    {hand(1204,352,0.9)}{hand(1328,366,0.85,skin="#E8A06A")}
    {chalk(1042,382,30)}
    {shopping_bag(1368,470,0.9)}
    {glass_chip(1040,92,"Naap ✓ 10 fields",SKY)}
    {glass_chip(760,120,"holo khata ✦",PURPLE)}
    
    
    {counter(806,474,548)}
    {poster(1086,488,104,86,"EID ORDERS",["book early","demo board"],CORAL)}
    {cat(842,552,0.6)}
    {clay(902,494,176,66,"#17332C","#0B201B",16)}{T(990,522,"RATE LIST · demo",14.5,SUN,900,"middle",ls="1")}{T(990,546,"silai Rs demo · naap free*",13,"#E9FFD9",800,"middle")}
    {spool(1046,442,PURPLE,0.82)}{spool(1106,450,TEAL,0.66)}
    {plant(776,512,0.95)}
    {ceiling_fan(1052,70,0.55)}
    {calendar(768,430,0.62)}
    {mannequin(1472,466,0.58,TEAL)}
    {steam_iron(972,450,0.68)}
    {chai_cup(1248,442,0.72)}
    {sparkle_trail(1204,352,1328,366)}
    {speech(1186,138,"Naap ho gaya ✓",GREEN,"left")}
    {speech(760,452,"Wasoli mil gayi ✓ demo",SUN,"left")}
    {phone(1362,132,168,292,notify=True)}
    {button4(1486,548,SUN,19)}
    {chip(1188,548,"Delivered ✓",GREEN,DGREEN,size=15)}
    </g>'''
    return svg(1600,640,body,t,"Darzi Khata hero — tailor measuring a customer at a shop counter with phone app, conceptual illustration")

def at_a_glance():
    t=TH["dark"]
    steps=[("1","Paper khata","measurement book\n+ udaar notebook",CORAL,DCORAL),
           ("2","Phone app","5 tabs, Roman Urdu\nGrahak → Report",SKY,DSKY),
           ("3","Supabase brain","Postgres triggers\nbalance auto-sync",GREEN,DGREEN),
           ("4","Happy delivery","WhatsApp + 80mm\nthermal receipt",SUN,DSUN)]
    body=scene_bg(t,1200,716)+header(t,"THE STORY IN ONE STRIP","From paper khata to pocket khata","One idea per card — generated art, not a live screenshot.")
    body+=f'<g class="walk">{character(1068,128,0.36)}</g>'
    body+=f'<path d="M60 640 C 360 600, 700 660, 1140 622" fill="none" stroke="{t["line"]}" stroke-width="22" stroke-linecap="round" opacity=".5"/>'
    body+=f'<path d="M60 640 C 360 600, 700 660, 1140 622" fill="none" stroke="{CREAM}" stroke-width="4.5" stroke-dasharray="15 13" class="flow" opacity=".75"/>'
    for i,(n,title,sub,c,e) in enumerate(steps):
        x=56+i*282
        body+=f'<g class="fade d{i%3}">{card(t,x,224,252,400,30)}{badge_num(x+42,266,n,c,e)}'
        if i==0:
            body+=clay(x+58,304,142,140,CREAM,"#D8C7A8",14)
            body+=f'<path d="M{x+92} 316 V432" stroke="{CORAL}" stroke-width="3.5" opacity=".65"/>'
            for j in range(5):
                yy=330+j*24
                body+=f'<path d="M{x+70} {yy} h118" stroke="{SKY}" stroke-width="3" opacity=".45"/>'
                body+=f'<path d="M{x+100} {yy-7} q14-8 26 0 q14 7 28-1 q12-7 22 0" fill="none" stroke="#5B6B63" stroke-width="3.4" stroke-linecap="round"/>'
            for j in range(6):
                body+=f'<circle cx="{x+64}" cy="{322+j*22}" r="6" fill="none" stroke="#94A3B8" stroke-width="3.4"/>'
            body+=f'<g transform="translate({x+186},{428}) rotate(38)"><rect x="-7" y="-52" width="14" height="66" rx="5" fill="{SUN}"/><path d="M-7 14 L0 32 L7 14Z" fill="#F2C894"/><path d="M-2.6 25 L0 32 L2.6 25Z" fill="{INK}"/><rect x="-7" y="-52" width="14" height="10" rx="4" fill="{CORAL}"/></g>'
            body+=T(x+126,478,"naap + udaar",16.5,t["mut"],900,"middle")
        elif i==1:
            body+=phone(x+66,290,120,209)
        elif i==2:
            body+=f'<g filter="url(#sh)"><path d="M{x+54} 322 v96 q0 24 72 24 q72 0 72-24 v-96 q0 24-72 24 q-72 0-72-24z" fill="{DGREEN}"/><rect x="{x+54}" y="322" width="34" height="96" fill="#fff" opacity=".16"/><rect x="{x+164}" y="322" width="34" height="96" fill="#000" opacity=".14"/><ellipse cx="{x+126}" cy="322" rx="72" ry="24" fill="#8BE84D"/><ellipse cx="{x+126}" cy="322" rx="52" ry="16" fill="{GREEN}"/></g>'+T(x+126,384,"trigger",20,"#fff",900,"middle")+T(x+126,478,"balance_after",15,t["mut"],800,"middle",mono=True)
        else:
            zig=" ".join(f"{x+66+j*15},{446 if j%2 else 434}" for j in range(9))
            body+=f'<g filter="url(#sh)"><path d="M{x+66} 298 h120 v136 l-15 12-15-12-15 12-15-12-15 12-15-12-15 12-15-12z" fill="#fff"/></g>'
            body+=T(x+126,326,"DARZI KHATA",14.5,INK,900,"middle")+T(x+126,346,"80mm · demo",12,"#7A8A80",800,"middle")
            for j,(lab,val) in enumerate([("order","Rs demo"),("udaar","Rs demo"),("wasoli","Rs demo")]):
                yy=368+j*20
                body+=T(x+78,yy,lab,12,INK,700)+T(x+174,yy,val,12,INK,800,"end")
            bars="".join(f'<rect x="{x+86+j*7}" y="428" width="{3 if j%3 else 5}" height="0" fill="{INK}"/>' for j in range(1))
            body+=''.join(f'<rect x="{x+84+j*8}" y="414" width="{2.5 if j%3 else 4.5}" height="13" fill="{INK}"/>' for j in range(8))
            body+=chip(x+52,472,"WhatsApp ✓",GREEN,DGREEN,size=14)
        body+=T(x+126,556,title,24,t["ink"],900,"middle")
        for j,line in enumerate(sub.split("\n")): body+=T(x+126,582+j*22,line,16.5,t["mut"],700,"middle")
        body+="</g>"
        if i<3: body+=f'<path d="M{x+254} 374 h12" stroke="{SUN}" stroke-width="7" stroke-linecap="round" class="flow"/><path d="M{x+264} 364 l13 10-13 10z" fill="{SUN}"/>'
    body+=cat(104,664,0.55)
    body+=T(600,690,"grahak → naap → order → khata → wasoli · honest labels throughout",17,t["mut"],800,"middle",mono=True)
    return svg(1200,716,body,t,"At a glance: paper khata to phone app to Supabase triggers to delivery")

def features():
    t=TH["dark"]
    mods=[("Dashboard","Aaj Ki Wasoli · KPIs",GREEN,DGREEN,"dashboard.js"),
          ("Grahak","search · call · WhatsApp",SKY,DSKY,"customers.js"),
          ("Naap","10-field measurements",SUN,DSUN,"customers.js"),
          ("Orders","6-stage pipeline",CORAL,DCORAL,"orders_v6.js"),
          ("Khata","Udaar / Wasoli ledger",PURPLE,DPURPLE,"khata.js"),
          ("Karigars","specialty · payments",TEAL,"#0E9B8F","karigars.js"),
          ("Reports","revenue · top udaar",SKY,DSKY,"reports.js"),
          ("Receipt","80mm thermal print",CORAL,DCORAL,"receipt.js")]
    body=scene_bg(t,1200,680)+header(t,"KEY FEATURES · VERIFIED IN SOURCE","Eight modules, one tailor shop","Every card maps to a real file in this repository.")
    for i,(title,sub,c,e,f) in enumerate(mods):
        x=56+(i%4)*282; y=224+(i//4)*216
        body+=f'<g class="fade d{i%3}">{card(t,x,y,252,188,28)}'
        body+=f'<rect x="{x+14}" y="{y+14}" width="224" height="86" rx="20" fill="{c}" opacity=".14"/>'
        body+=clay(x+24,y+24,64,64,c,e,20)
        icons=["M14 44 V28 M32 44 V18 M50 44 V34","M32 16 a12 12 0 1 1 0 24 a12 12 0 1 1 0-24 M14 52 q18-16 36 0",
               "M10 32 h44 M16 24 v14 M28 24 v10 M40 24 v14 M52 24 v10","M12 20 h40 M12 34 h28 M12 48 h36",
               "M16 12 h34 v42 h-34z M24 24 h18 M24 36 h18","M32 12 a9 9 0 1 1 0 18 a9 9 0 1 1 0-18 M14 54 q4-16 18-16 q14 0 18 16",
               "M14 50 V30 M30 50 V16 M46 50 V38","M18 10 h28 v44 l-7-6-7 6-7-6-7 6z"]
        body+=f'<path d="{icons[i]}" transform="translate({x+24},{y+24})" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        # mini scene per module (right side of card)
        sx,sy=x+178,y+58
        if i==0:
            body+=''.join(f'<rect x="{sx-42+j*28}" y="{sy+26-h}" width="19" height="{h}" rx="6" fill="{[GREEN,SKY,SUN][j]}"/>' for j,h in enumerate([30,52,40]))
            body+=f'<path d="M{sx-46} {sy+30} h96" stroke="{t["mut"]}" stroke-width="3.4" stroke-linecap="round"/>'
            body+=f'<g class="float"><circle cx="{sx+38}" cy="{sy-30}" r="15" fill="{SUN}"/></g>'+T(sx+38,sy-25,"Rs",10,"#7A5200",900,"middle")
        elif i==1:
            body+=f'<circle cx="{sx-18}" cy="{sy-12}" r="17" fill="#E8A06A"/><path d="M{sx-35} {sy-18} q17-20 34 0 q-4-16-17-16 q-13 0-17 16z" fill="#2B2118"/>'
            body+=f'<path d="M{sx-42} {sy+30} q24-24 48 0z" fill="{PURPLE}"/>'
            body+=clay(sx+16,sy-34,44,30,GREEN,DGREEN,12)+T(sx+38,sy-14,"✓",16,"#fff",900,"middle")
            body+=f'<path d="M{sx+24} {sy-4} l-4 12 l14-8z" fill="{GREEN}"/>'
        elif i==2:
            body+=mini_kurta(sx,sy+2,SKY,0.62)
            body+=tape_stretch(sx-52,sy-34,sx+52,sy-26)
        elif i==3:
            body+=f'<path d="M{sx-48} {sy+18} C {sx-16} {sy-30}, {sx+16} {sy+30}, {sx+48} {sy-22}" fill="none" stroke="{SUN}" stroke-width="5" stroke-dasharray="9 7" class="flow"/>'
            for j,(dx,dy) in enumerate([(-48,18),(-14,-8),(18,12),(48,-22)]):
                body+=f'<circle cx="{sx+dx}" cy="{sy+dy}" r="11" fill="{[SKY,PURPLE,CORAL,GREEN][j]}"/>'+T(sx+dx,sy+dy+4,str(j+1),11,"#fff",900,"middle")
        elif i==4:
            body+=f'<g filter="url(#sh)"><path d="M{sx-44} {sy+28} q22-10 44 0 v-46 q-22-9-44 0z" fill="#FFFDF4"/><path d="M{sx} {sy+28} q22-10 44 0 v-46 q-22-9-44 0z" fill="#FFF6E9"/><path d="M{sx} {sy-18} v46" stroke="#D8C7A8" stroke-width="3"/></g>'
            body+=T(sx-22,sy-2,"−",20,DCORAL,900,"middle")+T(sx+22,sy-2,"+",20,DGREEN,900,"middle")
            body+=f'<g class="coinDrop"><circle cx="{sx+34}" cy="{sy-36}" r="12" fill="{SUN}"/>'+T(sx+34,sy-32,"Rs",9,"#7A5200",900,"middle")+"</g>"
        elif i==5:
            body+=machine(sx,sy+8,0.52)
            body+=spool(sx-42,sy-22,CORAL,0.55)
        elif i==6:
            body+=f'<circle cx="{sx}" cy="{sy}" r="34" fill="{SKY}"/><path d="M{sx} {sy} L{sx} {sy-34} A34 34 0 0 1 {sx+30} {sy+16} Z" fill="{SUN}"/><circle cx="{sx}" cy="{sy}" r="17" fill="{t["card"]}"/>'
            body+=f'<path d="M{sx+30} {sy-30} l10-10 M{sx+40} {sy-40} h-12 M{sx+40} {sy-40} v12" stroke="{GREEN}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
        else:
            body+=f'<g filter="url(#sh)"><path d="M{sx-16} {sy-38} q18-14 36 0 l-3 34 h-30z" fill="#fff"/><rect x="{sx-34}" y="{sy-6}" width="68" height="34" rx="10" fill="#334155"/><circle cx="{sx+20}" cy="{sy+11}" r="5" fill="{GREEN}"/></g>'
            body+=T(sx+2,sy-18,"80mm",11,INK,900,"middle")
        body+=T(x+24,y+120,title,25,t["ink"],900)+T(x+24,y+144,sub,16,t["mut"],700)+T(x+24,y+166,f,14.5,c,800,mono=True)+"</g>"
    return svg(1200,680,body,t,"Eight verified Darzi Khata modules with source files")

def order_journey():
    t=TH["dark"]
    stages=[("Pending","order placed",SKY,DSKY),("Cutting","fabric cut",PURPLE,DPURPLE),
            ("Stitching","karigar at machine",CORAL,DCORAL),("Finishing","press + check",SUN,DSUN),
            ("Ready","WhatsApp ping",TEAL,"#0E9B8F"),("Delivered","receipt + wasoli",GREEN,DGREEN)]
    body=scene_bg(t,1200,620)+header(t,"ORDER PIPELINE · orders_v6.js","Six stitches from order to delivered","Animated SVG version — every label fully readable, nothing clipped.")
    body+=f'<path d="M880 196 C 950 150, 1030 210, 1110 168" fill="none" stroke="{SUN}" stroke-width="5" stroke-dasharray="10 8" class="flow"/>'
    body+=f'<g class="walk">{character(1096,150,0.30)}</g>'
    body+=chip(940,196,"chal bhai ✓",GREEN,DGREEN,size=13)
    body+=f'<path d="M70 540 C 340 470, 560 580, 820 516 S 1080 480, 1140 530" fill="none" stroke="{t["line"]}" stroke-width="26" stroke-linecap="round" opacity=".55"/>'
    body+=f'<path d="M70 540 C 340 470, 560 580, 820 516 S 1080 480, 1140 530" fill="none" stroke="{CREAM}" stroke-width="5" stroke-dasharray="16 14" class="flow" opacity=".8"/>'
    body+=f'<path d="M110 372 C 320 300, 460 444, 660 372 S 1000 300, 1100 372" fill="none" stroke="{SUN}" stroke-width="6" stroke-dasharray="12 10" class="flow"/>'
    for i,(title,sub,c,e) in enumerate(stages):
        x=56+i*188
        body+=f'<g class="fade d{i%3}">{card(t,x,240,168,276,28)}{badge_num(x+84,286,i+1,c,e)}'
        if i==2: body+=machine(x+84,378,0.72)
        elif i==5:
            body+=f'<g filter="url(#sh)"><path d="M{x+46} 332 h76 v76 l-9.5 10-9.5-10-9.5 10-9.5-10-9.5 10-9.5-10-9.5 10-9.5-10z" fill="#fff"/></g>'
            body+=T(x+84,356,"DARZI",13,INK,900,"middle")
            body+="".join(f'<path d="M{x+58} {372+j*16} h52" stroke="#9AB" stroke-width="4"/>' for j in range(2))
            body+=''.join(f'<rect x="{x+62+j*7}" y="398" width="{2.2 if j%3 else 4}" height="11" fill="{INK}"/>' for j in range(7))
        elif i==0: body+=spool(x+84,386,c,0.95)
        elif i==1: body+=scissors(x+70,386,1.0,-12)
        elif i==3:
            body+=f'''<g filter="url(#sh)"><path d="M{x+34} 416 L{x+92} 356 q10-10 24-6 l14 4 q10 4 4 14 l-18 48z" fill="{SUN}"/>
            <path d="M{x+58} 392 q24-30 52-34" fill="none" stroke="{DSUN}" stroke-width="8" stroke-linecap="round"/>
            <rect x="{x+30}" y="414" width="108" height="12" rx="6" fill="#64748B"/></g>
            <path d="M{x+52} 352 q-8-12 2-20 M{x+84} 348 q-8-12 2-20 M{x+116} 352 q-8-12 2-20" fill="none" stroke="{SKY}" stroke-width="5" stroke-linecap="round" opacity=".8"/>'''
        else: body+=f'<g filter="url(#sh)"><circle cx="{x+84}" cy="390" r="34" fill="#0E9B8F"/><circle cx="{x+84}" cy="386" r="34" fill="{c}"/><ellipse cx="{x+70}" cy="368" rx="12" ry="6" fill="#fff" opacity=".5"/></g><path d="M{x+68} 386 l12 12 l22-24" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        body+=T(x+84,458,title,21,t["ink"],900,"middle")+T(x+84,484,sub,14.5,t["mut"],700,"middle")+"</g>"
    body+=T(600,562,"pending → cutting → stitching → finishing → ready → delivered",18,t["mut"],800,"middle",mono=True)
    return svg(1200,620,body,t,"Six-stage order pipeline ending in Delivered")

def khata():
    t=TH["dark"]
    body=scene_bg(t,1200,620)+header(t,"KHATA LEDGER · khata.js","Udaar out, Wasoli in — balance honest","Credit given (Udaar) and payment received (Wasoli), synced by database triggers.")
    body+=f'<g class="fade">{card(t,150,224,620,320,30)}'
    body+=clay(186,256,256,256,"#FFFDF4","#D8C7A8",14)+clay(458,256,256,256,"#FFFDF4","#D8C7A8",14)
    body+=f'<path d="M222 272 V496 M494 272 V496" stroke="{CORAL}" stroke-width="3" opacity=".5"/>'
    for j in range(8):
        body+=f'<circle cx="450" cy="{282+j*30}" r="7" fill="none" stroke="#94A3B8" stroke-width="3.6"/>'
    body+=f'<rect x="200" y="268" width="228" height="52" rx="14" fill="{CORAL}" opacity=".16"/>'
    body+=f'<rect x="472" y="268" width="228" height="52" rx="14" fill="{GREEN}" opacity=".18"/>'
    body+=T(314,300,"UDAAR",26,DCORAL,900,"middle")+T(314,330,"credit given",16,INK,700,"middle")
    body+=T(586,300,"WASOLI",26,DGREEN,900,"middle")+T(586,330,"payment received",16,INK,700,"middle")
    for i,(cx,cy) in enumerate([(262,252),(450,244),(640,252)]):
        body+=f'<g class="coinDrop" style="animation-delay:{i*0.8}s"><circle cx="{cx}" cy="{cy}" r="16" fill="{SUN}"/><circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="#fff" stroke-opacity=".65" stroke-width="2.6"/>'+T(cx,cy+4,"Rs",10,"#7A5200",900,"middle")+"</g>"
    for j in range(4):
        yy=362+j*36
        body+=f'<path d="M206 {yy} h216" stroke="{CORAL}" stroke-width="3" opacity=".4"/>'
        body+=f'<path d="M478 {yy} h216" stroke="{GREEN}" stroke-width="3" opacity=".45"/>'
        body+=f'<path d="M236 {yy-8} q16-9 30 0 q16 8 30-1" fill="none" stroke="#5B6B63" stroke-width="3.4" stroke-linecap="round"/>'
        body+=f'<path d="M508 {yy-8} q16-9 30 0 q16 8 30-1" fill="none" stroke="#5B6B63" stroke-width="3.4" stroke-linecap="round"/>'
        body+=T(414,yy-4,"Rs demo",14.5,DCORAL,900,"end")
        body+=T(686,yy-4,"Rs demo",14.5,DGREEN,900,"end")
    body+=f'<path d="M714 470 q-26 30-58 34 l14-22 q22-2 34-22z" fill="#EFE3C8"/>'
    body+=f'<g filter="url(#sh)"><circle cx="450" cy="396" r="27" fill="{DCORAL}"/><circle cx="450" cy="392" r="27" fill="{CORAL}"/></g>'+T(450,402,"→",30,"#fff",900,"middle")+"</g>"
    # calculator + coins
    body+=calculator(884,368,1.02)
    for sx,sy in [(1006,448)]:
        for k in range(3):
            body+=f'<ellipse cx="{sx}" cy="{sy-k*9}" rx="32" ry="11" fill="{DSUN if k<2 else SUN}"/><ellipse cx="{sx}" cy="{sy-k*9-3}" rx="32" ry="11" fill="{SUN}"/>'
    for i,(cx,cy) in enumerate([(1002,318),(1052,382),(986,428)]):
        body+=f'<g class="float" style="animation-delay:{i*.3}s"><circle cx="{cx}" cy="{cy+5}" r="28" fill="{DSUN}"/><circle cx="{cx}" cy="{cy}" r="28" fill="{SUN}"/><circle cx="{cx}" cy="{cy}" r="20" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3"/>'+T(cx,cy+7,"Rs",16,"#7A5200",900,"middle")+"</g>"
    body+=clay(806,470,300,74,GREEN,DGREEN,24)+T(956,502,"WhatsApp reminder",21,"#fff",900,"middle")+T(956,528,"wa.me · 0… → 92…",15,"#E9FFD9",800,"middle",mono=True)
    body+=chip(806,238,"balance > 0 = pending",CORAL,DCORAL,size=15)
    body+=f'<g transform="translate(566,424) rotate(32)"><rect x="-6" y="-64" width="12" height="72" rx="6" fill="{SKY}"/><path d="M-6 8 L0 26 L6 8Z" fill="#F2C894"/><path d="M-2.4 19 L0 26 L2.4 19Z" fill="{INK}"/><rect x="-6" y="-64" width="12" height="12" rx="5" fill="{CORAL}"/></g>'
    body+=hand(580,398,1.0,rot=18)
    body+=T(600,584,"trigger: update_customer_balance() · balance_after snapshot",17,t["mut"],800,"middle",mono=True)
    return svg(1200,620,body,t,"Khata ledger: Udaar credit and Wasoli payment with coins and WhatsApp reminder")

def measurements():
    t=TH["dark"]
    fields=["lambai","chaati","kamar","kandha","bazoo","gala","teera","daaman","shalwar_lambai","paaincha"]
    # leader endpoints on the garment (x,y) per field
    pts=[(528,430),(600,322),(600,392),(522,262),(486,330),(600,256),(672,300),(600,462),(566,512),(640,540)]
    body=scene_bg(t,1200,628)+header(t,"NAAP · MEASUREMENTS","Ten measurements, one perfect fit","shalwar_kameez + kurta_pajama forms (6-field generic fallback too).")
    body+=f'''<g class="fade" filter="url(#sh)">
    <path d="M540 470 h52 v74 q0 12-12 12 h-28 q-12 0-12-12z" fill="#E8F1F5"/>
    <path d="M608 470 h52 v74 q0 12-12 12 h-28 q-12 0-12-12z" fill="#DCE9F0"/>
    <rect x="540" y="532" width="52" height="14" fill="{SKY}"/><rect x="608" y="532" width="52" height="14" fill="{SKY}"/>
    <path d="M522 248 q78-30 156 0 l40 84-38 18-12-46 v158 q0 20-20 20 h-96 q-20 0-20-20 v-158 l-12 46-38-18z" fill="{SKY}"/>
    <path d="M522 248 q78-30 156 0 l8 18 q-86-26-172 0z" fill="#fff" opacity=".25"/>
    <rect x="532" y="462" width="136" height="10" fill="#000" opacity=".14"/>
    <path d="M584 240 h32 v86 h-32z" fill="{DSKY}" opacity=".55"/>
    <path d="M600 252 v214" stroke="{DSKY}" stroke-width="5"/>
    <path d="M566 232 q34 20 68 0 l-6 22 q-28 14-56 0z" fill="{DSKY}"/>
    <circle cx="600" cy="282" r="6.5" fill="{SUN}"/><circle cx="600" cy="316" r="6.5" fill="{SUN}"/><circle cx="600" cy="350" r="6.5" fill="{SUN}"/>
    <path d="M486 332 l34-14 M714 332 l-34-14" stroke="{DSKY}" stroke-width="9"/>
    <rect x="540" y="402" width="42" height="36" rx="8" fill="#000" opacity=".15"/>
    <path d="M540 412 h42" stroke="#fff" stroke-width="3" stroke-dasharray="6 5" opacity=".7"/>
    <path d="M532 452 h136" stroke="#fff" stroke-width="4" stroke-dasharray="8 7"/>
    </g>'''
    # measuring tape draped over collar with ticks
    body+=f'<path d="M512 238 q88 52 176 0" fill="none" stroke="{SUN}" stroke-width="15" stroke-linecap="round"/>'
    for j in range(9):
        xx=528+j*18; yy=246+ (18 if 2<j<6 else 8 if j in (2,6) else 0)
        body+=f'<path d="M{xx} {yy} v9" stroke="{INK}" stroke-width="2.6" opacity=".8"/>'
    body+=T(600,222,"measuring tape",16,t["mut"],900,"middle")
    body+=hand(512,238,0.95,rot=-24)+hand(688,238,0.95,skin="#E8A06A",rot=24)
    for i,f in enumerate(fields):
        left=i<5; x=70 if left else 830; y=252+i%5*62
        c=[GREEN,SKY,SUN,CORAL,PURPLE][i%5]; e=[DGREEN,DSKY,DSUN,DCORAL,DPURPLE][i%5]
        body+=chip(x,y,f"{i+1}. {f}",c,e,size=16,w=300)
        tx=370 if left else 830; px,py=pts[i]
        lane=(398+(i%5)*15) if left else (802-(i%5)*15)
        body+=f'<path d="M{tx} {y+20} H{lane} V{py} H{px}" fill="none" stroke="{c}" stroke-width="3.5" stroke-dasharray="7 6" stroke-linejoin="round" class="flow"/>'
        body+=f'<circle cx="{px}" cy="{py}" r="7" fill="{c}" stroke="#fff" stroke-width="2.5"/>'
    body+=T(600,592,"10 fields · stored per customer · conceptual kurta illustration",17,t["mut"],800,"middle",mono=True)
    return svg(1200,628,body,t,"Ten Naap measurement fields around a kurta illustration")

def architecture():
    t=TH["dark"]
    body=scene_bg(t,1200,680)+header(t,"ARCHITECTURE · ISOMETRIC","Phone in hand, Postgres in cloud","Zero-build PWA front end; Supabase triggers keep the khata honest.")
    body+=f'<path d="M70 592 L560 520 L1130 592 L640 656Z" fill="{t["panel"]}" opacity=".55"/>'
    # shop awning over phone + plant: shop-to-cloud story
    
    body+=plant(48,548,0.72)
    # street + shop exterior mini (left bottom) and cloud city (right top)
    body+=f'<rect x="36" y="596" width="300" height="32" rx="10" fill="#334155"/><path d="M48 612 h276" stroke="{SUN}" stroke-width="5" stroke-dasharray="18 14"/>'
    body+=f'<g opacity=".95"><rect x="760" y="196" width="52" height="64" rx="10" fill="#DCE9F0"/><rect x="824" y="178" width="62" height="82" rx="10" fill="#FFFFFF"/><rect x="898" y="202" width="48" height="58" rx="10" fill="#DCE9F0"/></g>'
    body+=''.join(f'<rect x="{772+(i%3)*16}" y="{210+(i//3)*22}" width="9" height="12" rx="2" fill="{SUN if i%2 else SKY}"/>' for i in range(6))
    body+=''.join(f'<rect x="{838+(i%3)*17}" y="{192+(i//3)*24}" width="10" height="13" rx="2" fill="{SKY if i%2 else SUN}"/>' for i in range(6))
    body+=f'<ellipse cx="185" cy="586" rx="120" ry="16" fill="#000" opacity=".22"/>'
    body+=phone(90,238,190,330)
    # glowing route arc shop -> cloud with travelling packet
    body+=f'<path d="M286 292 C 470 196, 700 196, 812 262" fill="none" stroke="{TEAL}" stroke-width="5" stroke-dasharray="11 9" class="flow" filter="url(#glowf)"/>'
    body+=f'<g class="packet"><circle cx="300" cy="288" r="13" fill="{SUN}" filter="url(#glowf)"/></g>'+T(300,267,"",10,"#7A5200",900,"middle")
    # cloud puffs behind Supabase cylinder
    body+=f'''<g opacity=".92"><ellipse cx="800" cy="262" rx="86" ry="42" fill="#EAF6FF"/>
    <ellipse cx="920" cy="232" rx="110" ry="52" fill="#FFFFFF"/>
    <ellipse cx="1046" cy="262" rx="86" ry="42" fill="#EAF6FF"/></g>'''
    body+=T(185,588,"PWA · 5 tabs",18,t["ink"],900,"middle")
    # modules middle
    mods=[("dashboard.js",GREEN,DGREEN),("customers.js",SKY,DSKY),("orders_v6.js",CORAL,DCORAL),("khata.js",PURPLE,DPURPLE)]
    for i,(m,c,e) in enumerate(mods):
        y=248+i*82
        body+=f'<rect x="392" y="{y+12}" width="270" height="62" rx="20" fill="#000" opacity=".28"/>'
        body+=clay(380,y,270,62,c,e,20)+T(515,y+40,m,20,"#fff",900,"middle",mono=True)
        body+=f'<path d="M292 {300+i*60} C 330 {300+i*60}, 340 {y+31}, 372 {y+31}" fill="none" stroke="{c}" stroke-width="5" class="flow"/>'
    # supabase right cylinder
    body+=f'''<ellipse cx="920" cy="536" rx="170" ry="20" fill="#000" opacity=".22"/>
    <g class="fade" filter="url(#sh)">
    <path d="M770 292 v190 q0 42 150 42 q150 0 150-42 v-190 q0 42-150 42 q-150 0-150-42z" fill="{DGREEN}"/>
    <rect x="770" y="292" width="52" height="164" fill="#fff" opacity=".15"/>
    <rect x="1004" y="292" width="66" height="164" fill="#000" opacity=".16"/>
    <ellipse cx="920" cy="292" rx="150" ry="42" fill="{GREEN}"/>
    <ellipse cx="920" cy="292" rx="112" ry="30" fill="#8BE84D"/>
    <ellipse cx="920" cy="292" rx="66" ry="17" fill="{GREEN}"/></g>'''
    body+=T(920,392,"Supabase",32,"#fff",900,"middle")+T(920,428,"PostgreSQL",22,"#E9FFD9",800,"middle")+T(920,462,"triggers + RLS",18,"#E9FFD9",800,"middle")
    for i in range(4):
        yy=340+i*44
        body+=f'<path d="M658 {279+i*82} C 712 {279+i*82}, 712 {yy}, 764 {yy}" fill="none" stroke="{GREEN}" stroke-width="5" class="flow"/><circle cx="764" cy="{yy}" r="6" fill="{GREEN}"/>'
    body+=chip(800,552,"db_schema.sql",GREEN,DGREEN,size=16)
    body+=T(600,646,"index.html · style.css · sw.js · manifest.json · vercel.json",17,t["mut"],800,"middle",mono=True)
    return svg(1200,680,body,t,"Architecture: PWA phone to JS modules to Supabase PostgreSQL")

def data_flow():
    t=TH["dark"]
    steps=[("Order created","orders_v6.js",SKY,DSKY),("Khata entry","udaar / wasoli",PURPLE,DPURPLE),
           ("Trigger fires","update_customer_\nbalance()",CORAL,DCORAL),("Balance sync","balance_after\nsnapshot",GREEN,DGREEN),
           ("Receipt + ping","80mm print\nWhatsApp",SUN,DSUN)]
    body=scene_bg(t,1200,580)+header(t,"GLOWING DATA FLOW","Order in, balance updated — automatically","The database does the bookkeeping; the tailor does the tailoring.")
    body+=f'<path d="M40 528 C 340 492, 760 540, 1160 514" fill="none" stroke="{SUN}" stroke-width="5" stroke-dasharray="11 9" class="flow"/>'
    for i,(title,sub,c,e) in enumerate(steps):
        x=46+i*228
        body+=f'<g class="fade d{i%3}">{card(t,x,250,202,272,28)}{badge_num(x+101,300,i+1,c,e)}'
        body+=f'<circle cx="{x+101}" cy="384" r="44" fill="{c}" opacity=".20"/><circle cx="{x+101}" cy="384" r="33" fill="{c}" filter="url(#glowf)"/><ellipse cx="{x+88}" cy="366" rx="12" ry="6" fill="#fff" opacity=".5"/>'
        cx=x+101
        if i==0: body+=spool(cx,384,"#fff",0.62)
        elif i==1: body+=f'<rect x="{cx-20}" y="360" width="40" height="48" rx="6" fill="#fff"/><path d="M{cx} 360 v48 M{cx-13} 374 h8 M{cx+5} 374 h8 M{cx-13} 388 h8 M{cx+5} 388 h8" stroke="{c}" stroke-width="3.4"/>'
        elif i==2: body+=f'<path d="M{cx+8} 352 L{cx-18} 390 h17 l-7 26 L{cx+20} 378 h-18z" fill="#fff"/>'
        elif i==3: body+=f'<path d="M{cx-26} 366 h52 M{cx} 356 v34 M{cx-26} 366 l-10 20 h20z M{cx+26} 366 l-10 20 h20z" fill="none" stroke="#fff" stroke-width="4.5" stroke-linejoin="round"/><rect x="{cx-16}" y="396" width="32" height="8" rx="4" fill="#fff"/>'
        else: body+=f'<path d="M{cx-18} 356 h36 v52 l-9-8-9 8-9-8-9 8z" fill="#fff"/><path d="M{cx-10} 372 h20 M{cx-10} 386 h20" stroke="{c}" stroke-width="3.6"/>'
        body+=T(x+101,456,title,20,t["ink"],900,"middle")
        for j,line in enumerate(sub.split("\n")): body+=T(x+101,480+j*20,line,14.5,t["mut"],700,"middle",mono=True)
        body+="</g>"
        if i<4: body+=f'<path d="M{x+206} 370 h18" stroke="{t["glow"]}" stroke-width="7" stroke-linecap="round" class="flow" filter="url(#glowf)"/>'
        body+=T(600,548,"conceptual flow from verified schema + modules · not a live trace",17,t["mut"],800,"middle",mono=True)
    return svg(1200,580,body,t,"Data flow from order creation through trigger to balance sync and receipt")

def er():
    t=TH["dark"]
    tables=[("customers","id · name · phone\nbalance · totals",GREEN,DGREEN,90,250),
            ("measurements","customer_id · 10 naap\nfields",SKY,DSKY,90,440),
            ("orders","order_number · status\ntotal_amount",CORAL,DCORAL,470,340),
            ("khata_entries","type · amount\nbalance_after",PURPLE,DPURPLE,850,250),
            ("karigars","specialty · payments\nassigned orders",SUN,DSUN,850,440)]
    body=scene_bg(t,1200,680)+header(t,"DATABASE ER · db_schema.sql","Five tables, stitched together","PostgreSQL schema with generated totals and balance triggers.")
    for name,sub,c,e,x,y in tables:
        body+=f'<g class="fade">{card(t,x,y,260,140,24)}{clay(x+18,y+16,224,44,c,e,14)}'
        body+=f'<ellipse cx="{x+34}" cy="{y+38}" rx="13" ry="5" fill="#fff" opacity=".85"/><path d="M{x+21} {y+38} v10 q0 5 13 5 q13 0 13-5 v-10" fill="#fff" opacity=".85"/>'
        body+=T(x+138,y+46,name,19,"#fff",900,"middle",mono=True)
        body+=f'<rect x="{x+18}" y="{y+68}" width="224" height="26" rx="8" fill="{c}" opacity=".13"/><rect x="{x+18}" y="{y+100}" width="224" height="26" rx="8" fill="{c}" opacity=".07"/>'
        body+=f'<circle cx="{x+36}" cy="{y+81}" r="7" fill="none" stroke="{c}" stroke-width="3.4"/><path d="M{x+41} {y+86} l9 9 M{x+46} {y+91} h7 M{x+49} {y+94} v7" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/>'
        for j,line in enumerate(sub.split("\n")): body+=T(x+146,y+92+j*24,line,15.5,t["mut"],700,"middle")
        body+="</g>"
    links=[(220,390,220,440,"1:n"),(350,320,470,380,"1:n"),(730,380,850,320,"1:n"),(850,500,730,440,"n:1")]
    for x1,y1,x2,y2,lab in links:
        if x1==x2:
            body+=f'<path d="M{x1} {y1} V{y2}" fill="none" stroke="{SUN}" stroke-width="4.5" stroke-dasharray="9 8" class="flow"/>'
            body+=chip(x1+14,(y1+y2)//2-20,lab,SUN,DSUN,size=13)
        else:
            body+=f'<path d="M{x1} {y1} C {(x1+x2)//2} {y1}, {(x1+x2)//2} {y2}, {x2} {y2}" fill="none" stroke="{SUN}" stroke-width="4.5" stroke-dasharray="9 8" class="flow"/>'
            body+=chip((x1+x2)//2-26,(y1+y2)//2-20,lab,SUN,DSUN,size=13)
        body+=f'<circle cx="{x1}" cy="{y1}" r="6.5" fill="{SUN}"/><circle cx="{x2}" cy="{y2}" r="6.5" fill="{SUN}"/>'
    body+=T(600,640,"customers 1—n measurements / orders / khata · karigars 1—n orders",17,t["mut"],800,"middle",mono=True)
    return svg(1200,680,body,t,"Database entity relationships for Darzi Khata")

def stats():
    t=TH["dark"]
    body=scene_bg(t,1200,620)+header(t,"REPOSITORY STATISTICS · VERIFIED","Small repo, serious khata","Language shares from the pack analysis; counts checked against source.")
    # donut JS88 CSS8.2 PL2.4 HTML1.4
    cx,cy,r=300,392,118; parts=[(88,SUN,"JavaScript 88.0%"),(8.2,SKY,"CSS 8.2%"),(2.4,GREEN,"PLpgSQL 2.4%"),(1.4,CORAL,"HTML 1.4%")]
    # 3D depth: darker offset copy underneath
    ang=-90
    for pct,c,lab in parts:
        sweep=pct*3.6; a1=math.radians(ang); a2=math.radians(ang+sweep)
        large=1 if sweep>180 else 0
        body+=f'<path transform="translate(0,14)" d="M{cx} {cy} L{cx+r*math.cos(a1):.1f} {cy+r*math.sin(a1):.1f} A{r} {r} 0 {large} 1 {cx+r*math.cos(a2):.1f} {cy+r*math.sin(a2):.1f} Z" fill="#000" opacity=".30"/>'
        ang+=sweep
    ang=-90
    for pct,c,lab in parts:
        sweep=pct*3.6; a1=math.radians(ang); a2=math.radians(ang+sweep)
        large=1 if sweep>180 else 0
        body+=f'<path d="M{cx} {cy} L{cx+r*math.cos(a1):.1f} {cy+r*math.sin(a1):.1f} A{r} {r} 0 {large} 1 {cx+r*math.cos(a2):.1f} {cy+r*math.sin(a2):.1f} Z" fill="{c}" stroke="{t["bg2"]}" stroke-width="4"/>'
        ang+=sweep
    body+=f'<ellipse cx="{cx-38}" cy="{cy-72}" rx="52" ry="20" fill="#fff" opacity=".28" transform="rotate(-24 {cx-38} {cy-72})"/>'
    body+=f'<circle cx="{cx}" cy="{cy}" r="66" fill="{t["card"]}"/>'+T(cx,cy-4,"JS",34,t["ink"],900,"middle")+T(cx,cy+28,"88.0%",20,t["mut"],900,"middle")
    for i,(pct,c,lab) in enumerate(parts):
        y=300+i*54
        body+=f'<circle cx="470" cy="{y-7}" r="13" fill="{c}"/>'+T(496,y,lab,21,t["ink"],800)
    # linear bar comparison (true scale) under legend
    for i,(pct,c,lab) in enumerate(parts):
        y=522+i*26
        body+=T(458,y+6,lab.split()[0],16.5,t["mut"],900)
        body+=f'<rect x="566" y="{y-9}" width="150" height="15" rx="7.5" fill="{t["line"]}"/>'
        body+=f'<rect x="566" y="{y-9}" width="{max(7,150*pct/88):.0f}" height="15" rx="7.5" fill="{c}"/><rect x="566" y="{y-9}" width="{max(7,150*pct/88):.0f}" height="6" rx="3" fill="#fff" opacity=".4"/>'
    body+=T(56,584,"Markdown excluded · SQL = PLpgSQL",15.5,t["mut"],700)
    facts=[("20","root files",SKY,DSKY),("5","app tabs",GREEN,DGREEN),("6","order stages",CORAL,DCORAL),("10","naap fields",PURPLE,DPURPLE)]
    for i,(n,lab,c,e) in enumerate(facts):
        x=760+(i%2)*210; y=252+(i//2)*150
        body+=clay(x,y,190,126,c,e,26)+T(x+95,y+62,n,44,"#fff",900,"middle")+T(x+95,y+96,lab,18,"#fff",800,"middle")
    for sx in ():
        for k in range(4):
            body+=f'<ellipse cx="{sx}" cy="{578-k*10}" rx="30" ry="10" fill="{DSUN}"/><ellipse cx="{sx}" cy="{575-k*10}" rx="30" ry="10" fill="{SUN}"/>'
        body+=T(sx,552,"Rs",13,"#7A5200",900,"middle")
    body+=T(980,596,"80mm receipt · 300ms search debounce",17,t["mut"],800,"middle",mono=True)
    return svg(1200,620,body,t,"Language composition and verified repository facts")

def terminal():
    t=TH["dark"]
    lines=[("$ run db_schema.sql in Supabase SQL editor",GREEN),
           ("$ restore js/app.js + align css/ js/ paths",SKY),
           ("$ npx serve .",SUN),
           ("→ open http://localhost:3000",TEAL),
           ("✓ PWA shell · 5 tabs · khata ready (demo)",GREEN)]
    body=scene_bg(t,1200,620)+header(t,"QUICK START · TERMINAL","Three commands to the counter","Full steps in docs/installation.md — missing bootstrap noted honestly.")
    body+=f'<g class="walk">{character(1090,400,0.52)}</g>'
    body+=f'<rect x="90" y="532" width="1020" height="26" rx="12" fill="url(#wood)"/><rect x="130" y="558" width="26" height="54" fill="#7A4E28"/><rect x="1044" y="558" width="26" height="54" fill="#7A4E28"/>'
    body+=plant(76,478,0.75)+cat(1128,540,0.55)
    body+=clay(140,232,920,300,"#10231E","#0B201B",28)
    body+=f'<path d="M140 260 a28 28 0 0 1 28-28 h864 a28 28 0 0 1 28 28 v28 h-920z" fill="#1C3A32"/>'
    for i,c in enumerate([CORAL,SUN,GREEN]): body+=f'<circle cx="{190+i*38}" cy="260" r="13" fill="{c}"/><ellipse cx="{185+i*38}" cy="255" rx="5" ry="3" fill="#fff" opacity=".5"/>'
    body+=T(330,268,"darzi-khata — zsh",17,"#B9D8CE",800,mono=True)
    for i,(line,c) in enumerate(lines):
        body+=f'<g class="fade" style="animation-delay:{i*0.45}s">'+T(190,336+i*42,line,21,c,800,mono=True)+"</g>"
    body+=f'<rect x="692" y="482" width="15" height="26" rx="3" fill="{GREEN}" class="blink"/>'
    body+=f'<rect x="190" y="512" width="520" height="14" rx="7" fill="#1C3A32"/><rect x="190" y="512" width="452" height="14" rx="7" fill="{GREEN}"/>'
    body+=''.join(f'<circle cx="{214+i*58}" cy="519" r="4" fill="#fff" opacity=".85"/>' for i in range(8))
    body+=spool(972,420,PURPLE,1.05)+button4(972,308,SUN,20)+scissors(940,500,0.8,-14)
    body+=T(600,584,"deploy: vercel --prod · see docs/deployment.md",17,t["mut"],800,"middle",mono=True)
    return svg(1200,620,body,t,"Terminal quick start for Darzi Khata")

def divider():
    t=TH["dark"]
    ticks="".join(f'<path d="M{60+i*36} 22 v{26 if i%5==0 else 15}" stroke="{INK}" stroke-width="3.5"/>' for i in range(31))
    nums="".join(T(60+i*180,74,str(i*5),15,INK,900,"middle",mono=True) for i in range(7))
    body=f'''<rect x="30" y="12" width="1140" height="82" rx="20" fill="{SUN}"/>
    <rect x="30" y="78" width="1140" height="16" rx="8" fill="{DSUN}"/>
    <rect x="42" y="18" width="1116" height="12" rx="6" fill="#fff" opacity=".35"/>
    {ticks}{nums}
    <path d="M60 56 C 340 20, 620 92, 900 50 S 1080 42, 1118 54" fill="none" stroke="{CORAL}" stroke-width="4.5" stroke-dasharray="10 8" class="flow"/>
    {scissors(1092,54,0.62,-10)}'''
    return svg(1200,112,body,t,"Measuring tape divider with needle thread and scissors")

def footer():
    t=TH["dark"]
    body=f'''{sparkles([(80,60,5),(1120,60,6),(90,250,5),(1110,250,5)])}
    {card(t,180,44,840,212,36)}
    {''.join(f'<path d="M{196+i*72} 52 h72 l8 34 h-80z" fill="{GREEN if i%2==0 else CREAM}"/>' for i in range(11))}
    <path d="M192 88 h816" stroke="{DGREEN}" stroke-width="5" stroke-linecap="round"/>
    {character(318,132,0.52)}
    {customer(424,146,0.44)}
    {T(470,128,"Darzi Khata · درزی کھاتا",40,t["ink"],900)}
    {T(470,172,"Paper khata, now in your pocket.",23,t["mut"],800)}
    {chip(470,196,"Grahak ✓",SKY,DSKY,size=15)}{chip(612,196,"Naap ✓",SUN,DSUN,size=15)}{chip(738,196,"Wasoli ✓",GREEN,DGREEN,size=15)}
    {spool(1050,150,PURPLE,1.0)}{button4(140,150,CORAL,20)}
    {T(600,292,"Built by Muhammad Ayan Ali · @Ayyano · conceptual art, honest labels",17,t["mut"],800,"middle")}'''
    return svg(1200,320,body,t,"Darzi Khata footer with tailor mascot")


def shopfront():
    t=TH["dark"]
    body=f'<rect width="1600" height="560" rx="36" fill="url(#evening)"/>'
    body+=sparkles([(90,60,4),(240,38,3),(1380,48,4),(1500,90,3),(700,30,3)])
    body+=birds(180,64)+birds(1180,44)
    body+=scene_bg(t,1600,560)
    body+=f'<rect x="70" y="120" width="1460" height="400" rx="30" fill="{t["panel"]}" opacity=".92"/>'
    body+=f'<rect x="70" y="120" width="1460" height="400" rx="30" fill="url(#weave)"/>'
    body+=''.join(f'<path d="M{x} 140 V500" stroke="{t["line"]}" stroke-width="3" opacity=".45"/>' for x in range(220,1520,180))
    # signboard
    body+=f'<rect class="neon" x="318" y="24" width="964" height="128" rx="40" fill="none" stroke="{GREEN}" stroke-width="7" filter="url(#glowf)"/>'
    body+=clay(330,36,940,104,GREEN,DGREEN,30)
    body+=T(800,92,"DARZI KHATA",52,"#fff",900,"middle",ls="2")
    body+=T(800,126,"درزی کھاتا · tailor shop PWA · conceptual shopfront",20,"#E9FFD9",800,"middle")
    body+=button4(392,88,SUN,20)+button4(1208,88,SUN,20)
    body+=bunting(110,150,420)+bunting(1070,150,420)
    body+=bulb_string(560,146,480,6)
    # awning
    body+=''.join(f'<path d="M{96+i*117} 196 h117 l10 52 h-127z" fill="{GREEN if i%2==0 else CREAM}"/>' for i in range(12))
    body+=f'<path d="M90 250 h1420" stroke="{DGREEN}" stroke-width="7" stroke-linecap="round"/>'
    # window display left with kurtas + fabric
    body+=f'<rect x="130" y="272" width="520" height="218" rx="20" fill="url(#glass)"/>'
    body+=f'<polygon points="170,490 330,272 410,272 250,490" fill="#fff" opacity=".28"/>'
    body+=f'<rect x="130" y="272" width="520" height="218" rx="20" fill="none" stroke="{BROWN}" stroke-width="10"/>'
    body+=f'<path d="M150 322 h480" stroke="#8AA79B" stroke-width="6" stroke-linecap="round"/>'
    for i,c in enumerate([TEAL,PURPLE,CORAL,SKY]):
        body+=f'<g class="sway">{mini_kurta(226+i*116,362,c,0.92)}</g>'
    body+=fabric(168,414,52,66,SUN)+fabric(232,414,52,66,GREEN)+folded_stack(560,478,0.9)
    body+=T(390,292,"window display · demo kurtas",16,"#17332C",900,"middle")
    # door center-right open with warm light
    body+=f'<rect x="712" y="262" width="210" height="258" rx="18" fill="#FFE9B8"/>'
    body+=f'<polygon points="712,520 922,520 980,560 660,560" fill="#FFE58A" opacity=".35"/>'
    body+=f'<rect x="712" y="262" width="210" height="258" rx="18" fill="none" stroke="{BROWN}" stroke-width="10"/>'
    body+=f'<path d="M712 262 L800 292 V520 H712Z" fill="{SKY}" opacity=".85"/><circle cx="782" cy="404" r="9" fill="{SUN}"/>'
    body+=poster(828,292,84,104,"OPEN",["grahak","welcome","✓"],GREEN)
    # characters waving right
    body+=character(1064,300,0.92)+customer(1236,322,0.82)+karigar(1396,392,0.72)+machine(1470,452,0.62)
    body+=hand(1152,318,1.0,rot=-28)+shopping_bag(1318,486,0.92)
    body+=cat(986,500,0.78)+plant(96,486,0.95)+plant(1510,486,0.95)
    body+=chip(630,192,"naap · khata · wasoli ✦","#17332C","#0B201B",size=15)
    # pavement
    body+=f'<rect x="40" y="520" width="1520" height="34" rx="14" fill="#334155"/><path d="M60 537 h1480" stroke="{SUN}" stroke-width="5" stroke-dasharray="26 20" opacity=".8"/>'
    body+=street_lamp(36,392,0.92)+street_lamp(1470,392,0.92)
    body+=rickshaw(300,478,0.72)
    body+=clay(1436,262,128,52,SUN,DSUN,16)+T(1500,286,"CHAI",17,INK,900,"middle")+T(1500,306,"dhaba · demo",12,INK,800,"middle")
    body+=speech(940,150,"Assalamualaikum ✓",GREEN,"left")
    return svg(1600,560,body,t,"Darzi Khata shopfront with signboard, awning, window kurtas and waving characters, conceptual illustration")

def character_cards():
    t=TH["dark"]
    body=scene_bg(t,1200,620)+header(t,"MEET THE SHOP · CONCEPTUAL MASCOTS","Three dost, one khata","Illustrated mascots for the real roles in the app — not real people or screenshots.")
    cards=[("Darzi","the tailor","naap leta hai,\nkhata sambhalta hai",GREEN,DGREEN),
           ("Grahak","the customer","kapra lata hai,\nwasoli karta hai",PURPLE,DPURPLE),
           ("Karigar","the worker","silai karta hai,\nper-piece payment",TEAL,"#0E9B8F")]
    for i,(name,role,cap,c,e) in enumerate(cards):
        x=56+i*372
        body+=f'<g class="fade d{i}">{card(t,x,224,340,352,32)}'
        body+=f'<rect x="{x+16}" y="240" width="308" height="196" rx="24" fill="{c}" opacity=".16"/>'
        body+=bunting(x+26,248,288)
        if i==0: body+=character(x+158,318,0.62)+chip(x+228,258,"naap ✓",SKY,DSKY,size=14)
        elif i==1: body+=customer(x+158,326,0.58)+shopping_bag(x+258,398,0.8)
        else: body+=karigar(x+128,356,0.72)+machine(x+216,392,0.66)
        body+=clay(x+92,448,156,44,c,e,22)+T(x+170,477,name,24,"#fff",900,"middle")
        body+=T(x+170,514,role,17,t["mut"],900,"middle")
        for j,line in enumerate(cap.split("\n")): body+=T(x+170,538+j*20,line,15.5,t["mut"],700,"middle")
        body+="</g>"
    body+=T(600,600,"roles verified in source: customers · orders · karigars · khata",16.5,t["mut"],800,"middle",mono=True)
    return svg(1200,620,body,t,"Meet the shop: Darzi, Grahak and Karigar conceptual mascot cards")


def iso_quad(cx,cy,w,d,fill,op=1):
    return f'<polygon points="{cx},{cy-d} {cx+w},{cy} {cx},{cy+d} {cx-w},{cy}" fill="{fill}" opacity="{op}"/>'
def iso_box(cx,cy,w,d,h,top,left,right):
    return (f'<polygon points="{cx-w},{cy} {cx},{cy+d} {cx},{cy+d-h} {cx-w},{cy-h}" fill="{left}"/>'
            f'<polygon points="{cx+w},{cy} {cx},{cy+d} {cx},{cy+d-h} {cx+w},{cy-h}" fill="{right}"/>'
            f'<polygon points="{cx},{cy-d-h} {cx+w},{cy-h} {cx},{cy+d-h} {cx-w},{cy-h}" fill="{top}"/>')
def zone_label(x,y,n,title,sub,c,e,tx,ty):
    return (f'<path d="M{x} {y} L{tx} {ty}" stroke="{c}" stroke-width="3.4" stroke-dasharray="7 6" class="flow"/>'
            f'<circle cx="{tx}" cy="{ty}" r="7" fill="{c}"/><circle cx="{tx}" cy="{ty}" r="3" fill="#fff"/>'
            +clay(x-104,y-34,208,68,"#FFFFFF",e,20)+badge_num(x-72,y,n,c,e)
            +T(x-38,y-3,title,18,INK,900)+T(x-38,y+20,sub,13,"#6B7A6E",800))
def isometric_shop():
    t=TH["dark"]
    body=scene_bg(t,1400,960)+header(t,"INSIDE THE SHOP · ISOMETRIC CUTAWAY","One shop, six kaam ke corner","Conceptual dollhouse of the real workflow — counter, cutting, silai, fitting, khata.")
    # awning sign roof
    body+=clay(520,196,360,48,GREEN,DGREEN,24)+T(700,228,"DARZI KHATA · درزی کھاتا",21,"#fff",900,"middle")
    # back walls
    body+='<polygon points="210,560 700,330 700,248 210,478" fill="#1C3A32"/>'
    body+='<polygon points="1190,560 700,330 700,248 1190,478" fill="#23463B"/>'
    body+='<polygon points="210,560 700,330 700,248 210,478" fill="url(#weave)"/>'
    body+='<polygon points="1190,560 700,330 700,248 1190,478" fill="url(#weave)"/>'
    # wall windows/posters skewed
    body+='<polygon points="300,488 430,428 430,378 300,438" fill="url(#glass)" opacity=".85"/>'
    body+='<polygon points="970,428 1100,488 1100,438 970,378" fill="url(#glass)" opacity=".85"/>'
    body+=bulb_string(520,300,360,5)
    # floor
    body+='<polygon points="210,560 700,330 1190,560 700,800" fill="#9A683A"/>'
    body+='<polygon points="210,560 700,330 1190,560 700,800" fill="url(#weave)"/>'
    for i in range(1,7):
        f=i/7
        body+=f'<path d="M{210+490*f:.0f} {560-230*f:.0f} L{700+490*f:.0f} {800-240*f:.0f}" stroke="#7A4E28" stroke-width="3" opacity=".55"/>'
        body+=f'<path d="M{1190-490*f:.0f} {560-230*f:.0f} L{700-490*f:.0f} {800-240*f:.0f}" stroke="#7A4E28" stroke-width="3" opacity=".55"/>'
    body+='<polygon points="210,560 700,800 700,836 210,596" fill="#7A4E28"/>'
    body+='<polygon points="1190,560 700,800 700,836 1190,596" fill="#5E3D1E"/>'
    # zone floor mats
    body+=iso_quad(420,500,150,72,SKY,.30)+iso_quad(700,470,170,80,SUN,.30)+iso_quad(980,500,150,72,TEAL,.30)
    body+=iso_quad(1010,640,140,66,PURPLE,.30)+iso_quad(420,650,150,70,GREEN,.32)+iso_quad(700,690,150,68,CORAL,.28)
    # shelf wall back-left: fabric bolts on iso shelf
    body+=iso_box(420,512,128,58,26,"#C08A52","#8B5E34","#6E4520")
    for i,c in enumerate([SKY,CORAL,SUN,PURPLE,TEAL]):
        body+=fabric(338+i*42,392,36,92,c)
    body+='<rect x="326" y="484" width="196" height="13" rx="6" fill="#C08A52"/>'
    # cutting table center
    body+=iso_box(700,492,150,70,34,"#FFF6E9","#D8C7A8","#B8A078")
    body+='<polygon points="612,448 700,410 788,448 700,486" fill="#7ED6FF"/>'
    body+='<path d="M636 448 L700 420 L764 448 M700 420 V478" fill="none" stroke="#fff" stroke-width="3.4" stroke-dasharray="8 7"/>'
    body+=scissors(742,438,0.62,-18)+spool(640,424,CORAL,0.55)
    body+=character(596,430,0.52)
    # sewing row back-right: two machines + karigars
    body+=iso_box(980,514,132,60,28,"#C08A52","#8B5E34","#6E4520")
    body+=karigar(896,444,0.50)+machine(962,462,0.50)
    body+=karigar(1006,470,0.44)+machine(1064,486,0.44)
    # fitting corner right: mirror + curtain + customer
    body+='<polygon points="1126,566 1180,596 1180,458 1126,428" fill="url(#glass)"/>'
    body+='<polygon points="1126,566 1180,596 1180,458 1126,428" fill="none" stroke="#C08A52" stroke-width="7"/>'
    body+=''.join(f'<path d="M{1072+i*16} 548 q10-70 0-132" fill="none" stroke="{PURPLE if i%2==0 else DPURPLE}" stroke-width="15" opacity=".9"/>' for i in range(5))
    body+='<path d="M1060 410 h104" stroke="#94A3B8" stroke-width="7" stroke-linecap="round"/>'
    body+=customer(1046,560,0.58)+mini_kurta(1152,506,CORAL,0.62)
    # counter front-left
    body+=counter(292,652,272)
    body+=cat(300,742,0.58)+plant(548,700,0.8)
    # khata desk front-center/right
    body+=iso_box(700,706,128,58,30,"#8B5E34","#6E4520","#54340F")
    body+=calculator(700,650,0.72)+chai_cup(782,668,0.7)+spool(618,664,PURPLE,0.62)
    body+=phone(806,560,104,180)
    # labels with leader lines
    body+=zone_label(150,392,1,"Kapra shelf","fabric bolts",SKY,DSKY,400,430)
    body+=zone_label(700,330,2,"Cutting table","chalk + scissors",SUN,DSUN,700,440)
    body+=zone_label(1250,392,3,"Silai row","2 machines · karigar",TEAL,"#0E9B8F",1000,462)
    body+=zone_label(1250,612,4,"Fitting corner","mirror + parda",PURPLE,DPURPLE,1090,560)
    body+=zone_label(150,612,5,"Counter","udaar / wasoli",GREEN,DGREEN,400,640)
    body+=zone_label(700,866,6,"Khata desk","calculator + phone",CORAL,DCORAL,700,700)
    body+=T(700,950,"conceptual cutaway · roles and workflow verified in source",15.5,t["mut"],800,"middle",mono=True)
    return svg(1400,960,body,t,"Isometric cutaway of Darzi Khata shop: shelf, cutting table, sewing row, fitting corner, counter and khata desk, conceptual illustration")

def clock_face(x,y,hour,r=30):
    a=math.radians((hour%12)*30-90); b=math.radians(((hour%1)*360)-90)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF4"/><circle cx="{x}" cy="{y}" r="{r-4}" fill="none" stroke="{BROWN}" stroke-width="4"/>'
            f'<path d="M{x} {y} L{x+(r-13)*math.cos(a):.0f} {y+(r-13)*math.sin(a):.0f}" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<path d="M{x} {y} L{x+(r-9)*math.cos(b):.0f} {y+(r-9)*math.sin(b):.0f}" stroke="{CORAL}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="4" fill="{CORAL}"/>')
def day_in_shop():
    t=TH["dark"]
    panels=[
      ("Subah","shutter khula",9,"#FFE9A8","#8ED8FF",SUN),
      ("Grahak aaya","kapra laya",10,"#BDEBFF","#5EC8F2",SKY),
      ("Naap","10 fields",11,"#D9F99D","#7ED957",GREEN),
      ("Silai","machine chal pari",13,"#FFF3B0","#FFC800",SUN),
      ("Wasoli","khata update",16,"#FFD6A5","#FF9A5A",CORAL),
      ("Delivery","order ready ✓",18,"#FFC4C4","#CE82FF",PURPLE),
      ("Raat","shutter band",21,"#1B2A5E","#3B2A6E",SKY),
    ]
    body=scene_bg(t,1400,640)+header(t,"EK DIN DUKAAN MEIN · ILLUSTRATIVE DAY","Subah se raat, khata saath","A demo day in the shop — times illustrative, workflow from the app modules.")
    body+=f'<path d="M50 540 C 420 500, 980 570, 1350 528" fill="none" stroke="{t["line"]}" stroke-width="20" stroke-linecap="round" opacity=".5"/>'
    body+=f'<path d="M50 540 C 420 500, 980 570, 1350 528" fill="none" stroke="{CREAM}" stroke-width="4.5" stroke-dasharray="15 13" class="flow" opacity=".75"/>'
    for i,(title,sub,hour,c1,c2,acc) in enumerate(panels):
        x=40+i*192; cx=x+88
        body+=f'<g class="fade d{i%4}">'
        body+=card(t,x,224,176,344,26)
        body+=f'<defs><linearGradient id="sky{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
        body+=f'<rect x="{x+14}" y="238" width="148" height="190" rx="18" fill="url(#sky{i})"/>'
        # sun / moon arc position
        sx=x+42+i*16; sy=300-abs(i-3)*14
        if i<6:
            body+=f'<circle class="glowPulse" cx="{sx}" cy="{sy}" r="34" fill="url(#bulbGlow)"/><circle cx="{sx}" cy="{sy}" r="17" fill="{SUN}"/>'
        else:
            body+=f'<circle cx="{sx}" cy="{sy}" r="16" fill="#FFF6E9"/><circle cx="{sx+9}" cy="{sy-5}" r="13" fill="{c2}"/>'
            body+=sparkles([(x+40,262,3),(x+132,282,3),(x+96,252,2.6)])
        # mini shop front in panel
        body+=f'<rect x="{x+34}" y="330" width="108" height="84" rx="10" fill="#17332C"/>'
        body+=''.join(f'<path d="M{x+30+j*19} 330 h19 l3 16 h-22z" fill="{GREEN if j%2==0 else CREAM}"/>' for j in range(6))
        if i in (0,6):
            sh_y=348 if i==6 else 330
            body+=''.join(f'<rect x="{x+44}" y="{sh_y+k*11}" width="88" height="9" rx="4" fill="#94A3B8"/>' for k in range(4 if i==6 else 1))
            body+=T(cx,404,"OPEN" if i==0 else "BAND",15,GREEN if i==0 else CORAL,900,"middle",ls="1.5")
        elif i==1:
            body+=customer(cx-18,344,0.34)+shopping_bag(cx+52,388,0.55)
        elif i==2:
            body+=character(cx-34,340,0.36)+customer(cx+36,352,0.32)+tape_stretch(cx-6,372,cx+52,378)
        elif i==3:
            body+=karigar(cx-30,366,0.42)+machine(cx+24,386,0.38)
        elif i==4:
            body+=calculator(cx-34,382,0.52)+f'<g class="coinDrop"><circle cx="{cx+48}" cy="352" r="17" fill="{SUN}"/></g>'+T(cx+48,358,"Rs",12,"#7A5200",900,"middle")
        elif i==5:
            body+=shopping_bag(cx-36,378,0.78,GREEN)+mini_kurta(cx+42,362,TEAL,0.62)+speech(cx-66,286,"Ready ✓",GREEN,"left")
        body+=clock_face(cx,456,hour,27)
        body+=clay(x+22,490,132,40,acc,acc,20)+T(cx,516,title,16.5,"#fff",900,"middle")
        body+=T(cx,550,sub,13.5,t["mut"],800,"middle")
        if i<6:
            body+=f'<path d="M{x+178} 386 h7" stroke="{SUN}" stroke-width="6" stroke-linecap="round"/><path d="M{x+183} 379 l10 7 l-10 7z" fill="{SUN}"/>'
        body+="</g>"
    body+=cat(1336,600,0.55)+plant(36,612,0.6)
    body+=T(700,622,"grahak → naap → silai → wasoli → delivery · demo din, asal modules",16,t["mut"],800,"middle",mono=True)
    return svg(1400,640,body,t,"A day in the Darzi Khata shop from morning shutter to night closing, illustrative timeline")

# ---------- v6 showpieces ----------
def mini_screen(x,y,w,h,title,c,body_inner):
    s=f'<g filter="url(#sh)"><rect x="{x}" y="{y+8}" width="{w}" height="{h}" rx="34" fill="#1E3A34"/>'
    s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#24473E"/>'
    s+=f'<rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="27" fill="#F4FBF2"/>'
    s+=f'<path d="M{x+9} {y+36} a27 27 0 0 1 27-27 h{w-72} a27 27 0 0 1 27 27 v34 h-{w-18}z" fill="{c}"/>'
    s+=f'<rect x="{x+w/2-26}" y="{y+16}" width="52" height="8" rx="4" fill="#17332C" opacity=".5"/>'
    s+=T(x+w/2,y+56,title,17,"#fff",900,"middle")
    s+=body_inner
    # bottom nav dots+labels tiny but spaced
    tabs=["Home","Grahak","Orders","Khata","Report"]
    for i,lab in enumerate(tabs):
        cx=x+34+i*(w-68)/4
        s+=f'<circle cx="{cx:.0f}" cy="{y+h-42}" r="9" fill="{[GREEN,SKY,SUN,PURPLE,CORAL][i]}"/>'
        s+=T(cx,y+h-16,lab,9.5,"#5B6B63",800,"middle")
    return s+"</g>"

def app_screens():
    t=TH["dark"]; W,H=1400,760
    body=scene_bg(t,W,H)+header(t,"APP SCREENS · CONCEPTUAL UI","Paanch screens, poori dukaan","Five-tab PWA illustrated from verified modules — demo data, not live screenshots.",w=W)
    screens=[]
    # Home
    inner=""
    for i,(lab,val,c) in enumerate([("Aaj Ki Wasoli","Rs demo",GREEN),("Total Udaar","Rs demo",CORAL),("Ready Orders","demo",SUN)]):
        yy=300+i*74
        inner+=clay(0,0,0,0,GREEN,DGREEN,1) if False else ""
        inner+=f'<rect x="0" y="0" width="0" height="0" fill="none"/>'
    # build each screen with absolute coords via helper closure
    def row(x,y,w,lab,val,c):
        return clay(x+18,y,w-36,56,"#FFFFFF","#D8E2DC",16)+f'<circle cx="{x+46}" cy="{y+28}" r="15" fill="{c}"/>'+T(x+72,y+26,lab,14.5,INK,900)+T(x+72,y+46,val,12,"#7A8A80",700)
    def pillrow(x,y,w,lab,c):
        return clay(x+18,y,w-36,44,c,c,22)+T(x+w/2,y+29,lab,14,"#fff",900,"middle")
    specs=[]
    x0=52; w=232; y0=228; h=420
    # 1 Home
    b=row(x0,y0+92,w,"Aaj Ki Wasoli","Rs demo",GREEN)+row(x0,y0+160,w,"Total Udaar","Rs demo",CORAL)+row(x0,y0+228,w,"Ready Orders","demo count",SUN)
    specs.append((x0,"Home",GREEN,b,"dashboard.js"))
    # 2 Grahak
    x=x0+262; b=f'<rect x="{x+18}" y="{y0+92}" width="{w-36}" height="40" rx="20" fill="#fff"/><circle cx="{x+42}" cy="{y0+112}" r="8" fill="none" stroke="#7A8A80" stroke-width="3.4"/><path d="M{x+48} {y0+118} l7 7" stroke="#7A8A80" stroke-width="3.4" stroke-linecap="round"/>'+T(x+62,y0+119,"Grahak dhundo…",13,"#7A8A80",700)
    for i,(nm,bal,c) in enumerate([("Grahak A","udaar demo",CORAL),("Grahak B","clear ✓",GREEN),("Grahak C","udaar demo",SUN)]):
        b+=row(x,y0+146+i*68,w,nm,bal,c)
    specs.append((x,"Grahak",SKY,b,"customers.js"))
    # 3 Naap
    x=x0+524; b=""
    for i,f in enumerate(["lambai","chaati","kamar","kandha","bazoo","gala"]):
        yy=y0+88+i*42
        b+=clay(x+18,yy,w-36,34,"#FFFFFF","#D8E2DC",12)+T(x+32,yy+24,f,13.5,INK,800,mono=True)+T(x+w-32,yy+24,"demo",12,"#7A8A80",700,"end")
    b+=T(x+w/2,y0+88+6*42+20,"+ 4 more fields",13,"#5B6B63",900,"middle")
    specs.append((x,"Naap",SUN,b,"10 fields"))
    # 4 Orders
    x=x0+786; b=""
    for i,(st,c) in enumerate([("Pending",SKY),("Cutting",PURPLE),("Stitching",CORAL),("Finishing",SUN),("Ready",TEAL),("Delivered",GREEN)]):
        yy=y0+92+i*44
        b+=clay(x+18,yy,w-36,36,c,c,18)+f'<circle cx="{x+44}" cy="{yy+18}" r="13" fill="#FFFFFF"/>'+T(x+44,yy+24,str(i+1),14,c,900,"middle")+T(x+70,yy+24,st,14.5,"#fff",900)
    specs.append((x,"Orders",CORAL,b,"orders_v6.js"))
    # 5 Khata
    x=x0+1048; b=row(x,y0+92,w,"Udaar diya","Rs demo",CORAL)+row(x,y0+160,w,"Wasoli mili","Rs demo",GREEN)
    b+=clay(x+18,y0+236,w-36,64,"#17332C","#0B201B",16)+T(x+w/2,y0+262,"Balance",13,"#B9D8CE",800,"middle")+T(x+w/2,y0+288,"Rs demo",19,"#fff",900,"middle")
    b+=pillrow(x,y0+312,w,"WhatsApp reminder",GREEN)
    specs.append((x,"Khata",PURPLE,b,"khata.js"))
    for x,title,c,inner,cap in specs:
        body+=f'<g class="fade">{mini_screen(x,y0,w,h,title,c,inner)}</g>'
        body+=T(x+w/2,y0+h+34,cap,15,t["mut"],800,"middle",mono=True)
    body+=cat(1348,700,0.55)
    body+=T(W/2,730,"conceptual screens from verified modules · all values demo",16,t["mut"],800,"middle",mono=True)
    return svg(W,H,body,t,"Five conceptual app screens: Home, Grahak, Naap, Orders, Khata with demo data")

def whatsapp_flow():
    t=TH["dark"]; W,H=1200,700
    body=scene_bg(t,W,H)+header(t,"WHATSAPP FLOW · wa.me","Ping gaya, grahak khush","Order-ready and udaar reminders via wa.me links — demo chat, masked number.")
    # phone chat center
    x,y,w,h=380,222,440,420
    body+=f'<g filter="url(#sh)"><rect x="{x}" y="{y+8}" width="{w}" height="{h}" rx="38" fill="#1E3A34"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="38" fill="#24473E"/><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="30" fill="#E7F6E3"/></g>'
    body+=f'<path d="M{x+10} {y+40} a30 30 0 0 1 30-30 h{w-80} a30 30 0 0 1 30 30 v36 h-{w-20}z" fill="#075E54"/>'
    body+=f'<circle cx="{x+52}" cy="{y+46}" r="20" fill="{PURPLE}"/>'+T(x+52,y+53,"G",17,"#fff",900,"middle")
    body+=T(x+84,y+42,"Grahak (demo)",17,"#fff",900)+T(x+84,y+64,"03xx-xxxxxxx · masked",13,"#C8E6C9",700,mono=True)
    def bubble(bx,by,bw,lines,mine):
        fill="#DCF8C6" if mine else "#FFFFFF"
        s=f'<g class="fade" filter="url(#sh)"><rect x="{bx}" y="{by}" width="{bw}" height="{34+len(lines)*22}" rx="16" fill="{fill}"/></g>'
        for i,ln in enumerate(lines): s+=T(bx+16,by+28+i*22,ln,15,INK,700)
        if mine: s+=T(bx+bw-14,by+24+len(lines)*22,"✓✓",13,SKY,900,"end")
        return s
    body+=bubble(x+170,y+96,240,["Assalamualaikum!","Aap ka order ready hai ✓","Darzi Khata (demo)"],True)
    body+=bubble(x+30,y+196,210,["Walaikum assalam!","Kal le jaunga, shukriya"],False)
    body+=bubble(x+170,y+272,240,["Udaar reminder (demo):","balance Rs demo","wasoli jab asani ho"],True)
    body+=f'<rect x="{x+24}" y="{y+h-58}" width="{w-110}" height="40" rx="20" fill="#fff"/>'+T(x+44,y+h-32,"Message likho… (demo)",13.5,"#7A8A80",700)
    body+=f'<circle cx="{x+w-48}" cy="{y+h-38}" r="21" fill="{GREEN}"/><path d="M{x+w-56} {y+h-38} h14 M{x+w-48} {y+h-46} l9 8 l-9 8" stroke="#fff" stroke-width="3.6" fill="none" stroke-linecap="round"/>'
    # side characters + link card
    body+=character(190,430,0.72)+speech(70,300,"Order ready ✓",GREEN)
    body+=customer(1006,446,0.66)+speech(900,320,"Kal aa raha hoon",PURPLE)
    body+=clay(856,560,300,64,"#17332C","#0B201B",18)+T(1006,588,"wa.me/92… (demo link)",16,"#fff",900,"middle",mono=True)+T(1006,610,"0… number → 92… format",13,"#B9D8CE",700,"middle")
    body+=clay(52,560,276,64,GREEN,DGREEN,18)+T(190,588,"tel: call bhi hai",17,"#fff",900,"middle")+T(190,610,"customers.js quick action",13,"#E9FFD9",700,"middle")
    body+=T(W/2,676,"demo conversation · no real number, no real customer",16,t["mut"],800,"middle",mono=True)
    return svg(W,H,body,t,"WhatsApp demo chat: order ready and udaar reminder with masked number")

def receipt_closeup():
    t=TH["dark"]; W,H=1200,720
    body=scene_bg(t,W,H)+header(t,"RECEIPT CLOSE-UP · receipt.js","80mm ki parchi, bara scene","Thermal receipt popup via window.printOrderReceipt — every amount demo.")
    # printer base
    body+=f'<g filter="url(#sh)"><rect x="360" y="560" width="480" height="86" rx="24" fill="#334155"/><rect x="360" y="560" width="480" height="20" rx="10" fill="#475569"/><rect x="430" y="540" width="340" height="30" rx="12" fill="#1E293B"/><circle cx="788" cy="604" r="10" fill="{GREEN}"/></g>'
    body+=T(600,620,"thermal printer · demo",16,"#CBD5E1",800,"middle")
    # giant receipt curling
    body+=f'''<g class="fade" filter="url(#sh)"><path d="M452 548 V286 q0-34 34-40 q114-18 228 0 q34 6 34 40 v262 l-24 18-24-18-25 18-25-18-25 18-25-18-25 18-25-18-24 18-24-18-25 18-25-18z" fill="#FFFDF4"/>
    <path d="M452 268 q148-22 296 0" fill="none" stroke="#E8DCC2" stroke-width="5"/></g>'''
    body+=T(600,300,"DARZI KHATA",27,INK,900,"middle",ls="1")+T(600,328,"80mm · demo receipt",15,"#7A8A80",800,"middle")
    body+=f'<path d="M486 344 h228" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>'
    rows=[("Order (demo)","Rs demo"),("Silai","Rs demo"),("Kapra (shop cloth)","Rs demo"),("Advance wasoli","Rs demo"),("Baqi udaar","Rs demo")]
    for i,(a,b) in enumerate(rows):
        yy=376+i*34
        body+=T(492,yy,a,16,INK,700)+T(708,yy,b,16,INK,900,"end",mono=True)
        body+=f'<path d="M492 {yy+10} h216" stroke="#E3D9C4" stroke-width="2.4"/>'
    body+=''.join(f'<rect x="{512+j*11}" y="518" width="{3 if j%3 else 6}" height="24" fill="{INK}"/>' for j in range(16))
    # stamp
    body+=f'<g transform="translate(802,516) rotate(-14)"><rect x="-86" y="-30" width="172" height="60" rx="12" fill="none" stroke="{GREEN}" stroke-width="6" opacity=".9"/></g>'
    body+=f'<g transform="translate(802,516) rotate(-14)">'+T(0,8,"PAID · DEMO",22,DGREEN,900,"middle",ls="1")+"</g>"
    # scissors cut line + coins + character
    body+=f'<path d="M120 330 h300" stroke="{CORAL}" stroke-width="4" stroke-dasharray="12 9" class="flow"/>'+scissors(108,330,0.9,0)
    body+=T(270,308,"yahan se kaato ✂ demo",15,t["mut"],900,"middle")
    for i,(cx,cy) in enumerate([(196,520),(262,566),(150,584)]):
        body+=f'<g class="float" style="animation-delay:{i*.3}s"><circle cx="{cx}" cy="{cy+5}" r="30" fill="{DSUN}"/><circle cx="{cx}" cy="{cy}" r="30" fill="{SUN}"/><circle cx="{cx}" cy="{cy}" r="21" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3"/></g>'+T(cx,cy+7,"Rs",16,"#7A5200",900,"middle")
    body+=character(1002,430,0.7)+speech(884,300,"Parchi ready ✓",GREEN)
    body+=chai_cup(934,600,0.9)+cat(1046,636,0.62)
    body+=T(W/2,694,"placeholder shop details in receipt.js are a known gap — see README",16,t["mut"],800,"middle",mono=True)
    return svg(W,H,body,t,"Giant 80mm thermal receipt with demo lines, barcode and PAID demo stamp")

def eid_rush():
    t=TH["dark"]; W,H=1400,720
    body=scene_bg(t,W,H)+header(t,"EID RUSH · ILLUSTRATIVE SCENE","Eid aa gayi, machine garam","Season rush illustrated from the order pipeline — demo board, no real orders.",w=W)
    # order board
    body+=card(t,64,232,360,360,28)+T(244,282,"ORDER BOARD · demo",19,t["ink"],900,"middle")
    for i,(st,c) in enumerate([("Pending",SKY),("Cutting",PURPLE),("Stitching",CORAL),("Finishing",SUN),("Ready",TEAL),("Delivered",GREEN)]):
        yy=306+i*44
        body+=clay(92,yy,304,36,c,c,18)+T(116,yy+24,st,15,"#fff",900)+T(372,yy+24,"demo",13,"#fff",800,"end")
    body+=calendar(500,330,1.15)+T(516,428,"countdown · demo",15,t["mut"],900,"middle")
    # queue of grahak
    for i,(qx,qs) in enumerate([(640,0.62),(790,0.58),(930,0.54)]):
        body+=customer(qx,470,qs)
    body+=T(786,624,"grahak queue · demo",16,t["mut"],900,"middle")
    body+=speech(600,300,"Mera suit Eid se pehle!",CORAL)
    # karigars fast
    body+=karigar(1086,430,0.66)+machine(1186,466,0.66)
    body+=karigar(1086,566,0.58)+machine(1176,596,0.58)
    for i in range(4):
        body+=f'<path d="M{1010+i*8} {420+i*38} h44" stroke="{SUN}" stroke-width="5" stroke-linecap="round" class="flow"/>'
    body+=T(1140,352,"silai full speed",17,t["ink"],900,"middle")
    # chai tray
    body+=f'<rect x="452" y="540" width="150" height="16" rx="8" fill="url(#wood)"/>'+chai_cup(492,512,0.72)+chai_cup(556,512,0.72)
    body+=character(300,606,0.40)+cat(1280,660,0.6)
    body+=T(W/2,696,"illustrative rush · stages verified in orders_v6.js",16,t["mut"],800,"middle",mono=True)
    return svg(W,H,body,t,"Eid rush scene: order board, customer queue, karigars sewing fast, demo calendar")

def tech_stack():
    t=TH["dark"]; W,H=1200,680
    body=scene_bg(t,W,H)+header(t,"TECH STACK · VERIFIED","Clay bricks, asal stack","Only technologies verified in the repository — no invented tools.")
    bricks=[("HTML","index.html shell",CORAL,DCORAL),("CSS","Claymorphism UI",SKY,DSKY),("JavaScript","88.0% · modules",SUN,DSUN),
            ("Supabase","PostgreSQL backend",GREEN,DGREEN),("PLpgSQL","balance triggers",TEAL,"#0E9B8F"),("PWA","manifest + sw.js",PURPLE,DPURPLE),
            ("Vercel","SPA rewrites",INK,"#222222"),("WhatsApp","wa.me + tel: links",GREEN,DGREEN)]
    for i,(name,role,c,e) in enumerate(bricks):
        x=64+(i%4)*272; y=238+(i//4)*176
        body+=f'<g class="fade d{i%3}">'+clay(x,y,248,148,c,e,26)
        body+=f'<path d="M{x+18} {y+76} h212" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>'
        body+=T(x+124,y+62,name,27,"#fff",900,"middle")+T(x+124,y+104,role,15.5,"#fff",800,"middle")
        body+=button4(x+36,y+30,SUN,13)+button4(x+212,y+30,SUN,13)+"</g>"
    body+=character(112,584,0.38)+customer(1088,596,0.36)+spool(600,606,PURPLE,0.8)
    body+=T(W/2,650,"zero build step · CDN: @supabase/supabase-js@2 + Google Fonts",16,t["mut"],800,"middle",mono=True)
    return svg(W,H,body,t,"Verified tech stack clay bricks: HTML CSS JavaScript Supabase PLpgSQL PWA Vercel WhatsApp")

def glossary():
    t=TH["dark"]; W,H=1200,700
    body=scene_bg(t,W,H)+header(t,"GLOSSARY · ROMAN URDU","Dukaan ki zubaan, asaan","The words the app actually uses — with plain-English meanings.")
    words=[("Grahak","customer",SKY,DSKY),("Naap","measurements",SUN,DSUN),("Udaar","credit given",CORAL,DCORAL),("Wasoli","payment received",GREEN,DGREEN),
           ("Karigar","tailor / worker",TEAL,"#0E9B8F"),("Tankhwah","salary payment",PURPLE,DPURPLE),("Peshgi","advance payment",SKY,DSKY),("Khata","ledger book",GREEN,DGREEN)]
    for i,(w_,mean,c,e) in enumerate(words):
        x=64+(i%4)*272; y=238+(i//4)*188
        body+=f'<g class="fade d{i%3}">'+card(t,x,y,248,160,26)
        body+=clay(x+54,y+22,140,48,c,e,24)+T(x+124,y+54,w_,20,"#fff",900,"middle")
        body+=T(x+124,y+106,mean,17,t["ink"],800,"middle")
        body+=T(x+124,y+134,"app term ✓",13,t["mut"],700,"middle",mono=True)+"</g>"
    body+=T(W/2,660,"terms verified in source modules · tankhwah/peshgi in karigars.js",16,t["mut"],800,"middle",mono=True)
    return svg(W,H,body,t,"Roman Urdu glossary: Grahak Naap Udaar Wasoli Karigar Tankhwah Peshgi Khata")

def roadmap():
    t=TH["dark"]; W,H=1400,680
    body=scene_bg(t,W,H)+header(t,"ROADMAP · HONEST GAPS AS STOPS","Aglay stitches, saaf saaf","Known gaps from the README as roadmap stops — no dates, no invented promises.",w=W)
    stops=[("Restore","js/app.js bootstrap",CORAL,DCORAL),("Align paths","css/ + js/ folders",SUN,DSUN),
           ("Route fix","/grahak/new ek hi",SKY,DSKY),("RLS harden","Supabase policies",PURPLE,DPURPLE),
           ("Receipt settings","real shop details",TEAL,"#0E9B8F"),("Tests","module checks",GREEN,DGREEN)]
    body+=f'<path d="M80 470 C 380 380, 700 540, 1020 450 S 1280 410, 1330 460" fill="none" stroke="{t["line"]}" stroke-width="30" stroke-linecap="round" opacity=".55"/>'
    body+=f'<path d="M80 470 C 380 380, 700 540, 1020 450 S 1280 410, 1330 460" fill="none" stroke="{CREAM}" stroke-width="6" stroke-dasharray="18 15" class="flow" opacity=".85"/>'
    for i,(title,sub,c,e) in enumerate(stops):
        x=110+i*212; y=300 if i%2==0 else 486
        body+=f'<g class="fade d{i%3}">'+card(t,x-96,y,192,118,24)+badge_num(x,y+2,i+1,c,e)
        body+=T(x,y+52,title,19,t["ink"],900,"middle")+T(x,y+78,sub,13.5,t["mut"],700,"middle",mono=True)
        body+=f'<path d="M{x} {y+118 if i%2==0 else y} V{452 if i%2==0 else 470}" stroke="{c}" stroke-width="4" stroke-dasharray="7 6" class="flow"/>'
        body+="</g>"
    body+=f'<g class="walk">{character(1324,566,0.38)}</g>'+cat(90,610,0.6)
    body+=T(W/2,650,"stops taken from Known Repository Gaps · order is illustrative",16,t["mut"],800,"middle",mono=True)
    return svg(W,H,body,t,"Roadmap stitched road: restore bootstrap, align paths, route fix, RLS, receipt settings, tests")


if __name__=="__main__":
    for theme in ("dark","light"):
        save(f"docs/assets/branding/hero-{theme}.svg",hero(theme))
        save(f"docs/assets/branding/hero-mobile-{theme}.svg",hero(theme,mobile=True))
    save("docs/assets/diagrams/at-a-glance.svg",at_a_glance())
    save("docs/assets/diagrams/features.svg",features())
    save("docs/assets/diagrams/order-journey.svg",order_journey())
    save("docs/assets/animations/pipeline-demo.svg",order_journey())
    save("docs/assets/diagrams/khata-ledger.svg",khata())
    save("docs/assets/diagrams/measurements.svg",measurements())
    save("docs/assets/diagrams/architecture.svg",architecture())
    save("docs/assets/diagrams/data-flow.svg",data_flow())
    save("docs/assets/diagrams/database-er.svg",er())
    save("docs/assets/charts/stats.svg",stats())
    save("docs/assets/diagrams/terminal.svg",terminal())
    save("docs/assets/decorations/divider.svg",divider())
    save("docs/assets/decorations/footer.svg",footer())
    save("docs/assets/branding/shopfront.svg",shopfront())
    save("docs/assets/diagrams/character-cards.svg",character_cards())
    save("docs/assets/diagrams/isometric-shop.svg",isometric_shop())
    save("docs/assets/diagrams/day-in-shop.svg",day_in_shop())
    save("docs/assets/diagrams/app-screens.svg",app_screens())
    save("docs/assets/diagrams/whatsapp-flow.svg",whatsapp_flow())
    save("docs/assets/diagrams/receipt-closeup.svg",receipt_closeup())
    save("docs/assets/diagrams/eid-rush.svg",eid_rush())
    save("docs/assets/diagrams/tech-stack.svg",tech_stack())
    save("docs/assets/diagrams/glossary.svg",glossary())
    save("docs/assets/diagrams/roadmap.svg",roadmap())
