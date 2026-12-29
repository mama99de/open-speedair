"""Renderings beschriften und ins Projekt legen: Einzelbilder, Dekoruebersicht, Schlauchkanal"""
from PIL import Image,ImageDraw,ImageFont
import matplotlib.font_manager as fm,json
Q="/home/claude/render/out/"; O="/home/claude/open-speedair/"; F=lambda z,w="bold":ImageFont.truetype(fm.findfont(fm.FontProperties(family=["Inter","DejaVu Sans"],weight=w)),z)
def marke(m,t="open speedAIr · Rendering"):
    d=ImageDraw.Draw(m,"RGBA"); f=F(22,"normal"); b=d.textbbox((0,0),t,font=f); w,h=b[2]+28,40; x,y=m.width-w-24,m.height-h-20; d.rounded_rectangle([x,y,x+w,y+h],8,fill=(18,20,24,190)); d.text((x+14,y+h/2),t,font=f,fill="white",anchor="lm"); return m
for n in("nase","flug","innen","formen","studio"): marke(Image.open(Q+n+".png").convert("RGB")).save(O+f"bilder/{n}.jpg",quality=90)
W=Image.new("RGB",(1920,1680),"#f5f5f5"); d=ImageDraw.Draw(W)
for (n,t),p in zip(enumerate(("Klinge","Zebra","Pfeil","Seitenwechsel","Pixel"),1),((0,0),(970,0),(0,564),(970,564),(485,1128))):
    W.paste(Image.open(Q+f"dekor_{n}.png").convert("RGB").resize((950,534),Image.LANCZOS),p); d.text((p[0]+26,p[1]+24),f"{n}  {t}",font=F(32),fill="#15181d")
d.text((1460,1640),"Renderings, Modell noch nicht gebaut",font=F(18,"normal"),fill="#666"); W.save(O+"dekor/designs_3d.jpg",quality=88)
m=Image.open(Q+"schlauch.png").convert("RGB").crop((330,110,1330,810)); d=ImageDraw.Draw(m,"RGBA"); f=F(21,"normal")
for t,(x,y),(a,b) in(("runder Kanal, 10 mm",(290,350),(140,560)),("Rumpfende, hier absägen",(320,318),(210,100)),("Schlauch zum Aufblasen",(470,565),(690,640))):
    d.line([(x,y),(a,b)],fill="white",width=2); d.ellipse([x-5,y-5,x+5,y+5],fill="white",outline="#15181d"); w=d.textlength(t,font=f)/2+12; d.rounded_rectangle([a-w,b-20,a+w,b+20],7,fill="white"); d.text((a,b),t,font=f,fill="#15181d",anchor="mm")
m.save(O+"bilder/schlauchkanal.jpg",quality=90)
