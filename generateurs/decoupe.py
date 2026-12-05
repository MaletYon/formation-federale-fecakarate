# Découpe du programme validé en unités du dépôt FECAKARATE (français)
# Public : capsule.md / sequences/Sxx.md / quiz.json (sans réponses) / video.md
# Privé  : reponses/<code>.json (réponses et fondements) pour la banque NDAP SUKULU
import re,json,os,sys
SRC=sys.argv[1]; OUT=sys.argv[2]; PRIV=sys.argv[3]
def sections(txt,pat):
    parts=re.split(r'(?m)^(?='+pat+')',txt)
    return [p for p in parts if re.match(pat,p)]
def strip_block(t,label):
    # retire le bloc qui commence par **label** jusqu'au prochain bloc gras de début de ligne ou fin
    m=re.search(r'(?ms)^\*\*'+re.escape(label)+r'.*?(?=^\*\*[A-ZÉÀ]|\Z)',t)
    return (t[:m.start()]+t[m.end():]) if m else t, (m.group(0) if m else '')
def quiz_table(block,code):
    qs=[]
    for l in block.splitlines():
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)==4 and c[0] not in ('N°',':--:') and not c[0].startswith(':'):
            n=c[0]; tr='toutes'
            m=re.match(r'(\d+)([a-d])? ?\(?([^)]*)\)?',n)
            if '(' in n: tr=n[n.index('(')+1:n.index(')')]
            qs.append({'id':f'{code}-Q{len(qs)+1:02d}','tranche':tr,'question':c[1],'reponse':c[2],'fondement':c[3]})
    return qs
def quiz_inline(block,code):
    qs=[]
    body=re.sub(r'^\*\*[^*]+\*\*\s*','',block.strip())
    for m in re.finditer(r'\((\d+)\)\s*(.+?\?)\s*(.+?)\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\.(?=\s*\(\d+\)|\s*$)',body,re.S):
        qs.append({'id':f'{code}-Q{len(qs)+1:02d}','tranche':'toutes','question':m.group(2).strip(),'reponse':m.group(3).strip().rstrip(','),'fondement':m.group(4).strip()})
    return qs
def write(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w',encoding='utf-8').write(txt.strip()+'\n')
def save_quiz(dirfr,code,qs):
    pub=[{k:v for k,v in q.items() if k in('id','tranche','question','fondement')} for q in qs]
    json.dump({'code':code,'langue':'fr','questions':pub},open(os.path.join(dirfr,'quiz.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    os.makedirs(PRIV,exist_ok=True)
    json.dump({'code':code,'langue':'fr','questions':qs},open(os.path.join(PRIV,code+'.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
stats=[]
# ---- tronc et compléments
t=open(os.path.join(SRC,'03_tronc.md'),encoding='utf-8').read()
for s in sections(t,r'## [LC]\d\.'):
    code=re.match(r'## ([LC]\d)',s).group(1)
    base=os.path.join(OUT,'tronc' if code[0]=='L' else 'complements',code,'fr')
    s=s.split('\n# ')[0]
    s,q=strip_block(s,'Quiz'); s,v=strip_block(s,'Script vidéo')
    qs=quiz_table(q,code)
    write(os.path.join(base,'capsule.md'),s.replace('## ','# ',1))
    if v: write(os.path.join(base,'video.md'),f'# Vidéo {code} (style A)\n\n'+re.sub(r'^\*\*[^*]+\*\*\s*','',v.strip()))
    if qs: save_quiz(base,code,qs)
    stats.append((code,len(qs),bool(v)))
# ---- socle
t=open(os.path.join(SRC,'05_socle.md'),encoding='utf-8').read()
for s in sections(t,r'## R\d\.'):
    code=re.match(r'## (R\d)',s).group(1); base=os.path.join(OUT,'socle',code,'fr')
    s,q=strip_block(s,'Quiz'); s,v=strip_block(s,'Vidéo')
    qs=quiz_inline(q,code)
    write(os.path.join(base,'capsule.md'),s.replace('## ','# ',1))
    write(os.path.join(base,'video.md'),f'# Vidéo {code} (style A)\n\n'+re.sub(r'^\*\*[^*]+\*\*\s*','',v.strip()))
    save_quiz(base,code,qs); stats.append((code,len(qs),bool(v)))
# ---- modules
for fn in ('06_modules_1_20.md','07_modules_21_33.md'):
    t=open(os.path.join(SRC,fn),encoding='utf-8').read()
    for s in sections(t,r'## Module \d+\.'):
        n=int(re.match(r'## Module (\d+)',s).group(1)); code=f'M{n:02d}'; base=os.path.join(OUT,'modules',code,'fr')
        s=s.split('\n# ')[0]
        if 'Amorce du quiz' in s:
            s,q=strip_block(s,'Amorce du quiz'); qs=quiz_inline(q,code); v=''
        else:
            s,q=strip_block(s,'Quiz'); s,v=strip_block(s,'Vidéo'); qs=quiz_table(q,code)
        # séquences
        seqs=[]
        m=re.search(r'(?ms)^\*\*Séquences\*\*\s*\n\n(.*?)(?=^\*\*[A-ZÉÀ])',s)
        if m:
            for it in re.finditer(r'(?ms)^(\d+)\. (.*?)(?=^\d+\. |\Z)',m.group(1)): seqs.append(it.group(2).strip())
        else:
            m=re.search(r'\*\*Séquences\.\*\*\s*(.*)',s)
            if m:
                for it in re.finditer(r'\((\d+)\)\s*(.*?)(?=\s\(\d+\)\s[A-ZÉÀ]|$)',m.group(1)): seqs.append(it.group(2).strip())
        for i,x in enumerate(seqs,1): write(os.path.join(base,'sequences',f'S{i:02d}.md'),f'# {code}, séquence {i}\n\n{x}')
        write(os.path.join(base,'module.md'),s.replace('## ','# ',1))
        if v: write(os.path.join(base,'video.md'),f'# Vidéo {code} (style A)\n\n'+re.sub(r'^\*\*[^*]+\*\*\s*','',v.strip()))
        if qs: save_quiz(base,code,qs)
        stats.append((code,len(qs),bool(v),len(seqs)))
for x in stats: print(*x)
