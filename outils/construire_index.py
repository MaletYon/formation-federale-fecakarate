#!/usr/bin/env python3
"""construire_index.py <racine Refonte_textes_federaux> <sortie.json> fr|en

Construit l'index article par article des 22 textes fédéraux depuis leurs corps LaTeX
(source de référence), au même format que textes/index_articles.json :
{clé: {fichier, ordre, articles: {n: {titre, txt: ["(1) ...", "a) ...", ...]}}}}.
"""
import json, os, re, sys

TEXTES = [
 ('01_Statuts', '01_Fondamentaux/01_Statuts', 'corps_statuts', 'Statuts_Version_6', 'Statutes_Version_6'),
 ('02_Reglement_interieur', '01_Fondamentaux/02_Reglement_interieur', 'corps_reglement_interieur', 'Reglement_interieur_Version_5', 'Internal_Rules_Version_5'),
 ('03_Code_electoral', '02_Elections_et_justice/03_Code_electoral', 'corps_code_electoral', 'Code_electoral_Version_4', 'Electoral_Code_Version_4'),
 ('04_Code_discipline', '02_Elections_et_justice/04_Code_discipline', 'corps_code_discipline', 'Code_discipline_Version_4', 'Disciplinary_Code_Version_4'),
 ('05_Reglement_chambres', '02_Elections_et_justice/05_Reglement_chambres', 'corps_reglement_chambres', 'Reglement_chambres_Version_4', 'Rules_Judicial_Chambers_Version_4'),
 ('06_Reglement_CCII', '02_Elections_et_justice/06_Reglement_CCII', 'corps_reglement_ccii', 'Reglement_CCII_Version_4', 'Rules_IIAC_Version_4'),
 ('07_Code_ethique', '03_Integrite/07_Code_ethique', 'corps_code_ethique', 'Code_ethique_deontologie_Version_4', 'Code_Ethics_Version_4'),
 ('08_Reglement_antidopage', '03_Integrite/08_Reglement_antidopage', 'corps_reglement_antidopage', 'Reglement_antidopage_Version_6', 'Anti_Doping_Rules_Version_6'),
 ('09_Politique_protection_athletes', '03_Integrite/09_Politique_protection_athletes', 'corps_politique_protection', 'Politique_protection_athletes_Version_5', 'Athlete_Safeguarding_Policy_Version_5'),
 ('10_Reglement_financier', '04_Gestion/11_Reglement_financier', 'corps_reglement_financier', 'Reglement_financier_Version_4', 'Financial_Accounting_Rules_Version_4'),
 ('11_Reglement_licences_registre', '04_Gestion/12_Reglement_licences_registre', 'corps_reglement_licences', 'Reglement_licences_registre_Version_4', 'Rules_Licences_Register_Version_4'),
 ('12_Politique_donnees', '04_Gestion/13_Politique_donnees', 'corps_politique_donnees', 'Politique_protection_donnees_Version_3', 'Data_Protection_Policy_Version_3'),
 ('13_Reglement_formation_continue', '04_Gestion/14_Reglement_formation_continue', 'corps_reglement_formation', 'Reglement_formation_continue_Version_4', 'Rules_Continuing_Training_Version_4'),
 ('14_Statut_type_ligues', '06_Demembrements_et_membres/20_Statut_type_ligues', 'corps_statut_type_ligues', 'Statut_type_ligues_Version_4', 'Model_Statutes_Leagues_Version_4'),
 ('15_Statut_type_clubs', '06_Demembrements_et_membres/21_Statut_type_clubs', 'corps_statut_type_clubs', 'Statut_type_clubs_Version_4', 'Model_Statutes_Clubs_Version_4'),
 ('16_Reglement_manipulations_competitions', '03_Integrite/10_Reglement_manipulations_competitions', 'corps_reglement_manipulations', 'Reglement_manipulations_competitions_Version_4', 'Rules_Competition_Manipulation_Version_4'),
 ('17_Reglement_grades_titres', '05_Sport_et_technique/15_Reglement_grades_titres', 'corps_reglement_grades', 'Reglement_grades_titres_Version_3', 'Rules_Grades_Titles_Version_3'),
 ('18_Reglement_competitions_selections', '05_Sport_et_technique/16_Reglement_competitions_selections', 'corps_reglement_competitions', 'Reglement_competitions_selections_Version_3', 'Rules_Competitions_Selections_Version_3'),
 ('19_Statut_arbitrage', '05_Sport_et_technique/17_Statut_arbitrage', 'corps_statut_arbitrage', 'Statut_arbitrage_Version_3', 'Refereeing_Statute_Version_3'),
 ('20_Reglement_DTN', '05_Sport_et_technique/18_Reglement_DTN', 'corps_reglement_dtn', 'Reglement_DTN_Version_3', 'Rules_NTD_Version_3'),
 ('21_Reglement_type_commissions', '05_Sport_et_technique/19_Reglement_type_commissions', 'corps_reglement_commissions', 'Reglement_type_commissions_Version_4', 'Model_Rules_Commissions_Version_4'),
 ('22_Reglement_corps_styles_diaspora', '06_Demembrements_et_membres/22_Reglement_corps_styles_diaspora', 'corps_reglement_corps_styles_diaspora', 'Reglement_corps_styles_diaspora_Version_3', 'Rules_Professional_Bodies_Styles_Diaspora_Version_3'),
]

def nettoyer(t):
    t = re.sub(r'\\footnote\{(?:[^{}]|\{[^{}]*\})*\}', '', t)
    t = re.sub(r'\\(?:textbf|textit|emph|texttt)\{([^{}]*)\}', r'\1', t)
    t = t.replace('~', ' ').replace('\\%', '%').replace('\\&', '&').replace("``", '« ').replace("''", ' »')
    t = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?', '', t)
    return re.sub(r'\s+', ' ', t.replace('{', '').replace('}', '')).strip()

def lire(chemin):
    s = open(chemin, encoding='utf-8').read()
    s = '\n'.join(l for l in s.split('\n') if not l.lstrip().startswith('%'))
    arts, ordre = {}, []
    # découpe aux articles, chapitres et sections
    marques = list(re.finditer(r'\\Article\{([^}]*)\}\{([^}]*)\}|\\Chapitre\{[^}]*\}\{[^}]*\}|\\section\*?\{([^}]*)\}', s))
    for i, m in enumerate(marques):
        fin = marques[i + 1].start() if i + 1 < len(marques) else len(s)
        if m.group(3) is not None:
            ordre.append('[' + m.group(3) + ']'); continue
        if m.group(1) is None:
            continue
        n, titre, corps = m.group(1), nettoyer(m.group(2)), s[m.end():fin]
        txt, pile, k = [], [], 0
        for tok in re.finditer(r'\\begin\{(alineas|points)\}|\\end\{(alineas|points)\}|\\item\s|((?:(?!\\begin\{|\\end\{|\\item\s).)+)', corps, re.S):
            if tok.group(1):
                pile.append([tok.group(1), 0]); continue
            if tok.group(2):
                pile.pop(); continue
            if tok.group(0).startswith('\\item'):
                pile[-1][1] += 1
                env, c = pile[-1]
                txt.append(('(%d) ' % c) if env == 'alineas' else ('%s) ' % 'abcdefghijklmnopqrstuvwxyz'[c - 1]))
                continue
            frag = nettoyer(tok.group(3))
            if not frag:
                continue
            if txt and (txt[-1].endswith(') ') or not pile):
                txt[-1] = (txt[-1] + frag) if txt[-1].endswith(') ') else txt[-1] + ' ' + frag
            elif pile and txt:
                txt[-1] += ' ' + frag
            else:
                txt.append(frag)
        arts[n] = {'titre': titre, 'txt': [t.replace(') ', ')\u00a0', 1) if re.match(r'^\(\d+\) ', t) else t for t in txt]}
        ordre.append(n)
    return ordre, arts

if __name__ == '__main__':
    racine, sortie, lg = sys.argv[1:4]
    J = {}
    for cle, dossier, corps, nfr, nen in TEXTES:
        f = os.path.join(racine, dossier, corps + ('_en' if lg == 'en' else '') + '.tex')
        ordre, arts = lire(f)
        J[cle] = {'fichier': 'FCK_%s.pdf' % (nen if lg == 'en' else nfr), 'ordre': ordre, 'articles': arts}
    json.dump(J, open(sortie, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(lg, sum(len(v['articles']) for v in J.values()), 'articles')
