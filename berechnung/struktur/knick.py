"""Verbinder im Rohr: Balken auf elastischer Bettung (Mumpe). Wie viel Moment kommt am Knick an?"""
import numpy as np
E=80e9;b=.010;h=.003;EI=E*b*h**3/12
def mitte(Em,d=.004,a=.0085,n=1701):
    k=Em*b/d*2; x=np.linspace(-a,a,n); dx=x[1]-x[0]   # beidseitig gebettet, Endmoment 1 an beiden Seiten
    A=np.zeros((n+4,n+4)); r=np.zeros(n+4)
    for i in range(n): j=i+2; A[j,j-2:j+3]+=EI/dx**4*np.array([1,-4,6,-4,1]); A[j,j]+=k
    for s,j in((0,2),(1,n+1)):
        i=0 if s==0 else n+2; A[i,j-1:j+2]=np.array([1,-2,1])*EI/dx**2; r[i]=1; i+=1; A[i,j-2:j+3]=np.array([-.5,1,0,-1,.5])*EI/dx**3
    w=np.linalg.solve(A,r); M=EI*np.diff(w,2)/dx**2; return M[len(M)//2]
for Em in(3e9,1.5e9,.5e9,.1e9,1e6): m=mitte(Em); print("Mumpe E=%.2f GPa: Moment am Knick %.0f %% -> Querzug bei 360 km/h normal %.1f, groesster Auftrieb %.1f MPa"%(Em/1e9,100*m,11*abs(m),21.7*abs(m)))
