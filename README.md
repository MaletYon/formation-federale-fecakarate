# FECAKARATE · Formation fédérale continue · Federal continuing training

<p><img src="ndap-sukulu/img/fecakarate_logo.png" alt="Logo de la FECAKARATE" height="64"></p>

**Français.** Formation continue de la Fédération camerounaise de karaté (FECAKARATE), du licencié au Bureau exécutif. Chaque parcours commence par le tronc du licencié, puis se spécialise selon la fonction. La progression est stricte : une capsule ou un module ne s'ouvre que lorsque le précédent est validé. Chaque unité de vingt minutes comprend un texte, une vidéo et un quiz. Tout le contenu et toute l'interface existent en français et en anglais, de même valeur.

**English.** Continuing training of the Cameroon Karate Federation (FECAKARATE), from the ordinary licence holder to the Executive Board. Every pathway starts with the licence holder core, then specialises by function. Progression is strict: a capsule or module only opens once the previous one is validated. Each twenty-minute unit comprises a text, a video and a quiz. All content and the whole interface exist in French and English, with equal authority.

Le contenu vise exclusivement les textes fédéraux refondus (Statuts et vingt et un textes d'application), dans les versions soumises à l'AGE et au CA. Chaque affirmation renvoie à l'article qui la fonde.

## Structure du dépôt · Repository layout

```text
FECAKARATE/
├── README.md                    présentation bilingue, structure, mise à jour
├── LICENSE.md                   CC BY-NC-SA 4.0 (contenu), MIT (code)
├── .gitignore                   exclut _reprise, corrigés, banques en clair, accès, vidéos sources
├── programme/                   le programme fédéral de formation
│   ├── fr/  en/                 programme, catalogue, parcours (PDF, Word, Markdown)
│   └── parcours.json            source unique : unités, durées, parcours ordonnés par fonction
├── textes/                      les 22 textes de référence, versions des dossiers AGE et CA
│   ├── fr/  en/                 PDF des textes
│   └── index_articles.json      index article par article, base du contrôle des renvois
├── tronc/                       L1 à L8, le tronc du licencié (porte d'entrée de tous les parcours)
│   └── L1/ … L8/
│       ├── fr/  en/
│       │   ├── capsule.md       texte de 20 minutes, quatre versions d'âge
│       │   ├── quiz.json        questions sans les réponses (les réponses restent privées)
│       │   └── video.md         script style A
│       └── sous-titres/         .vtt français et anglais
├── complements/                 C1 à C5, compléments facultatifs du licencié
├── socle/                       R1 à R3, niveau socle des modules 20, 18 et 19
├── modules/                     M01 à M33, découpés en séquences de 20 minutes
│   └── M01/ … M33/
│       ├── fr/  en/
│       │   ├── sequences/       S01.md, S02.md, … dans l'ordre imposé
│       │   ├── activite.md      activité pratique
│       │   ├── livrable.md      renvoi au modèle de rapport fédéral (M01 à M47)
│       │   └── video.md
│       └── sous-titres/
├── videos/                      vidéos rendues (lien de publication), une par capsule et par module
│   └── _sources/                scripts, voix, storyboards (privé)
├── i18n/                        interface bilingue
│   ├── fr.json  en.json         chaînes de l'interface NDAP SUKULU
│   └── glossaire_fr_en.md       terminologie juridique et sportive de référence
├── attestations/                modèle bilingue, code QR, signatures
├── generateurs/                 capsules, quiz, vidéos, PDF et Word, traduction
├── outils/
│   ├── verifier_renvois.py      contrôle chaque (texte, article, alinéa) contre l'index
│   ├── verifier_traduction.py   parité FR/EN, glossaire, renvois identiques
│   └── publier_ndap.py          construit et scelle le paquet NDAP SUKULU
├── ndap-sukulu/                 salle de classe publiée, scellée, progression verrouillée
│   ├── index.html               en ligne (GitHub Pages)
│   ├── telephone/               édition téléphone
│   └── NDAP_SUKULU_FCK_ordinateur.zip   édition hors ligne
├── verification/                page publique de vérification des attestations
├── _reprise/                    (privé) notes pour reprendre une session de travail
└── a_supprimer/                 anciennes versions
```

Les banques de questions avec réponses, les corrigés des livrables, les comptes et la clé du contenu restent dans `COURS\Prototypes\Ndap Sukulu\cours\FECAKARATE`, jamais publiés.

## Cas pratiques · Case studies

Chaque module M01 à M33 comporte un cas pratique obligatoire, sur pièces, dans la Ligue régionale de karaté de PuthKelle (fictive). Le participant télécharge les pièces (CSV en français ou en anglais) et le modèle de rapport fédéral Version 2, remplit le modèle puis saisit ses constats chiffrés sur la plateforme, qui les corrige aussitôt. Le module s'enchaîne strictement : chaque séquence (texte et quiz de 5 questions), puis le cas pratique réussi, puis le quiz final. Le meilleur score du cas figure sur l'attestation. Toutes les données sont fictives.

Each module M01 to M33 includes a compulsory case study on documents, set in the fictitious PuthKelle Regional Karate League. Participants download the documents (CSV in French or English) and the federal report template, fill it in, then enter their findings on the platform, which marks them at once. The module runs in strict order: each sequence (text and 5-question quiz), then the case study passed, then the final quiz. The best case score appears on the certificate. All data are fictitious.

## Progression stricte · Strict progression

1. Le tronc L1 à L8 se valide chaque saison. Il ouvre tout le reste.
2. Un parcours se suit dans l'ordre fixé par `programme/parcours.json`. Une séquence, une capsule ou un module ne s'ouvre que lorsque le précédent est validé (quiz d'au moins 70 % et, pour un module, livrable accepté).
3. Aucune unité ne peut être sautée, ni par le participant ni par un formateur.
4. Mission ponctuelle : le module de la mission est passé à la désignation, ou achevé avant la fin de la mission.
5. Délégués : tronc et module 33 achevés dans le délai de la convocation.

## Accès · Access

Accès réservé aux licenciés avec l'identifiant fédéral et le mot de passe remis par le Secrétaire général. Le tronc du licencié est facultatif mais fortement recommandé pour le licencié sans fonction.
