#!/usr/bin/env python3
"""verifier_renvois.py fr|en fichier... : vérifie chaque renvoi (texte, article, alinéa, point) contre l'index.

Index : textes/index_articles.json (fr) ou textes/index_articles_en.json (en), construits depuis les
corps LaTeX par outils/construire_index.py. Exemple : python3 outils/verifier_renvois.py en tronc/*/en/*.md
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
CLES = ['01_Statuts', '02_Reglement_interieur', '03_Code_electoral', '04_Code_discipline', '05_Reglement_chambres',
        '06_Reglement_CCII', '07_Code_ethique', '08_Reglement_antidopage', '09_Politique_protection_athletes',
        '10_Reglement_financier', '11_Reglement_licences_registre', '12_Politique_donnees', '13_Reglement_formation_continue',
        '14_Statut_type_ligues', '15_Statut_type_clubs', '16_Reglement_manipulations_competitions', '17_Reglement_grades_titres',
        '18_Reglement_competitions_selections', '19_Statut_arbitrage', '20_Reglement_DTN', '21_Reglement_type_commissions',
        '22_Reglement_corps_styles_diaspora']
NOMS = {
 'fr': ['Statuts', 'RI', 'Électoral', 'Discipline', 'Chambres', 'CCII', 'Éthique', 'Antidopage', 'Protection', 'Financier',
        'Licences', 'Données', 'Formation', 'Ligues', 'Clubs', 'Manipulations', 'Grades', 'Compétitions', 'Arbitrage', 'DTN',
        'Commissions', 'Diaspora'],
 'en': ['Statutes', 'IR', 'Electoral', 'Discipline', 'Chambers', 'IIAC', 'Ethics', 'Anti-Doping', 'Safeguarding', 'Financial',
        'Licensing', 'Data', 'Training', 'Leagues', 'Clubs', 'Manipulation', 'Grades', 'Competitions', 'Refereeing', 'NTD',
        'Commissions', 'Diaspora']}
AL = {'fr': r'al\.', 'en': r'paras?\.'}
ET = {'fr': ' et ', 'en': ' and '}

def main():
    lg, fichiers = sys.argv[1], sys.argv[2:]
    D = json.load(open(os.path.join(ICI, '..', 'textes', 'index_articles%s.json' % ('_en' if lg == 'en' else '')), encoding='utf-8'))
    L = dict(zip(NOMS[lg], CLES))
    lab = '|'.join(re.escape(x) for x in sorted(L, key=len, reverse=True))
    pat = re.compile(r'(?<![\w-])(' + lab + r'), arts?\. ((?:\d+(?:, ' + AL[lg] + r' \d+)?(?:, [a-z]\b)?(?:, |' + ET[lg] + r'|))+)')
    def alineas(k, a):
        return {int(m.group(1)) for x in D[k]['articles'][a]['txt'] for m in [re.match(r'^\((\d+)\)', x)] if m}
    def points(k, a):
        return {x[0] for x in D[k]['articles'][a]['txt'] if re.match(r'^[a-z]\)', x)}
    n = err = 0
    for f in fichiers:
        for i, ligne in enumerate(open(f, encoding='utf-8'), 1):
            for m in pat.finditer(ligne):
                k = L[m.group(1)]
                for part in re.finditer(r'(\d+)(?:, ' + AL[lg] + r' (\d+))?(?:, ([a-z])\b)?', m.group(2)):
                    a, al, pt = part.groups(); n += 1
                    if a not in D[k]['articles']:
                        print('%s:%d ABSENT %s art. %s' % (f, i, m.group(1), a)); err += 1; continue
                    if al and int(al) not in alineas(k, a):
                        print('%s:%d ALINÉA %s art. %s al. %s (existants %s)' % (f, i, m.group(1), a, al, sorted(alineas(k, a)))); err += 1
                    if pt and not al and pt not in points(k, a):
                        print('%s:%d POINT %s art. %s, %s' % (f, i, m.group(1), a, pt)); err += 1
    print(n, 'renvois,', err, 'anomalies')
    return err

if __name__ == '__main__':
    sys.exit(1 if main() else 0)
