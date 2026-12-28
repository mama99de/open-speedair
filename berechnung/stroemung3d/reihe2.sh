cd /home/claude/cfd3d
z(){ python3 kraft.py $1 $2 $3 | tee -a ergebnis.txt; python3 -c "
import sys;sys.argv=['x','$1','$2','$3']
from kraft import *; import pickle
o=lade('$1'); R,W=auswerten(o,$2,$3); pickle.dump((R,W),open('erg_$1_a$3.pkl','wb'))"; mkdir -p felder/$1_a$3; for p in processor0 processor1; do T=$(ls $1/$p | grep -E '^[1-9][0-9]*$' | sort -n | tail -1); mkdir -p felder/$1_a$3/$p; cp $1/$p/$T/{U,p,nut} felder/$1_a$3/$p/; done; }
r(){ python3 rechne.py "$@" >>lauf.log 2>&1 || echo FEHLER "$@" | tee -a ergebnis.txt; }
echo "Reihe 2" >> ergebnis.txt
r mittel 89 -1 200; z mittel 89 -1; r mittel 89 2 200; z mittel 89 2; r mittel 89 5 300; z mittel 89 5
python3 netz2.py grob g18 8 9 5 0.77 && bash netz.sh grob >> ergebnis.txt; r grob 89 -1 100 start; r grob 89 -1 300; z grob 89 -1
python3 netz2.py r21 g21 8 9 5 1.0 && bash netz.sh r21 >> ergebnis.txt; r r21 89 -1 100 start; r r21 89 -1 200; z r21 89 -1
python3 netz2.py fein g18 8 9 5 1.3 && bash netz.sh fein >> ergebnis.txt; r fein 89 -1 100 start; r fein 89 -1 300; z fein 89 -1
date >> ergebnis.txt; echo FERTIG >> ergebnis.txt
