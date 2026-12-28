import numpy as np,sys
from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,box,LineString,Point,MultiPolygon; from shapely.ops import unary_union; from shapely import affinity as af
OR="#ff5a1f";DK="#15181d";WH="#f4f5f2"
def glyphs(txt,font,track=0):
    f=TTFont(font); gs=f.getGlyphSet(); cm=f.getBestCmap(); x=0; out=[]; u=f["head"].unitsPerEm
    for ch in txt:
        n=cm[ord(ch)]; p=DecomposingRecordingPen(gs); gs[n].draw(p); C=[];c=[]
        for op,a in p.value:
            if op=="moveTo": c=[a[0]]
            elif op=="lineTo": c.append(a[0])
            elif op=="curveTo":
                P=np.array([c[-1],*a],float); t=np.linspace(0,1,25)[1:,None]; c+=[tuple(q) for q in (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]]
            elif op=="qCurveTo":
                pts=list(a); 
                on=c[-1]
                for i in range(len(pts)-1):
                    q=np.array(pts[i],float); e=np.array(pts[i+1],float) if i==len(pts)-2 else (q+np.array(pts[i+1],float))/2; t=np.linspace(0,1,17)[1:,None]; o=np.array(on,float); c+=[tuple(v) for v in (1-t)**2*o+2*(1-t)*t*q+t*t*e]; on=tuple(e)
            elif op in("closePath","endPath") and len(c)>2: C.append(c)
        g=Polygon()
        for q in C: g=g.symmetric_difference(Polygon(q).buffer(0))
        out.append(af.scale(af.translate(g,x,0),100/u,100/u,origin=(0,0))); x+=gs[n].width+track*u/100
    return out
def pfad(g):
    s=""
    for p in (g.geoms if hasattr(g,"geoms") else [g]):
        if p.is_empty or p.geom_type!="Polygon": continue
        for r in [p.exterior,*p.interiors]: s+="M"+"L".join(f"{a:.2f} {-b:.2f}" for a,b in list(r.simplify(.015).coords)[:-1])+"Z"
    return s
def svg(L,rand=6,bg=None,w=None):
    b=unary_union([g for g,_ in L]).bounds; x0,y0,x1,y1=b[0]-rand,b[1]-rand,b[2]+rand,b[3]+rand
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {-y1:.2f} {x1-x0:.2f} {y1-y0:.2f}">'+(f'<rect x="{x0:.2f}" y="{-y1:.2f}" width="{x1-x0:.2f}" height="{y1-y0:.2f}" fill="{bg}"/>' if bg else "")+"".join(f'<path fill="{c}" fill-rule="evenodd" d="{pfad(g)}"/>' for g,c in L)+"</svg>"
def flieger():
    """Draufsicht, Nase nach oben, Spannweite 100; aus unserem Grundriss, Tiefe 2,1-fach, Rumpf verdickt"""
    s=np.linspace(0,1,80); c=17*np.maximum(1-s**2.6,0)**.55*(1-.18*s)
    le=5.5-.0*s-4.5*s**2-.35*(17-c)*.6; W=Polygon(np.r_[np.c_[50*s,le],np.c_[50*s,le-c][::-1]]).buffer(0); W=unary_union([W,af.scale(W,-1,1,origin=(0,0))])
    y=np.linspace(-44,30,120); w=np.interp(y,[-44,-20,-5,8,18,24,30],[1.5,2.0,3.5,4.2,4.,3.4,.2]); w=np.where(y>18,4.*np.sqrt(np.clip(1-((y-18)/12)**2,0,1))**1.2,w); R=Polygon(np.r_[np.c_[w,y],np.c_[-w,y][::-1]]).buffer(0)
    t=np.linspace(0,1,40); tc=11*np.maximum(1-t**2.6,0)**.55; T=Polygon(np.r_[np.c_[17*t,-33-5*t],np.c_[17*t,-33-5*t-tc][::-1]]).buffer(0); T=unary_union([T,af.scale(T,-1,1,origin=(0,0))])
    return W,R,T
