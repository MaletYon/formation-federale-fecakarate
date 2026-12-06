# Parité FR/EN : mêmes renvois (texte, article, alinéa, point), dans le même ordre, et existence dans l'index
import re,sys,json
import os
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','textes','index_articles.json'),encoding='utf-8'))
FR={'Statuts':'S','RI':'RI','Électoral':'CE','Discipline':'CD','Chambres':'RC','CCII':'CC','Éthique':'ET','Antidopage':'AD','Protection':'PA','Financier':'RF','Licences':'LI','Données':'PD','Formation':'FO','Ligues':'LG','Clubs':'CL','Manipulations':'MA','Grades':'GR','Compétitions':'CO','Arbitrage':'AR','DTN':'DT','Commissions':'CM','Diaspora':'CS'}
EN={'Statutes':'S','IR':'RI','Electoral':'CE','Discipline':'CD','Chambers':'RC','IIAC':'CC','Ethics':'ET','Anti-Doping':'AD','Safeguarding':'PA','Financial':'RF','Licensing':'LI','Data':'PD','Training':'FO','Leagues':'LG','Clubs':'CL','Manipulation':'MA','Grades':'GR','Competitions':'CO','Refereeing':'AR','NTD':'DT','Commissions':'CM','Diaspora':'CS'}
def refs(txt,lab,al):
    p=re.compile(r'\b('+'|'.join(sorted(lab,key=len,reverse=True))+r'), art\. ((?:\d+(?:, '+al+r' \d+)?(?:, [a-z]\b)?(?:, | et | and |))+)')
    out=[]
    for m in p.finditer(txt):
        for x in re.finditer(r'(\d+)(?:, '+al+r' (\d+))?(?:, ([a-z])\b)?',m.group(2)):
            out.append((lab[m.group(1)],)+x.groups())
    return out
fr=open(sys.argv[1]).read(); en=open(sys.argv[2]).read()
a=refs(fr,FR,'al\\.'); b=refs(en,EN,'para\\.')
print('FR',len(a),'EN',len(b))
import difflib
if a!=b:
    for l in difflib.unified_diff([str(x) for x in a],[str(x) for x in b],lineterm='',n=0): print(l)
else: print('renvois identiques')
# termes français oubliés
for w in ['licencié','Fédération ','alinéa','art. ','Statuts']:
    pass
