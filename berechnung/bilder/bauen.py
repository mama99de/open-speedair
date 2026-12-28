from ideen2 import *; import os,cairosvg
O="/home/claude/open-speedair/logo/"; os.makedirs(O,exist_ok=True)
FN="node_modules/@fontsource/saira/files/saira-latin-%s-italic.woff2"
def wort(c1,c2,klein=True):
    g=glyphs("speedAIr",FN%"900"); dx=[0,0,0,0,0,1.5,3.,4.5]; g=[af.translate(q,d,0) for q,d in zip(g,dx)]
    cut=[box(-10,y-h,900,y) for y,h in ((36.5,1.5),(23.2,2.),(12.6,2.5),(5.6,2.2))][1:] + [box(-10,y-1.4,900,y) for y in (33.2,)]
    ai=unary_union(g[5:7]); ai=ai.difference(unary_union(cut)); L=[(unary_union(g[:5]+g[7:]),c1),(ai,c2)]
    if klein: k=unary_union(glyphs("open",FN%"600",track=16)); k=af.scale(k,.33,.33,origin=(0,0)); L.append((af.translate(k,17.,64.5),c1))
    return L
def emblem(c1,c2): return zeichen(-38,flug=c1,sonne=c2)
def hor(c1,c2): 
    E_=emblem(c1,c2); return [(af.translate(af.scale(g,1.12,1.12,origin=(0,0)),-82,30),c) for g,c in E_]+wort(c1,c2)
def hoch(c1,c2): return [(af.translate(af.scale(g,2.1,2.1,origin=(0,0)),168,178),c) for g,c in emblem(c1,c2)]+[(af.scale(g,1,1),c) for g,c in wort(c1,c2)]
V={"logo_hell":(hor(DK,OR),None),"logo_dunkel":(hor(WH,OR),None),"logo_einfarbig":(hor(DK,DK),None),"zeichen_hell":(emblem(DK,OR),None),"zeichen_dunkel":(emblem(WH,OR),None),"zeichen_einfarbig":(emblem(DK,DK),None),"logo_hochformat_hell":(hoch(DK,OR),None),"logo_hochformat_dunkel":(hoch(WH,OR),None)}
for n,(L,_) in V.items():
    s=svg(L,8); open(O+n+".svg","w").write(s); cairosvg.svg2png(s.encode(),write_to=O+n+".png",output_width=2000 if "logo" in n else 1200)
# Uebersichtsblatt
def setz(L,x,y,w,h):
    b=unary_union([g for g,_ in L]).bounds; k=min(w/(b[2]-b[0]),h/(b[3]-b[1])); return "".join(f'<path fill="{c}" fill-rule="evenodd" d="{pfad(af.translate(af.scale(af.translate(g,-(b[0]+b[2])/2,-(b[1]+b[3])/2),k,k,origin=(0,0)),x+w/2,-(y+h/2)))}"/>' for g,c in L)
B='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1240"><rect width="1600" height="1240" fill="#fff"/><rect y="620" width="800" height="620" fill="#15181d"/><rect x="800" y="620" width="400" height="310" fill="#ff5a1f"/><rect x="1200" y="620" width="400" height="310" fill="#eef0ee"/><rect x="800" y="930" width="400" height="310" fill="#eef0ee"/><rect x="1200" y="930" width="400" height="310" fill="#23272e"/>'
B+=setz(hor(DK,OR),170,110,1260,400)+setz(hoch(WH,OR),130,670,540,520)+setz(emblem(DK,WH),880,665,240,220)+setz(hor(DK,DK),1240,695,320,160)+setz(emblem(DK,OR),880,975,240,220)+setz(hor(WH,OR),1240,1005,320,160)+"</svg>"
cairosvg.svg2png(B.encode(),write_to="/home/claude/open-speedair/bilder/logo.png",output_width=1600)
for n in("zeichen_hell",): 
    b=unary_union([g for g,_ in V[n][0]]).bounds; print("Breite",b[2]-b[0], "duennster Streifen/Teil", min(p.area for g,_ in V[n][0] for p in getattr(g,"geoms",[g])))
