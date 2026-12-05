import json,re,sys,glob
D=json.load(open('/home/claude/pf/index_articles.json'))
L={'Statuts':'01_Statuts','RI':'02_Reglement_interieur','Électoral':'03_Code_electoral','Discipline':'04_Code_discipline','Chambres':'05_Reglement_chambres','CCII':'06_Reglement_CCII','Éthique':'07_Code_ethique','Antidopage':'08_Reglement_antidopage','Protection':'09_Politique_protection_athletes','Financier':'10_Reglement_financier','Licences':'11_Reglement_licences_registre','Données':'12_Politique_donnees','Formation':'13_Reglement_formation_continue','Ligues':'14_Statut_type_ligues','Clubs':'15_Statut_type_clubs','Manipulations':'16_Reglement_manipulations_competitions','Grades':'17_Reglement_grades_titres','Compétitions':'18_Reglement_competitions_selections','Arbitrage':'19_Statut_arbitrage','DTN':'20_Reglement_DTN','Commissions':'21_Reglement_type_commissions','Diaspora':'22_Reglement_corps_styles_diaspora'}
lab='|'.join(sorted(L,key=len,reverse=True))
pat=re.compile(r'\b('+lab+r'), art\. ((?:\d+(?:, al\. \d+)?(?:, [a-z]\b)?(?:, | et |))+)')
def alineas(t,a):
    txt=D[L[t]]['articles'][a]['txt']
    return {int(m.group(1)) for x in txt for m in [re.match(r'^\((\d+)\)',x)] if m}
def points(t,a):
    txt=D[L[t]]['articles'][a]['txt']
    return {x[0] for x in txt if re.match(r'^[a-z]\)\s',x)}
errs=0;n=0
for f in sys.argv[1:]:
    for i,line in enumerate(open(f),1):
        for m in pat.finditer(line):
            t=m.group(1); body=m.group(2)
            for part in re.finditer(r'(\d+)(?:, al\. (\d+))?(?:, ([a-z])\b)?',body):
                a,al,pt=part.groups(); n+=1
                if a not in D[L[t]]['articles']:
                    print(f'{f}:{i} ABSENT {t} art. {a}'); errs+=1; continue
                if al and int(al) not in alineas(t,a):
                    print(f'{f}:{i} ALINÉA {t} art. {a} al. {al} (al. existants {sorted(alineas(t,a))})'); errs+=1
                if pt and not al and pt not in points(t,a):
                    print(f'{f}:{i} POINT {t} art. {a}, {pt}'); errs+=1
print(n,'renvois,',errs,'anomalies')
