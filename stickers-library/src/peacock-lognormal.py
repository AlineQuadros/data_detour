import math, numpy as np
INK="#1a1a1a"; CREAM="#fbf1e1"; ORANGE="#ff6b1a"; BLUE="#1f4fd8"; LBLUE="#5d86f0"; PEACH="#ffb56b"
W,H=640,440
BASE=400
O=(215,360)               # where the tail fans from
# log-normal outline of the tail: x from 215 to 630
xs=np.linspace(0.02,6.0,240)
sg,sc=0.6,2.0
pdf=np.exp(-(np.log(xs/sc))**2/(2*sg*sg))/(xs*sg*np.sqrt(2*np.pi))
X0,X1=205,630
px=X0+(xs-xs[0])/(xs[-1]-xs[0])*(X1-X0)
py=BASE-8-pdf/pdf.max()*320
seg=np.hypot(np.diff(px),np.diff(py)); cum=np.concatenate([[0],np.cumsum(seg)]); cum/=cum[-1]
def curve_pt(t):  # t in [0,1] along x
    i=t*(len(px)-1); j=int(min(i,len(px)-2)); f=i-j
    return (px[j]*(1-f)+px[j+1]*f, py[j]*(1-f)+py[j+1]*f)
f=lambda v:f"{v:.1f}"
out=[]
a=out.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
a('''<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="7" result="n"/>
 <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.1  0 0 0 0 0.08  0 0 0 0 0.06  0 0 0 -3.2 1.95" result="dots"/>
 <feComposite in="dots" in2="SourceAlpha" operator="in" result="d2"/>
 <feComponentTransfer in="d2" result="d3"><feFuncA type="linear" slope="0.35"/></feComponentTransfer>
 <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="d3"/></feMerge>
</filter>
<clipPath id="cut"><rect x="0" y="0" width="640" height="402"/></clipPath>
</defs>''')
a('<g clip-path="url(#cut)" filter="url(#grain)" stroke-linejoin="round" stroke-linecap="round">')
# background blue disc
a(f'<circle cx="128" cy="250" r="118" fill="{ORANGE}"/>')
# tail silhouette
pts=" ".join(f"{f(x)},{f(y)}" for x,y in zip(px,py))
a(f'<path d="M{f(O[0]-20)},{BASE+5} L{pts} L{f(X1)},{BASE+5} Z" fill="{INK}" stroke="{INK}" stroke-width="8"/>')
# feathers: shafts + eyespots
tips=[]
ts=[float(np.interp(u,cum,np.linspace(0,1,len(px)))) for u in np.linspace(0.13,0.965,10)]
for k,t in enumerate(ts):
    x,y=curve_pt(t)
    # pull eyespot a little toward origin
    dx,dy=x-O[0],y-O[1]; d=math.hypot(dx,dy)
    r=max(11,min(25,0.115*d))
    ex,ey=x-dx/d*r*0.35,y-dy/d*r*0.35
    if ey>BASE-6: ey=BASE-6
    tips.append((ex,ey,r,dx/d,dy/d))
# shafts
for ex,ey,r,ux,uy in tips:
    a(f'<path d="M{O[0]},{O[1]} L{f(ex)},{f(ey)}" stroke="{CREAM}" stroke-width="3" opacity=".9"/>')
    # barbs
    L=math.hypot(ex-O[0],ey-O[1])
    for s in np.arange(0.35,0.92,0.09):
        cx,cy=O[0]+(ex-O[0])*s,O[1]+(ey-O[1])*s
        bl=6+10*s
        for sg in (1,-1):
            nx,ny=-uy*sg,ux*sg
            a(f'<path d="M{f(cx)},{f(cy)} l{f(nx*bl+ux*bl*.8)},{f(ny*bl+uy*bl*.8)}" stroke="{CREAM}" stroke-width="1.6" opacity=".55"/>')
# eyespots (inner row smaller)
for ex,ey,r,ux,uy in tips:
    ix,iy=O[0]+(ex-O[0])*0.58,O[1]+(ey-O[1])*0.58
    ri=r*0.5
    if iy<BASE-14:
        a(f'<ellipse cx="{f(ix)}" cy="{f(iy)}" rx="{f(ri)}" ry="{f(ri*0.82)}" fill="{ORANGE}" stroke="{INK}" stroke-width="3"/>')
        a(f'<circle cx="{f(ix)}" cy="{f(iy)}" r="{f(ri*0.45)}" fill="{BLUE}"/>')
for ex,ey,r,ux,uy in tips:
    ang=math.degrees(math.atan2(uy,ux))
    a(f'<g transform="translate({f(ex)},{f(ey)}) rotate({f(ang)})">')
    a(f'<ellipse rx="{f(r*1.12)}" ry="{f(r)}" fill="{CREAM}" stroke="{INK}" stroke-width="4.5"/>')
    a(f'<ellipse cx="{f(-r*.12)}" rx="{f(r*.78)}" ry="{f(r*.7)}" fill="{ORANGE}"/>')
    a(f'<ellipse cx="{f(-r*.2)}" rx="{f(r*.5)}" ry="{f(r*.46)}" fill="{BLUE}"/>')
    a(f'<ellipse cx="{f(-r*.26)}" rx="{f(r*.24)}" ry="{f(r*.24)}" fill="{INK}"/>')
    a('</g>')
# orange accent ticks top-left
for (x1,y1,x2,y2) in [(60,96,38,80),(76,76,64,52),(98,66,98,40)]:
    a(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{ORANGE}" stroke-width="7"/>')
# body
a(f'''<path d="M101.8,179 C80,240 74,330 92,405 L262,405 C272,330 250,250 202.2,179 L152,140 Z" fill="{BLUE}" stroke="{INK}" stroke-width="7"/>''')
for (cx,cy) in [(120,300),(146,318),(118,342),(144,362),(116,384),(170,340),(168,384)]:
    a(f'<path d="M{cx-11},{cy} q11,13 22,0" fill="none" stroke="{LBLUE}" stroke-width="3.5"/>')
a(f'''<path d="M196,262 C246,282 262,330 256,405 L192,405 C180,350 176,300 196,262 Z" fill="{INK}" stroke="{INK}" stroke-width="6"/>''')
for (cx,cy) in [(212,300),(226,330),(214,356),(234,372),(214,390)]:
    a(f'<path d="M{cx-11},{cy} q11,13 22,0" fill="none" stroke="{CREAM}" stroke-width="3.5"/>')
a(f'<circle cx="152" cy="150" r="58" fill="{BLUE}"/>')
a(f'<path d="M101.8,179 A58,58 0 1 1 202.2,179" fill="none" stroke="{INK}" stroke-width="7"/>')
# crest
for (x2,y2) in [(124,52),(150,42),(178,50)]:
    a(f'<path d="M152,96 Q{(152+x2)/2-3},{(96+y2)/2} {x2},{y2}" fill="none" stroke="{INK}" stroke-width="4"/>')
    a(f'<ellipse cx="{x2}" cy="{y2-6}" rx="7" ry="9" fill="{ORANGE}" stroke="{INK}" stroke-width="3.5"/>')
    a(f'<circle cx="{x2}" cy="{y2-5}" r="3" fill="{BLUE}"/>')
# face
a(f'<ellipse cx="130" cy="146" rx="22" ry="20" fill="{CREAM}"/>')
a(f'<ellipse cx="176" cy="146" rx="21" ry="20" fill="{CREAM}"/>')
a(f'<circle cx="130" cy="146" r="21" fill="none" stroke="{INK}" stroke-width="6"/>')
a(f'<circle cx="176" cy="146" r="21" fill="none" stroke="{INK}" stroke-width="6"/>')
a(f'<path d="M150,143 q3,-6 6,0" fill="none" stroke="{INK}" stroke-width="5"/>')
a(f'<circle cx="134" cy="148" r="8" fill="{INK}"/><circle cx="137" cy="144.5" r="2.8" fill="#fff"/>')
a(f'<circle cx="172" cy="148" r="8" fill="{INK}"/><circle cx="175" cy="144.5" r="2.8" fill="#fff"/>')
a(f'<path d="M145,166 L161,166 L153,184 Z" fill="{ORANGE}" stroke="{INK}" stroke-width="4"/>')
# cheeks
a(f'<ellipse cx="112" cy="176" rx="9" ry="5" fill="{PEACH}" opacity=".85"/>')
a(f'<ellipse cx="194" cy="176" rx="9" ry="5" fill="{PEACH}" opacity=".85"/>')
a('</g></svg>')
import sys, os
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"peacock-lognormal.svg"),"w").write("\n".join(out))
