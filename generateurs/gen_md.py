from data import *
import json
def nom(x):
    if x.endswith('c'): return f'module {x[:-1]} complet'
    if x in ('D','E'): return lab(x)
    if x.startswith(('L','C','R')): return x
    return f'module {x}'
def seq_txt(l):
    # compresse T et S
    out=[];i=0
    if l[:8]==T: out.append('tronc L1-L8'); i=8
    rest=l[i:]
    out+= [nom(x) for x in rest]
    return ', '.join(out)
# catalogue
c=['# CATALOGUE DES UNITÉS ET DES MODULES','','Chaque unité dure vingt minutes. Un module compte trois, six ou neuf séquences de vingt minutes. Les modules 18, 19 et 20 existent en niveau socle (capsules R2, R3 et R1) et en niveau complet.','',
'## Le tronc du licencié et ses compléments','','| Code | Intitulé | Durée | Public |','|:--:|:---|:--:|:---|']
for i in range(1,9): c.append(f'| L{i} | {TITRES[f"L{i}"]} | 20 min | Tous, chaque saison |')
for i in range(1,6): c.append(f'| C{i} | {TITRES[f"C{i}"]} | 20 min | Licencié, facultatif |')
c+=['','## Le socle du responsable','','| Code | Intitulé | Durée |','|:--:|:---|:--:|']
for x in ['1','5']: c.append(f'| {x} | {TITRES[x]} | {hm(DUR[x])} |')
for x in ['R1','R2','R3']: c.append(f'| {x} | {TITRES[x]} | 20 min |')
c+=['','## Les modules','','| N° | Module | Durée | Raison du module | Livrable |','|:--:|:---|:--:|:---|:---|']
for m in range(1,34):
    x=str(m); c.append(f'| {x} | {TITRES[x]} | {hm(DUR[x])} | {RAISON[x]} | {MODELE[x]} |')
open('../md/01_catalogue.md','w').write('\n'.join(c)+'\n')
# parcours
p=['# LES PARCOURS PAR FONCTION','','Chaque parcours se suit dans l\'ordre indiqué. Une unité ne s\'ouvre que lorsque la précédente est validée. Le tronc L1 à L8 se valide chaque saison. Le socle comprend les modules 1 et 5 et les capsules R1 à R3, sauf lorsque le parcours prévoit le niveau complet d\'un module 18, 19 ou 20, qui remplace alors la capsule correspondante. Les fonctions marquées d\'un astérisque sont des missions ponctuelles : le module de la mission est passé à la désignation, ou achevé avant la fin de la mission. La durée est celle de la première validation. Les reprises suivent la présentation, règle 9.','']
niv=None
for n,f,mi,l in P_:
    if n!=niv:
        p+=['',f'## {n}','','| Fonction | Ordre du parcours | Durée |','|:---|:---|:--:|']; niv=n
    tot=sum(DUR[x] for x in l)
    p.append(f'| {f}{" *" if mi else ""} | {seq_txt(l)} | {hm(tot)}{" et plus" if "E" in l else ""} |')
open('../md/02_parcours.md','w').write('\n'.join(p)+'\n')
# parcours.json
J={'unites':{k:{'titre':TITRES.get(k.rstrip('c'),k),'duree_min':v} for k,v in DUR.items() if k not in('D','E')},
   'parcours':[{'niveau':n,'fonction':f,'mission_ponctuelle':mi,'ordre':l,'duree_min':sum(DUR[x] for x in l)} for n,f,mi,l in P_]}
J['parcours_ca']=[{'niveau':n,'fonction':f,'mission_ponctuelle':mi,'ordre':l,'duree_min':sum(DUR[x] for x in l),'adoption_ca':ADOPTION_CA.get(f)} for n,f,mi,l in P_CA]
J['commissions']={k:{'libelle':v[0],'module_du_domaine':v[1]} for k,v in COMMISSIONS.items()}
J['adoption_ca_domaines']=ADOPTION_CA['domaines']
json.dump(J,open('../md/parcours.json','w'),ensure_ascii=False,indent=1)
print('ok')
