import json, os, re
D=os.path.dirname(os.path.abspath(__file__))
src=open(f'{D}/concepts_round2.py').read(); exec(src[:src.index('MESH=[')])
TINT={NAVY:"#2f5677",TEAL:"#5cc0aa",SLATE:"#4d7aa3",MINT:"#b0e2d6",AMBER:"#f8c77e"}
BASE=[(8,8,62,104,8,NAVY),(74.5,8,37.5,49,6,TEAL),(74.5,84,37.5,28,4.5,SLATE),(74.5,61.5,18.5,18,3,MINT),(97.5,61.5,14.5,18,3,AMBER)]
FINE=[(8,8,54,104,8,NAVY),(66,8,46,40,6,TEAL),(66,52,26,28,4.5,SLATE),(96,52,16,28,3.5,MINT),(66,84,18,28,3.5,AMBER),(88,84,24,12,3,TEAL),(88,100,24,12,3,NAVY)]
def rects(bs,tint=False):
    return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{TINT[c] if tint else c}"></rect>' for x,y,w,h,r,c in bs)
C=lambda r=34,a=45: carc(60,60,r,a)

def watermark(uid):
    return rects(BASE)+f'<path d="{C()}" fill="none" stroke="#ffffff" stroke-opacity="0.2" stroke-width="14"></path>'
def tonal(uid):
    return (rects(BASE)+f'<defs><mask id="tm{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="120" height="120">'
            f'<path d="{C()}" fill="none" stroke="#fff" stroke-width="13"></path></mask></defs>'
            f'<g mask="url(#tm{uid})">{rects(BASE,True)}</g>')
def deboss(uid):
    return (rects(BASE)+f'<defs><clipPath id="dc{uid}">{rects(BASE)}</clipPath></defs><g clip-path="url(#dc{uid})">'
            f'<path d="{C()}" fill="none" stroke="#ffffff" stroke-opacity="0.16" stroke-width="12" transform="translate(0 1.2)"></path>'
            f'<path d="{C()}" fill="none" stroke="#000000" stroke-opacity="0.2" stroke-width="12"></path></g>')
def hairline(uid):
    return (f'<defs><mask id="hm{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="120" height="120">'
            f'<rect x="0" y="0" width="120" height="120" fill="#fff"></rect>'
            f'<path d="{C(36,45)}" fill="none" stroke="#000" stroke-opacity="0.55" stroke-width="3.5"></path></mask></defs>'
            f'<g mask="url(#hm{uid})">{rects(BASE)}</g>')
def fine(uid):
    return (rects(FINE)+f'<defs><mask id="fm{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="120" height="120">'
            f'<path d="{C(38,45)}" fill="none" stroke="#fff" stroke-width="16"></path></mask></defs>'
            f'<g mask="url(#fm{uid})">{rects(FINE,True)}</g>')

R3=[
 ("Carve1-Watermark.dc.html","1","Watermark","A white C at 20% over the tiles",watermark,
  "The treemap carries the mark; a single translucent C sits over it like a watermark, lightening every tile it crosses by the same amount. Up close it is clearly a C; at 24px it fades to a hint."),
 ("Carve2-Tonal.dc.html","2","Tonal","Each tile lightens to its own tint",tonal,
  "Where the C crosses a tile, that tile shifts to a lighter shade of its own colour rather than a shared white wash. The C feels built into the blocks — the same components, one layer up."),
 ("Carve3-Deboss.dc.html","3","Deboss","The C pressed into the surface",deboss,
  "A darker C with a soft highlight along its lower edge, as if stamped into the tiles. Quietest of the five on white; the tiles keep all their colour and the C reads as texture."),
 ("Carve4-Hairline.dc.html","4","Hairline","One fine groove, half-depth",hairline,
  "Closest to the original Carved Tile, reduced to a single thin groove at half strength. The tiles stay whole and dominant; the C is a line you notice second."),
 ("Carve5-Fine.dc.html","5","Fine Grain","Deeper subdivision, wider tonal C",fine,
  "The treemap split one more level, into seven tiles, so the composition is busier and the C has more parts to cross. The C is a wider tonal band, which keeps it legible against the extra detail."),
]
p=f'{D}/project/canvas.json'; idx=json.load(open(p)); row=3560
for i,c in enumerate(R3):
    idx["boards"][c[0]]={"x":i*(W+80),"y":row,"w":W,"h":H,"title":f"{c[1]} {c[2]}"}
    if c[0] not in idx["order"]: idx["order"].append(c[0])
    open(f'{D}/project/{c[0]}',"w").write(board(*c))
idx["notes"]["round3"]={"x":0,"y":row-300,"text":"Round 3 — Carved Tile, refined","kind":"title1","maxW":5*W+4*80}
json.dump(idx,open(p,"w"),indent=1)
svgs=[re.search(r'<svg viewBox="0 0 120 120" width="300".*?</svg>',open(f'{D}/project/{c[0]}').read(),re.S).group(0) for c in R3]
strip=lambda s,pre:re.sub(r'^<svg[^>]*>|</svg>$','',s).replace('id="','id="'+pre).replace('url(#','url(#'+pre)
body="".join(f'<g transform="translate({i*140+10} 10)"><rect width="120" height="120" fill="#fff"/>{strip(s,"b")}</g>' for i,s in enumerate(svgs))
body+="".join(f'<g transform="translate({i*140+58} 148) scale(0.2)"><rect width="120" height="120" fill="#fff"/>{strip(s,"s")}</g>' for i,s in enumerate(svgs))
open(f"{D}/preview3.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 710 180" width="1420" height="360"><rect width="710" height="180" fill="#0d1117"/>{body}</svg>')
