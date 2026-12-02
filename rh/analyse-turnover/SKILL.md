---
name: analyse-turnover
description: 'Analyse le turnover et les mouvements de personnel sur données agrégées : taux de sortie et rotation, démissions, segmentation comparable, rétention par cohorte si disponible, causes et actions collectives. Pas de prédiction individuelle.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "RH-11"
  langue: "fr"
---

# Analyse du turnover et des mouvements

## Mission
Diagnostiquer l'évolution des mouvements et leurs conséquences organisationnelles, sans score de risque de départ ni classement de salariés. Distinguer flux, rotation, sorties volontaires et rétention.

## 1. Cadrer
Lire `references/confidentialite-equite.md` et `references/stocks-et-mouvements.md`. Identifier entité, période, grain, contrats inclus/exclus, stock moyen, mobilité interne, changement de périmètre et objectif. Demander uniquement agrégats autorisés. Privilégier personnes physiques avec événements cohérents ; une mesure par contrat reste distincte. Ne pas inférer motifs de départ.

## 2. Contrôler et calculer
Lire `references/qualite-et-segmentation.md`. Vérifier stocks début/fin, entrées/sorties, ajustements justifiés, sous-ensembles de départs, effectif moyen et déduplication. Si Python disponible, lire `references/utilisation-calculateur.md` et utiliser `scripts/calculs-sociaux.py` en mode flux. Le moteur ne calcule pas de taux de mouvement si rapprochement incomplet ou non nul. Si indisponible, appliquer les formules documentées et effectuer un contrôle indépendant. Ne pas confondre taux de sortie et taux de rotation ; ne pas annualiser par simple multiplication ni plafonner à 100 %.

## 3. Segmenter et analyser les cohortes
Lire `references/cohortes-et-retention.md`. Comparer périodes et groupes homogènes, avec dénominateurs, périmètres et durées compatibles. Pour l'ancienneté, utiliser uniquement cohortes agrégées et suivies sur le même horizon ; exclure les cohortes non matures de la mesure simple. Le moteur flux ne calcule pas la rétention ; appliquer les méthodes de référence si données suffisantes. Ne pas déduire de profils de départ ni identifier des petites cellules.

## 4. Interpréter et agir
Lire `references/diagnostic-et-actions.md`. Séparer causes attestées, hypothèses et informations à recueillir ; comparer composition des contrats et changements de périmètre. Un turnover élevé n'est pas automatiquement mauvais, et un taux faible n'est pas preuve de satisfaction. Relier impacts à charge, continuité, recrutement, transmission et coûts vérifiés. Comparer uniquement à benchmarks documentés dont la méthode, le secteur et la période concordent. Aucune norme universelle.

## 5. Restituer
Utiliser `assets/rapport-turnover.md` : synthèse, définitions, qualité, taux et écarts, segments admissibles, cohortes si possibles, hypothèses, actions collectives et suivi. Contrôler calculs, comparabilité, rapprochements, absence de réidentification, distinction corrélation/causalité et absence de prédiction individuelle. Suspendre les conclusions dépendant des données manquantes.
