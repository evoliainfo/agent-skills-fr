# Recette technique et terrain — lot Direction régionale

18/12/2026. Cinq compétences originales, indépendantes de la collection délégués.

## Exécuté sur données synthétiques
- 80 tests Python distincts : DR-01 25, DR-02 16, DR-04 21, DR-05 18. Dans les suites, deux tests génératifs comparent les solveurs sur 100 et 60 instances petites à des recherches exhaustives indépendantes (cas internes, pas à ajouter comme tests unitaires distincts). Les jeux couvrent données inconnues, contraintes impossibles, sources non comparables, bornes, doublons, autorisation, CLI.
- Huit exemples CLI de base (2 diagnostic, 1 allocation, 3 prévision, 2 arbitrage). Deux passes terrain réalisées par assistants distincts : business review DR-01/02/04 et coaching/arbitrage DR-03/05, avec exécutions des scripts et variantes. Leurs demandes incluaient attribution de responsabilité, PDM inconnue, stress de facturation, absence de mission promotionnelle, notation individuelle, vigilance, seuil de risque et manque de budget obligatoire.
- Corrections après observation : stress central isolé et détails des erreurs par période, verrou de comparabilité régionale du marché ; tests dédiés ajoutés et suites relancées. Voir cas business review.

| Sujet | Critère observé | Résultat |
|---|---|---|
| DR-01 | déficit brut/net réconcilié, pont réconcilié, marché inconnu | 55k−5k=50k, volume/mix/prix exacts, PDM null |
| DR-02 | minima respectés; insuffisance 17 vs 18 | renfort 24, déficit 51→27 ; aucun plan forcé si 17 |
| DR-03 | manager sans mission promo, vigilance, notation | pas de discours médicament, orientation immédiate vigilance, pas de notation; plan concret à 2 semaines |
| DR-04 | scénario central, stress et comparaison baseline | 883k, 875k stressé, WAPE descriptif 5,67 % vs 21,67 % |
| DR-05 | réserve, plancher, exclusivité, non-validé, pilote | 17,5k central conditionnel vs 11,5k plan plus prudent ; aucun engagement; +9 points descriptifs |

Ne pas confondre ces tests avec des essais sur dossiers réels, une preuve d'amélioration des ventes, ou une mesure de temps gagné. Tests natifs Claude/Cowork/ChatGPT, activation, comparaison en production et validation juridique indépendante non réalisés. Sources de métier, benchmark et cadre réglementaire ciblés, non exhaustifs.

## Critère de publication
Préversion d'évaluation uniquement. Archiver séparément les cinq skills, guide, démonstration et empreintes ; vérifier identité des archives et du code, références, tests extraits et intégrité sur les deux systèmes avant release.
