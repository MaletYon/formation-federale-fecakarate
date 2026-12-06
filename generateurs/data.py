# Source unique du catalogue et des parcours (programme et annexes du règlement)
DUR={**{f'L{i}':20 for i in range(1,9)},**{f'C{i}':20 for i in range(1,6)},'R1':20,'R2':20,'R3':20}
for m in range(1,34): DUR[str(m)]=120
DUR['2']=180
for m in ['23','26','27','29','31','33']: DUR[m]=60
for c in ['18c','19c','20c']: DUR[c]=120
T=[f'L{i}' for i in range(1,9)]
S=['1','5','R1','R2','R3']
def socle_sauf(*complets):
    # remplace R par le niveau complet correspondant, place en spécialisation
    m={'20c':'R1','18c':'R2','19c':'R3'}
    return [x for x in S if x not in [m[c] for c in complets]]
TITRES={'L1':'Ma Fédération en vingt minutes','L2':'Ma licence et mon identifiant','L3':'Mes droits et mes devoirs','L4':'Protégé et protecteur','L5':'Antidopage, ce qui me met en danger','L6':'Paris et combats arrangés','L7':'Mes données personnelles','L8':'Me plaindre, me défendre, faire appel',
'C1':'Compétiteur et sélection','C2':'Passer un grade','C3':'Prendre part à la vie fédérale','C4':"Parent d'un licencié mineur",'C5':'Diaspora, styles et corps de métier',
'R1':'Encadrer sans exposer (niveau socle du module 20)','R2':'Le responsable face au dopage (niveau socle du module 18)','R3':'Le responsable face aux paris et aux avantages (niveau socle du module 19)',
'1':'Les textes fédéraux','2':'La gestion financière','3':"Le rapport d'activités",'4':'Le registre et les données personnelles','5':'Éthique et déontologie','6':'Gouvernance fédérale','7':"Contrôler l'exécutif",'8':'Audit et commissariat aux comptes','9':'Procédure disciplinaire','10':'Organiser une élection','11':'Grades, homologation et titres','12':"L'arbitre et l'intégrité",'13':'Organiser une compétition','14':"L'encadrement technique",'15':'Diriger un club affilié','16':"L'entraîneur de club",'17':'Médecine et santé des athlètes','18':'Antidopage','19':'Intégrité des compétitions','20':'Protection des athlètes',
'21':'Représenter la Fédération sur une compétition','22':'Conduire une délégation','23':'Tenir une caisse de manifestation','24':"Animer une ligue départementale ou d'arrondissement",'25':'Être référent antidopage','26':'Travailler en commission','27':'Représenter les athlètes','28':'Corps de métier, styles et diaspora','29':'Exercer une mission de transition','30':'Administrer provisoirement','31':'Superviser un scrutin','32':'Instruire une affaire','33':"Siéger à l'assemblée générale"}
RAISON={'1':'Situer chaque acte dans la hiérarchie des textes et le calendrier','2':'Sécuriser recettes, dépenses, signatures et passation','3':'Rendre compte avec des chiffres comparables','4':'Tenir un registre juste et protéger les données','5':'Prévenir conflits d\'intérêts, cadeaux et abus de fonction','6':'Réunir, délibérer et rendre compte régulièrement','7':'Lire un rapport, questionner et graduer l\'alerte','8':'Garantir la régularité des comptes','9':'Juger dans le respect des droits de la défense','10':'Conduire une élection incontestable','11':'Délivrer des grades réguliers','12':'Arbitrer en neutralité et sous protection','13':'Organiser une compétition sûre et équitable','14':'Sélectionner et encadrer selon des critères publiés','15':'Diriger un club conforme au statut type','16':'Encadrer des athlètes en sécurité','17':'Protéger la santé et le secret médical','18':'Encadrer ou soigner sans exposer au dopage','19':'Résister aux approches et signaler','20':'Prévenir, recevoir et traiter les violences','21':'Contrôler la sécurité sans excéder ses pouvoirs','22':'Protéger les athlètes et leur argent en mission','23':'Tenir une caisse sans perte ni soupçon','24':'Faire fonctionner une petite ligue dans les délais','25':'Éduquer, orienter et transmettre les signalements','26':'Travailler sur lettre de mission sans conflit d\'intérêts','27':'Représenter les athlètes et être consulté','28':'Coopérer sans empiéter sur la compétence fédérale','29':'Agir sur le bon fondement pendant la transition','30':'Rétablir le fonctionnement sans suspendre les droits','31':'Garantir un scrutin de ligue régulier','32':'Instruire avec impartialité','33':'Préparer, débattre et voter en connaissance de cause'}
MODELE={'1':'Calendrier (RI, annexe 1)','2':'M30','3':'M01','4':'M04','5':'Déclaration d\'intérêts','6':'M06 ou M32','7':'M20','8':'M08','9':'M09','10':'M10','11':'M11','12':'M12','13':'M13','14':'M21 ou M36','15':'M15','16':'M16','17':'M17','18':'M17','19':'M25','20':'M24','21':'M39','22':'M14','23':'M41','24':'M44','25':'M17','26':'M23','27':'M23','28':'M33','29':'M07, M09 ou M10','30':'M29 et M40','31':'M27','32':'M28','33':'Question écrite et amendement'}
P_=[ # (niveau, fonction, mission ponctuelle?, liste ordonnée)
('Licencié','Licencié sans fonction (facultatif, fortement recommandé)',False,T),
('Licencié','Délégué à une AG de la Fédération ou d\'une ligue',False,T+['33']),
('National','Président et vice-présidents',False,T+S+['6','2','3']),
('National','SG et SG adjoint',False,T+S+['6','4','3','10']),
('National','CDF et CDF adjoint',False,T+S+['2','23','6']),
('National','Conseillers du BE',False,T+S+['6','2']),
('Contrôle','Membres du CA',False,T+S+['6','7']),
('Contrôle','Commissaires aux comptes',False,T+S+['2','8']),
('Contrôle','Membres du CCII',False,T+S+['2','7','8']),
('Contrôle','Délégué à la protection des données',False,T+S+['4']),
('Justice','Chambres juridictionnelles et comité d\'éthique',False,T+socle_sauf('19c','20c')+['9','19c','20c']),
('Justice','Chargés d\'instruction',True,T+S+['32']),
('Élections','Commission électorale',False,T+S+['4','10']),
('Élections','Superviseurs et agents électoraux',True,T+S+['31']),
('Technique','DTN, adjoints et cadres techniques',False,T+socle_sauf('18c')+['4','14','11','13','18c']),
('Technique','Commission des grades et jurés',False,T+S+['4','11']),
('Technique','Commission médicale',False,T+socle_sauf('18c')+['4','17','18c']),
('Technique','Entraîneurs des sélections',False,T+socle_sauf('18c','19c','20c')+['14','18c','19c','20c']),
('Référents','Référent de protection et référents de ligue',False,T+socle_sauf('20c')+['20c']),
('Référents','Référent intégrité',False,T+socle_sauf('19c')+['19c']),
('Référents','Référent antidopage',False,T+socle_sauf('18c')+['17','18c','25']),
('Compétitions','Arbitres, juges et officiels',False,T+socle_sauf('19c')+['12','19c']),
('Compétitions','Comités d\'organisation',True,T+S+['13','2']),
('Compétitions','Délégués fédéraux',True,T+S+['13','21']),
('Compétitions','Chefs de délégation',True,T+socle_sauf('20c')+['14','20c','22']),
('Compétitions','Régisseurs de caisse',True,T+S+['23']),
('Ligue régionale','Président',False,T+S+['6','2','3','4']),
('Ligue régionale','Vice-président',False,T+S+['3','13']),
('Ligue régionale','SG et SG adjoint',False,T+S+['3','4']),
('Ligue régionale','Responsable financier et adjoint',False,T+S+['2','23','3']),
('Ligue régionale','Contrôleur des comptes',False,T+S+['2','8']),
('Ligue dép. ou d\'arr.','Président',False,T+S+['24','3']),
('Ligue dép. ou d\'arr.','Vice-président',False,T+S+['24','13']),
('Ligue dép. ou d\'arr.','SG',False,T+S+['24','4']),
('Ligue dép. ou d\'arr.','Responsable financier',False,T+S+['24','23','2']),
('Ligue dép. ou d\'arr.','Contrôleur des comptes',False,T+S+['24','8']),
('Clubs','Président, secrétaire et trésorier',False,T+S+['15']),
('Clubs','Entraîneurs, moniteurs et assistants',False,T+socle_sauf('18c','19c','20c')+['16','18c','19c','20c']),
('Commissions','Membre d\'une commission spécialisée',False,T+S+['26','D']),
('Commissions','Président d\'une commission spécialisée',False,T+S+['26','D','3']),
('Commissions','Commission des athlètes et représentants des athlètes',False,T+S+['26','27']),
('Structures','Dirigeants de structures conventionnées et de groupements',False,T+['5','R1','28']),
('Structures','Référents techniques de style',False,T+S+['28','11']),
('Transition','Commission électorale transitoire',True,T+S+['29','4','10']),
('Transition','Collège de contrôle transitoire',True,T+S+['29','2','7','8']),
('Transition','Formation juridictionnelle transitoire',True,T+socle_sauf('19c','20c')+['29','9','19c','20c']),
('Vivier','Administrateur provisoire',True,T+S+['30','6','2','3']),
('Vivier','Assesseur',True,T+S+['30','6']),
('Vivier','Assesseur responsable financier',True,T+S+['30','2','23']),
('Formation','Responsable pédagogique et formateurs',False,T+S+['E']),
]
DUR['D']=120; DUR['E']=0
def lab(x):
    if x=='D': return 'module du domaine de la commission'
    if x=='E': return 'modules enseignés'
    if x.endswith('c'): return f'{x[:-1]} complet'
    return x
def hm(m):
    h,mn=divmod(m,60); return f'{h} h {mn:02d}' if mn else f'{h} h'

# ---------------------------------------------------------------------------------------------
# Parcours et modules attachés par le CA, hors annexe 2 du règlement de la formation continue
# (art. 2, al. 6 et art. 6, al. 3). Ils ne modifient pas les annexes du règlement adopté par l'AG.
# Tant que la date d'adoption est None, il s'agit d'une proposition : seuls le tronc et le socle
# sont obligatoires (art. 2, al. 6) et le moteur affiche le reste comme proposé, sans échéance.
# ---------------------------------------------------------------------------------------------
P_CA=[('Vivier','Médiateurs',True,T+S+['6','30'])]          # retenu par Thierry le 6 décembre 2026
ADOPTION_CA={'Médiateurs':None,'domaines':None}               # date de la décision du CA, JJ/MM/AAAA
# Module du domaine de chaque commission permanente (annexe 6 du règlement type des commissions).
# Il remplace « module du domaine » (D) dans les parcours des membres et présidents de commission.
COMMISSIONS={
 'COM-ORG':("Commission d'organisation des compétitions et des événements",'13'),
 'COM-SPO':('Commission du sponsoring et de la recherche de financements','2'),
 'COM-COMM':("Commission de la communication, du marketing, de l'informatique et de l'archivage",'4'),
 'COM-ASSU':('Commission des assurances','2'),
 'COM-SCOL':('Commission du sport scolaire et universitaire','20c'),
 'COM-FAP':('Commission des forces armées et de la police','28'),
 'COM-CORP':("Commission du sport corporatif et d'entreprise",'28'),
 'COM-AFF':('Commission des disciplines affinitaires','28'),
 'COM-ARB':("Commission d'arbitrage",'12'),
 'COM-GRA':('Commission des grades','11'),
 'COM-TRAD':("Commission du karaté traditionnel et de l'esprit budo",'28'),
 'COM-FORM':('Commission de la formation','16'),
 'COM-SEL':('Commission de la détection, du haut niveau et des sélections','14'),
 'COM-MEDI':('Commission médicale','17'),
 'COM-ATHL':('Commission des athlètes','27'),
}
DOMAINE={k:v[1] for k,v in COMMISSIONS.items()}
