# Recette technique lot 03 — 02/12/2026
## Python réellement exécuté
Commande : python test_sociaux.py dans un répertoire contenant le moteur et le fichier de test. Résultat : Ran 47 tests in 1.206s — OK. Tests unitaires et CLI, données synthétiques.
Git blob moteur local : 2b8edc8742c28e7cc59ed0eb8790c2399526b585 ; blob GitHub créé : identique.
Git blob tests local : 33c66f3c6c42260f5e5fa70a490c22347025b2d1 ; blob GitHub créé : identique.
SHA256 moteur : ddf6cf66d0b79ef9c3f0448e4e229833bed5065fe14706474fdb9e5bfabbf516
SHA256 tests : e8f0bea4355e72bb21522ea0e63597a663ab360c039e1b8a93b76eac6d71f049
Trois copies autonomes identiques de chaque blob ; 47 tests uniques, pas 141. Pas de prétention à une couverture exhaustive. Le benchmark RH-04 n'a pas été réexécuté dans ce lot.
## Contrôles statiques réellement exécutés
38/38 contrôles ciblés :
- PASS entretiens-annuels-name
- PASS entretiens-annuels-description
- PASS entretiens-annuels-license
- PASS entretiens-annuels-refs
- PASS entretiens-annuels-frontmatter
- PASS entretiens-annuels-privacy
- PASS entretiens-annuels-asset
- PASS entretiens-annuels-line-budget
- PASS gepp-name
- PASS gepp-description
- PASS gepp-license
- PASS gepp-refs
- PASS gepp-frontmatter
- PASS gepp-privacy
- PASS gepp-asset
- PASS gepp-line-budget
- PASS reporting-rh-name
- PASS reporting-rh-description
- PASS reporting-rh-license
- PASS reporting-rh-refs
- PASS reporting-rh-frontmatter
- PASS reporting-rh-privacy
- PASS reporting-rh-asset
- PASS reporting-rh-line-budget
- PASS analyse-turnover-name
- PASS analyse-turnover-description
- PASS analyse-turnover-license
- PASS analyse-turnover-refs
- PASS analyse-turnover-frontmatter
- PASS analyse-turnover-privacy
- PASS analyse-turnover-asset
- PASS analyse-turnover-line-budget
- PASS rh/gepp/assets/exemple-calcul.json-schema
- PASS rh/reporting-rh/assets/exemple-calcul.json-schema
- PASS rh/analyse-turnover/assets/exemple-calcul.json-schema
- PASS catalogue
- PASS blobs-moteur
- PASS blobs-tests
## À réaliser
28 cas comportementaux du lot 03 dans les environnements cibles, validation complète du format, revue de sources et métier/juridique, test du calculateur RH-04, essais d'installation et déclenchement natifs, conditionnement. Les données réelles ne sont pas testées ; la qualité et confidentialité restent à valider. Aucun test natif affirmé.
