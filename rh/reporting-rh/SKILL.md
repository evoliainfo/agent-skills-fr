---
name: reporting-rh
description: 'Produit un reporting social et tableau de bord RH à partir d’agrégats : effectifs, ETP, flux, rotation, absences, formation, masse salariale, écarts et commentaire décisionnel. Contrôle les sources et rapprochements ; ne remplace pas une déclaration légale.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "RH-10"
  langue: "fr"
---

# Reporting RH et tableau de bord social

## Mission et déclenchement
Produire une synthèse périodique décisionnelle, avec chiffres traçables et comparables, pour RH, direction ou dialogue social selon finalité. Ne pas certifier la paie, remplir une DSN, un index réglementaire ou une BDESE complète à partir d'un tableau de bord interne.

## 1. Cadrer
Lire `references/confidentialite-equite.md` et `references/cadrage-et-sources.md`. Définir entité, unité, population, dates, fréquence, destinataire, effectif physique/ETP, flux externes/internes, budget/objectif et comparatifs. Déterminer le grain des fichiers ; n'utiliser que des agrégats autorisés. Ne pas demander un export nominatif ou une DSN brute.

## 2. Normaliser et rapprocher
Lire `references/qualite-et-rapprochements.md` et `references/stocks-et-mouvements.md`. Tenir registre de données : indicateur, numérateur, dénominateur, valeur, unité, source, page/cellule, période, méthode, statut et limite. Séparer stocks à date, moyennes, événements et montants cumulés. Contrôler cohérence des périmètres, totaux, doubles comptes, périodes et changements de méthode. Rapprocher début/fin et mouvements, suspendre les taux concernés si non rapprochés. Une donnée absente reste null ; un zéro doit être attesté.

## 3. Calculer et interpréter
Lire `references/dictionnaire-indicateurs.md`. Si Python disponible, lire `references/utilisation-calculateur.md` et utiliser `scripts/calculs-sociaux.py` en mode reporting sur les valeurs contrôlées. Si indisponible, refaire les calculs avec mêmes conventions et vérification indépendante. Ne pas additionner des taux, mélanger ETP et têtes ou multiplier un taux mensuel par 12 pour un résultat annuel sans méthode explicite. Pour chaque évolution distinguer ampleur, cause établie/hypothèse, conséquence, contrôle à réaliser et action. Une variation d'absence n'établit pas une cause de santé ; une hausse de masse salariale n'établit pas une hausse des salaires individuels.

## 4. Comparer et restituer
Lire `references/comparaisons-et-visualisation.md`. Comparer N/N-1 et budget sur périodes et conventions identiques ; écart en points pour taux, variation relative si base positive. Restituer avec `assets/tableau-indicateurs.md` et `assets/note-direction.md` : synthèse, qualité, tableau, explication, actions et annexes de calcul. Si un indicateur dépend de données masquées, préserver le masquage dans les totaux et exports. Graphiques seulement utiles : séries temporelles, barres de flux, comparaison réelle/cible ; unités, périodes, source, pas de points inventés.

## Contrôle final
Rapprochement stocks-flux, ratios et unités, agrégats et confidentialité, cohérence des comparatifs, limites et sources, actions réalistes. Suspendre les conclusions dépendantes d'une anomalie ; ne pas bloquer les indicateurs indépendants et valides. Distinguer reporting de gestion et obligations sociales à confirmer.
