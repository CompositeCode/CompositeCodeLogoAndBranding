import math, json, os
ROOT=os.path.dirname(os.path.abspath(__file__))+"/project"
NAVY="#14324a"; TEAL="#1f9e86"; AMBER="#f0a13a"

def pt(cx,cy,r,deg):
    t=math.radians(deg); return f"{cx+r*math.cos(t):.2f} {cy+r*math.sin(t):.2f}"
def carc(cx,cy,r,a):
    return f"M {pt(cx,cy,r,-a)} A {r} {r} 0 1 0 {pt(cx,cy,r,a)}"

def ply(uid):
    s=""
    for r,a,c in [(46,38,NAVY),(33,50,TEAL),(20,62,AMBER)]:
        s+=f'<path d="{carc(60,60,r,a)}" fill="none" stroke="{c}" stroke-width="10"></path>'
    return s

def treemap(uid):
    blocks=[(8,8,62,104,8,NAVY),(74.5,8,37.5,49,6,TEAL),(74.5,84,37.5,28,4.5,"#2a5576"),(74.5,61.5,18.5,18,3,"#7cc9b8"),(97.5,61.5,14.5,18,3,AMBER)]
    return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"></rect>' for x,y,w,h,r,c in blocks)

def compose(uid):
    return (f'<g transform="translate(4 0)"><path d="{carc(50,60,40,50)}" fill="none" stroke="{NAVY}" stroke-width="16"></path>'
            f'<circle cx="85" cy="60" r="10.5" fill="none" stroke="{AMBER}" stroke-width="7"></circle></g>')

def weave(uid):
    cells=""
    n=10; k=12
    for j in range(n):
        for i in range(n):
            x,y=i*k,j*k
            if (i+j)%4<2:
                cells+=f'<rect x="{x+.6}" y="{y+.6}" width="{k-1.2}" height="{k-1.2}" rx="1.5" fill="{TEAL}"></rect><rect x="{x+4.5}" y="{y+.6}" width="3" height="{k-1.2}" fill="#4cc3a9"></rect>'
            else:
                cells+=f'<rect x="{x+.6}" y="{y+.6}" width="{k-1.2}" height="{k-1.2}" rx="1.5" fill="{NAVY}"></rect><rect x="{x+.6}" y="{y+4.5}" width="{k-1.2}" height="3" fill="#2a5576"></rect>'
    return (f'<defs><mask id="wm{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="120" height="120">'
            f'<path d="{carc(60,60,37,45)}" fill="none" stroke="#fff" stroke-width="28"></path></mask></defs>'
            f'<g mask="url(#wm{uid})"><rect x="0" y="0" width="120" height="120" fill="#0b1f30"></rect>{cells}</g>')

def cubes(uid):
    u=26; d=0.38; ex,ey=u*d*0.8,-u*d*0.6
    main=[(0,0),(1,0),(0,1),(0,2),(1,2),(2,2)]
    acc=(2.38,0)
    blocks=[(p,False) for p in main]+[(acc,True)]
    totw=3.38*u+ex; toth=3*u-ey
    ox=60-totw/2; oy=60-toth/2-ey
    out=""
    for (cx,row),isacc in sorted(blocks,key=lambda b:(b[0][1],b[0][0])):
        top,front,side=("#ffc773",AMBER,"#c47a1c") if isacc else ("#4f7896","#2a5576",NAVY)
        x=ox+cx*u; y=oy+(2-row)*u
        P=lambda pts:" ".join(f"{a:.2f},{b:.2f}" for a,b in pts)
        out+=f'<polygon points="{P([(x,y),(x+ex,y+ey),(x+u+ex,y+ey),(x+u,y)])}" fill="{top}" stroke="{top}" stroke-width="0.6" stroke-linejoin="round"></polygon>'
        out+=f'<polygon points="{P([(x+u,y),(x+u+ex,y+ey),(x+u+ex,y+u+ey),(x+u,y+u)])}" fill="{side}" stroke="{side}" stroke-width="0.6" stroke-linejoin="round"></polygon>'
        out+=f'<rect x="{x:.2f}" y="{y:.2f}" width="{u}" height="{u}" fill="{front}" stroke="{front}" stroke-width="0.6"></rect>'
    return out

CONCEPTS=[
 ("Main.dc.html","01","Ply","Laminate layup",ply,
  "Composite materials are plies laid up in layers, each adding a property the others lack — the same way a software stack layers UI, services and data. Three plies bend into a C, with staggered “ply-drop” ends at the mouth."),
 ("Treemap.dc.html","02","Treemap","The Composite pattern",treemap,
  "In the Composite pattern a component is either a leaf or a container of components, all the way down. The square subdivides recursively into smaller parts, ending in the amber leaf at the tail of the spiral."),
 ("Compose.dc.html","03","Compose","Function composition, f ∘ g",compose,
  "Small functions chained into bigger ones. The open C hands off to the composition operator ∘ — and together the two shapes read as “Co”, a quiet nod to the name."),
 ("Weave.dc.html","04","Weave","Woven fiber",weave,
  "Carbon-fiber twill: single strands woven into something stronger than any of them, like modules in a codebase. The weave is cut into a C; at favicon size it resolves to a solid two-tone mark."),
 ("Assembly.dc.html","05","Assembly","Components into a system",cubes,
  "Modules assembled into a whole. Seven blocks build a C, with the last component still sliding into place — software as something composed, not carved out of one piece."),
]

W,H=560,880
def board(fname,num,name,sub,fn,text):
    big=f'<svg viewBox="0 0 120 120" width="300" height="300" xmlns="http://www.w3.org/2000/svg">{fn(num+"a")}</svg>'
    smalls=""
    for i,sz in enumerate([96,48,24]):
        inner=int(sz*0.8)
        rad=max(4,sz//10)
        smalls+=(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 10px">'
                 f'<div style="width: {sz}px; height: {sz}px; background: #ffffff; border-radius: {rad}px; display: flex; align-items: center; justify-content: center">'
                 f'<svg viewBox="0 0 120 120" width="{inner}" height="{inner}" xmlns="http://www.w3.org/2000/svg">{fn(num+str(i))}</svg></div>'
                 f'<span style="font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11px; color: #7d8590">{sz}px</span></div>')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{num} {name} logo concept</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&amp;family=Space+Grotesk:wght@500;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#666}}a:hover{{color:#333}}
</style>
</helmet>
<div style="width: {W}px; height: {H}px; box-sizing: border-box; padding: 40px; display: flex; flex-direction: column; gap: 24px; background: #fbfaf7; font-family: Inter, system-ui, sans-serif; color: #14324a">
<div style="display: flex; align-items: baseline; gap: 14px">
<span style="font-family: 'Space Grotesk', sans-serif; font-weight: 500; font-size: 18px; color: #f0a13a">{num}</span>
<h1 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 34px; letter-spacing: -0.02em">{name}</h1>
<span style="font-size: 15px; color: #5b6b78">{sub}</span>
</div>
<div style="height: 440px; background: #ffffff; border: 1px solid #e6e3dc; border-radius: 20px; display: flex; align-items: center; justify-content: center">
{big}
</div>
<div style="background: #0d1117; border-radius: 14px; padding: 20px 28px; display: flex; align-items: flex-end; justify-content: space-between">
<span style="font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11px; color: #7d8590; align-self: flex-start">GitHub avatar</span>
{smalls}
</div>
<p style="margin: 0; font-size: 15px; line-height: 1.55; color: #3b4b58">{text}</p>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

boards={}; order=[]
for i,c in enumerate(CONCEPTS):
    fname=c[0]
    boards[fname]={"x":i*(W+80),"y":0,"w":W,"h":H,"title":f"{c[1]} {c[2]}"}
    order.append(fname)
    open(f"{ROOT}/{fname}","w").write(board(*c))
idx={"v":3,"createdOnFiles":{"v":1,"at":"2026-12-13T23:10:00Z"},"title":"Composite Code Logo Concepts",
     "launch":{"view":"canvas"},"pages":[],"boards":boards,"order":order,
     "notes":{"heading":{"x":0,"y":-300,"text":"Composite Code — five logo concepts","kind":"title1","maxW":5*W+4*80}},
     "designSystems":[]}
json.dump(idx,open(f"{ROOT}/canvas.json","w"),indent=1)
