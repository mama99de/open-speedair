import sys; exec(open('b1.py').read().split("{\"flug\"")[0])
s=reset(); g,p=flieger(1.15); g.rotation_euler=(0,0,math.radians(-62)); g.location=(0,0,1.0); welt((.60,.62,.65),.5); V=[]
for i,(y,z) in enumerate([(60,0)]+[(-22-14*math.sin(t),14-14*math.cos(t)) for t in np.linspace(0,math.pi/2,24)]+[(-36,90)]): V+=[(-160,y,z),(160,y,z)]
mesh("Hohlkehle",V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(V)//2-1)],[mat("Grund",(.40,.42,.45),.7)])
licht((-4,8,8),(1.7,1,1),900,4); licht((8,5,5),(1.7,1,1),420,3,(1,.93,.86)); licht((3,-8,7),(1.7,1,1),500,5,(.9,.95,1))
s.view_settings.look="None"; s.view_settings.view_transform="Standard"; s.view_settings.exposure=-.45
kamera((2.0,5.6,3.1),(1.72,.92,.95),62,4.5); raus("nase",W,H,sm)
