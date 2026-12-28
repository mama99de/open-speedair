from logo import *; import cairosvg
sys.path.insert(0,"/home/claude/formen-a68b"); import flaeche as f
def echt(kc=1.45,kr=1.35,kt=1.25):
    """Draufsicht aus den Konstruktionsdaten, Nase nach oben, Spannweite 160; Tiefen leicht verstaerkt"""
    x=np.r_[np.linspace(0,700,60),np.linspace(700,800,60)]; a=-(f.le(x))*kc/10; b=-(f.te(x))*kc/10; W=Polygon(np.r_[np.c_[x/10,a],np.c_[x/10,b][::-1]]).buffer(0)
    y=np.linspace(-182,640,200); w=f.fw(y)/2*kr/10*1.25; w=np.maximum(w,1.05); R=Polygon(np.r_[np.c_[w,-y/10],np.c_[-w,-y/10][::-1]]).buffer(0)
    s=f.TS[:,0]; T=Polygon(np.r_[np.c_[s*kt/10*.95,-(f.T["y_viertel"]+f.TS[:,2]*kt)/10],np.c_[s*kt/10*.95,-(f.T["y_viertel"]+(f.TS[:,2]+f.TS[:,1])*kt)/10][::-1]]).buffer(0)
    q=np.linspace(0,1,40); r=3.35; sp=Polygon(np.r_[np.c_[r*(1-q**2)**.62,18+9.5*q],np.c_[-r*(1-q**2)**.62,18+9.5*q][::-1]]).buffer(0)
    m=lambda g:unary_union([g,af.scale(g,-1,1,origin=(0,0))]); return unary_union([m(W),R,m(T),sp]),sp
def scheibe(r=46,n=6):
    D=Point(0,0).buffer(r,256); y=6.; g=1.3; b=9.5; G=[]
    while y>-r: G.append(box(-r-1,y-g,r+1,y)); y-=g+b; g*=1.42; b*=.80
    return D.difference(unary_union(G))
def zeichen(dreh=-32,luft=1.9,flug=DK,sonne=OR,sp=None,skal=.83,versatz=(1,3)):
    P,S=echt(); tr=lambda g:af.translate(af.scale(af.rotate(g,dreh,origin=(0,-12)),skal,skal,origin=(0,0)),versatz[0],versatz[1]+8)
    P,S=tr(P),tr(S); D=scheibe().difference(unary_union([P,S]).buffer(luft,join_style=1)); D=unary_union([p for p in D.geoms if p.area>4]); return [(D,sonne),(P,flug),(S,sp or flug)]
if __name__=="__main__":
    Z=[]
    for k,d in enumerate((-32,-52,28)): Z+=[(af.translate(g,k*150,0),c) for g,c in zeichen(d)]
    g=glyphs("speedAIr","node_modules/@fontsource/saira/files/saira-latin-900-italic.woff2"); 
    Z+=[(af.translate(q,-60,-190),OR if j in(5,6) else DK) for j,q in enumerate(g)]
    cairosvg.svg2png(svg(Z,10,"#ffffff").encode(),write_to="ideen2.png",output_width=1500)
