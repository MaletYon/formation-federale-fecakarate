from data import *
from data_en import *
def nom(x):
    if x.endswith('c'): return f'module {x[:-1]} full'
    if x=='D': return 'module of the commission\'s field'
    if x=='E': return 'modules taught'
    if x.startswith(('L','C','R')): return x
    return f'module {x}'
def seq_txt(l):
    out=[];i=0
    if l[:8]==T: out.append('core L1-L8'); i=8
    return ', '.join(out+[nom(x) for x in l[i:]])
def hm_en(m):
    h,mn=divmod(m,60); return f'{h} h {mn:02d}' if mn else f'{h} h'
c=['# CATALOGUE OF UNITS AND MODULES','','Each unit lasts twenty minutes. A module comprises three, six or nine twenty-minute sequences. Modules 18, 19 and 20 exist at foundation level (capsules R2, R3 and R1) and at full level.','','## The licence holder core and its supplements','','| Code | Title | Duration | Audience |','|:--:|:---|:--:|:---|']
for i in range(1,9): c.append(f'| L{i} | {T_EN[f"L{i}"]} | 20 min | Everyone, every season |')
for i in range(1,6): c.append(f'| C{i} | {T_EN[f"C{i}"]} | 20 min | Licence holder, optional |')
c+=['','## The officer foundation','','| Code | Title | Duration |','|:--:|:---|:--:|']
for x in ['1','5']: c.append(f'| {x} | {T_EN[x]} | {hm_en(DUR[x])} |')
for x in ['R1','R2','R3']: c.append(f'| {x} | {T_EN[x]} | 20 min |')
c+=['','## The modules','','| No. | Module | Duration | Reason for the module | Deliverable |','|:--:|:---|:--:|:---|:---|']
for m in range(1,34):
    x=str(m); c.append(f'| {x} | {T_EN[x]} | {hm_en(DUR[x])} | {R_EN[x]} | {M_EN.get(x,MODELE[x])} |')
open('../en/01_catalogue.md','w').write('\n'.join(c)+'\n')
p=['# PATHWAYS BY OFFICE','',"Each pathway is followed in the order shown. A unit opens only once the previous one has been validated. The core L1 to L8 is validated every season. The foundation comprises modules 1 and 5 and capsules R1 to R3, except where the pathway provides for the full level of module 18, 19 or 20, which then replaces the corresponding capsule. Offices marked with an asterisk are one-off assignments: the module of the assignment is taken on appointment, or completed before the end of the assignment. The duration is that of the first validation. Refreshers follow the presentation, rule 9.",'']
niv=None
for n,f,mi,l in P_:
    if n!=niv:
        p+=['',f'## {NIV[n]}','','| Office | Pathway order | Duration |','|:---|:---|:--:|']; niv=n
    tot=sum(DUR[x] for x in l)
    p.append(f'| {F_EN[f]}{" *" if mi else ""} | {seq_txt(l)} | {hm_en(tot)}{" and more" if "E" in l else ""} |')
open('../en/02_parcours.md','w').write('\n'.join(p)+'\n')
print('ok')
