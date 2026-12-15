---
name: analyse-secteur-pharma
description: 'Analyse un secteur commercial officinal : ventes nettes, portefeuille, couverture, concentration, potentiel documenté, segmentation et plan d’action. Compare les périodes et canaux sans inventer de parts de marché.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "DP-03"
  langue: "fr"
---

# Analyse du secteur commercial

## Mission
Comprendre la performance et la couverture d'un portefeuille officinal ; produire des priorités de développement fondées sur les faits, sans profils patients ni ciblage de prescription.

## 1. Cadrer
Lire `references/cadre-reglementaire.md` et `references/qualite-donnees.md`. Définir secteur, période, univers de comptes, familles/SKU, canal, objectifs, source marché si autorisée. Distinguer portefeuille assigné, comptes éligibles, actifs, prospectables et données non observées. Vérifier changements de secteur et transferts.
## 2. Normaliser et calculer
Lire `references/indicateurs-secteur.md`. Contrôler CA net HT, unités, périodes, retours, doublons et correspondance compte. Si Python, lire `references/utilisation-calculateur.md` et employer `scripts/calculs-pharma.py` en mode secteur sur agrégats par compte fictif/non identifiant. Si pas de Python, formules et vérification indépendante. Ne calculer part de marché, pénétration ou potentiel qu'avec univers/dénominateur documenté et comparable. L'absence de CA n'est pas une preuve d'inactivité.
## 3. Segmenter
Lire `references/segmentation-et-potentiel.md`. Séparer contribution au CA, couverture, croissance, potentiel observable et contraintes. Utiliser une segmentation explicable à partir de seuils validés et données disponibles, sans score opaque ni profil personnel. Les comptes inconnus forment une catégorie distincte. Faire ressortir comptes à forte dépendance, opportunités non confirmées, retards de service et écarts d'assortiment documentés.
## 4. Analyser et agir
Comparer périodes équivalentes, en isolant changements de périmètre et saisonnalité. Une hausse de CA peut refléter prix, volumes, mix ou stock ; ne pas la qualifier de demande finale. Relier chaque constat à une hypothèse, une vérification, une action licite, responsable et échéance. Prioriser qualité de service, couverture et potentiel justifié, non pression sur la délivrance.
## 5. Livrer
Utiliser `assets/diagnostic-secteur.md`. Synthèse, registre, indicateurs, segmentation, limites, actions et critères de suivi. Vérifier totaux, contributions, comparatifs, confidentialité et absence d'inférence de part de marché. Ne pas prétendre disposer de données de marché ou CRM non accessibles.
