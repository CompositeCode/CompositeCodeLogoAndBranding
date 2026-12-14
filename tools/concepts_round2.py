import math, json, os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concepts_round1.py')).read()
exec(src[:src.index('boards={}')])
SLATE="#2a5576"; MINT="#7cc9b8"

def sqpath(a,endx):
    rc=a*0.38; c=60
    return (f"M {c+endx} {c-a} L {c-a+rc} {c-a} A {rc} {rc} 0 0 0 {c-a} {c-a+rc} "
            f"L {c-a} {c+a-rc} A {rc} {rc} 0 0 0 {c-a+rc} {c+a} L {c+endx} {c+a}")
def squared(uid):
    return "".join(f'<path d="{sqpath(a,e)}" fill="none" stroke="{col}" stroke-width="10"></path>'
                   for a,e,col in [(46,40,NAVY),(33,26,TEAL),(20,12,AMBER)])

def blockc(uid):
    b=[(8,8,38,104,8,NAVY),(50,8,42,36,6,TEAL),(96,8,16,36,4,MINT),(50,76,36,36,6,SLATE),(90,76,22,36,4,AMBER)]
    return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"></rect>' for x,y,w,h,r,c in b)

def recursive(uid):
    out=""; edge=52; w=14.0
    for a,col in [(38,NAVY),(48,TEAL),(58,SLATE),(68,AMBER)]:
        r=edge-w/2
        out+=f'<path d="{carc(60,60,round(r,2),a)}" fill="none" stroke="{col}" stroke-width="{w:.2f}"></path>'
        edge=r-w/2-3; w/=1.618
    return out

def carved(uid):
    return (f'<defs><mask id="cm{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="120" height="120">'
            f'<rect x="0" y="0" width="120" height="120" fill="#fff"></rect>'
            f'<path d="{carc(60,60,40,42)}" fill="none" stroke="#000" stroke-width="6"></path>'
            f'<path d="{carc(60,60,24,54)}" fill="none" stroke="#000" stroke-width="6"></path></mask></defs>'
            f'<g mask="url(#cm{uid})">{treemap(uid)}</g>')

def sector(r0,r1,t0,t1,gap):
    span=280; base=-40
    a0=base-t0*span; a1=base-t1*span
    g0=math.degrees(gap/2/r0); g1=math.degrees(gap/2/r1)
    if t0>0: a0o,a0i=a0-g1,a0-g0
    else: a0o=a0i=a0
    if t1<1: a1o,a1i=a1+g1,a1+g0
    else: a1o=a1i=a1
    large=1 if abs(a1o-a0o)>180 else 0
    return (f"M {pt(60,60,r1,a0o)} A {r1} {r1} 0 {large} 0 {pt(60,60,r1,a1o)} "
            f"L {pt(60,60,r0,a1i)} A {r0} {r0} 0 {large} 1 {pt(60,60,r0,a0i)} Z")
def sunburst(uid):
    segs=[(16,28,0,1,NAVY),
          (31,42,0,.62,TEAL),(31,42,.62,1,SLATE),
          (45,54,0,.38,NAVY),(45,54,.38,.62,MINT),(45,54,.62,.86,TEAL),(45,54,.86,1,AMBER)]
    return "".join(f'<path d="{sector(r0,r1,t0,t1,3)}" fill="{c}"></path>' for r0,r1,t0,t1,c in segs)

def core(uid):
    out="".join(f'<path d="{carc(60,60,r,a)}" fill="none" stroke="{c}" stroke-width="10"></path>' for r,a,c in [(46,38,NAVY),(33,50,TEAL)])
    b=[(41,41,22,38,4,AMBER),(66,41,13,19,3,MINT),(66,63,13,16,3,SLATE)]
    return out+"".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"></rect>' for x,y,w,h,r,c in b)

MESH=[
 ("Mesh1-SquaredPly.dc.html","A","Squared Ply","Ply bent to the treemap grid",squared,
  "The three plies keep their layering and staggered ends, but follow the treemap's rounded-rectangle geometry. Same idea as Ply, with a squarer, more structural feel that sits better next to app icons."),
 ("Mesh2-BlockC.dc.html","B","Block C","Treemap tiles that spell C",blockc,
  "The treemap's subdivided tiles, rearranged so the composition itself forms a C. Big container block at the spine, smaller parts toward the open end, ending in the amber leaf."),
 ("Mesh3-RecursivePly.dc.html","C","Recursive Ply","Each ply a golden step thinner",recursive,
  "Four plies, each one 1/φ the weight of the one outside it — the treemap's recursive subdivision applied to the layers themselves. Reads as Ply at small sizes; the recursion shows up close."),
 ("Mesh4-CarvedTile.dc.html","D","Carved Tile","Treemap with ply grooves",carved,
  "The treemap square kept whole, with two C-shaped plies routed through it as grooves. The tiles are the components; the grooves are the layers running across all of them."),
 ("Mesh5-Sunburst.dc.html","E","Sunburst","A treemap wrapped into a C",sunburst,
  "A sunburst is a treemap in polar form: each ring is one level of the hierarchy, each segment a child of the one inside it. Here the rings are the plies, and the hierarchy opens into a C."),
 ("Mesh6-Core.dc.html","F","Core","Plies wrapped around components",core,
  "Two plies form the C, and in place of the inner ply sits a small treemap tile: the layers of the system wrapped around its composed parts. The amber core block stays the focal point at any size."),
]

ROOT2=os.path.dirname(os.path.abspath(__file__))+"/project"
idx=json.load(open(f"{ROOT2}/canvas.json"))
row0=1280
for i,c in enumerate(MESH):
    f=c[0]
    idx["boards"][f]={"x":(i%3)*(W+80),"y":row0+(i//3)*(H+120),"w":W,"h":H,"title":f"{c[1]} {c[2]}"}
    if f not in idx["order"]: idx["order"].append(f)
    open(f"{ROOT2}/{f}","w").write(board(*c))
idx["notes"]["round2"]={"x":0,"y":row0-300,"text":"Round 2 — Ply × Treemap","kind":"title1","maxW":3*W+2*80}
json.dump(idx,open(f"{ROOT2}/canvas.json","w"),indent=1)

# preview
import re
svgs=[re.search(r'<svg viewBox="0 0 120 120" width="300".*?</svg>',open(f"{ROOT2}/{c[0]}").read(),re.S).group(0) for c in MESH]
body="".join(f'<g transform="translate({i*140+10} 10)"><rect width="120" height="120" fill="#fff"/>'+re.sub(r'^<svg[^>]*>|</svg>$','',s)+'</g>' for i,s in enumerate(svgs))
body+="".join(f'<g transform="translate({i*140+10+48} 148) scale(0.2)"><rect width="120" height="120" fill="#fff"/>'+re.sub(r'^<svg[^>]*>|</svg>$','',s).replace('id="','id="s').replace('url(#','url(#s')+'</g>' for i,s in enumerate(svgs))
open("preview2.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 180" width="1700" height="360"><rect width="850" height="180" fill="#0d1117"/>{body}</svg>')
