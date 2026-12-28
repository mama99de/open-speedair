import re
def w(fall,p,s,c="dictionary",o=None):
    s=re.sub(r'(?<=[\w)}])(?=[({])',' ',s) if c=="dictionary" and "div(" not in s else s
    open(f"{fall}/{p}","w").write("FoamFile{version 2.0;format ascii;class %s;object %s;}\n"%(c,o or p.split("/")[-1])+s+"\n")
