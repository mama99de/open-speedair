src=open("/home/claude/bilder/rumpf21.py").read(); exec(src[:src.index("def anlenkung")])
f=plt.figure(figsize=(15,7.7),facecolor="white"); T=tafel(f); T(.035,.94,"Motor direkt am Rumpf, ohne Scharfschaltstecker",25); T(.035,.892,"Aufgeschnitten, hier der Rumpf für 21700. Der 18650-Rumpf ist genauso aufgebaut.",13,"normal",GR)
cr=(0,.26,1,.76); h=.93*15/7.7*(1050*.50)/1700; y0=.865-h
bild(f,"nase_schnitt",[.035,y0,.93,h],dict(motor=("Motor",1500,60),spant=("Motorspant, 3 mm GFK",1370,470),schraube=("4 Schrauben M3 von innen",1230,60),regler=("Regler",1130,430),ring=("Haltering, verklebt",850,480),vorn=("Akkuanschlag vorn, geschraubt",830,60),akku=("Akku",660,440),hinten=("Akkuanschlag hinten",400,480),platte=("Schrauben M4×12",125,410)),cr)
y=y0-.07
for i,(k,v) in enumerate((("Motor","sitzt flach auf der geschlossenen Stirn.\nVier Fenster (290 mm²) lassen Kühlluft\nund Kabel durch"),("Akku","rutscht in den Platz des Steckers nach\nvorn: 13 mm beim 18650, 5 mm beim 21700.\nDadurch passt der Schwerpunkt ohne Blei"),("Vorderer Anschlag","lässt sich abschrauben, sonst käme man\nnicht mehr an Regler und Motorschrauben"))): T(.035+i*.32,y,k,15); f.text(.035+i*.32,y-.022,v,fontsize=12.5,color=GR,va="top",linespacing=1.4)
T(.035,.015,"open speedAIr, Entwurf, noch nicht gebaut.",11,"normal",GR); f.savefig(O+"nase_schnitt.png",dpi=100)
