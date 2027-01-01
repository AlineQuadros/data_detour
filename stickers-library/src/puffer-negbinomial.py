"""Pufferfish mascot for the Negative Binomial: the Poisson fish, puffed up.
Same average, more variance. Run to write the SVG, then render it to a transparent PNG."""
import math, os
INK="#1a1a1a"; CREAM="#fbf1e1"; ORANGE="#ff6b1a"; BLUE="#1f4fd8"; PEACH="#ffb56b"
W,H=620,500
CX,CY,R=300,258,158
out=[]; a=out.append
f=lambda v:f"{v:.1f}"
pol=lambda d,r:(CX+r*math.cos(math.radians(d)),CY+r*math.sin(math.radians(d)))
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
a(f'''<defs>
<filter id="grain" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
 <feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="7" result="n"/>
 <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.1  0 0 0 0 0.08  0 0 0 0 0.06  0 0 0 -3.2 1.95" result="dots"/>
 <feComposite in="dots" in2="SourceAlpha" operator="in" result="d2"/>
 <feComponentTransfer in="d2" result="d3"><feFuncA type="linear" slope="0.35"/></feComponentTransfer>
 <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="d3"/></feMerge>
</filter>
<clipPath id="body"><circle cx="{CX}" cy="{CY}" r="{R}"/></clipPath>
</defs>''')
a('<g filter="url(#grain)" stroke-linejoin="round" stroke-linecap="round">')
# tail, behind the body
a(f'<path d="M160,262 C118,248 84,206 40,196 C58,226 62,246 56,264 C62,284 56,308 38,338 C84,328 120,286 160,272 Z" fill="{INK}" stroke="{INK}" stroke-width="6"/>')
for y,y2 in ((222,250),(264,264),(310,278)):
    a(f'<path d="M72,{y} L128,{y2}" stroke="{ORANGE}" stroke-width="4"/>')
# spines all the way round, leaving gaps for the tail
for d in range(0,360,15):
    if 165<=d<=195: continue
    L=R+(40 if d%30 else 52)
    x,y=pol(d,L); x1,y1=pol(d-5.5,R-4); x2,y2=pol(d+5.5,R-4)
    a(f'<path d="M{f(x1)},{f(y1)} L{f(x)},{f(y)} L{f(x2)},{f(y2)} Z" fill="{BLUE if d%30 else INK}" stroke="{INK}" stroke-width="5"/>')
# body with a cream belly
a(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{ORANGE}"/>')
a(f'<g clip-path="url(#body)"><path d="M120,300 C200,352 400,352 480,290 L480,440 L120,440 Z" fill="{CREAM}"/>')
for x,y in ((190,188),(222,150),(178,236),(232,212),(262,118),(214,262)):
    a(f'<path d="M{x-12},{y} q12,15 24,0" fill="none" stroke="{PEACH}" stroke-width="5"/>')
for x,y in ((216,358),(262,378),(310,386),(358,374),(402,350),(286,350),(336,350)):
    a(f'<path d="M{x-5},{y+5} L{x},{y-7} L{x+5},{y+5}" fill="none" stroke="{INK}" stroke-width="4"/>')
a('</g>')
a(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="8"/>')
# side fin
a(f'<path d="M214,284 C176,276 152,300 150,336 C184,344 216,328 226,300 Z" fill="{INK}" stroke="{INK}" stroke-width="6"/>')
a(f'<path d="M206,296 L172,322 M214,304 L190,328" stroke="{ORANGE}" stroke-width="4"/>')
# glasses and eyes, both looking at the bursty counts on the right
for x,y,r in ((318,214,44),(408,208,37)):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" stroke="{INK}" stroke-width="10"/>')
    a(f'<circle cx="{x+9}" cy="{y-2}" r="{r*.42:.1f}" fill="{INK}"/><circle cx="{x+15}" cy="{y-9}" r="5.5" fill="#fff"/>')
a(f'<path d="M363,210 q5,-7 9,0" fill="none" stroke="{INK}" stroke-width="8"/>')
# puffed cheeks and a small held-breath mouth
a(f'<ellipse cx="312" cy="284" rx="20" ry="11" fill="{PEACH}"/><ellipse cx="426" cy="268" rx="14" ry="10" fill="{PEACH}"/>')
a(f'<ellipse cx="376" cy="282" rx="17" ry="13" fill="{INK}"/><ellipse cx="376" cy="283" rx="7" ry="5" fill="{ORANGE}"/>')
# bubbles in bursts: two alone, then a cluster
for x,y,r in ((520,300,9),(548,206,8),(560,92,20),(594,62,13),(586,118,11),(548,50,10),(528,104,8)):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" stroke="{BLUE}" stroke-width="6"/>')
a('</g></svg>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"puffer-negbinomial.svg"),"w").write("\n".join(out))
