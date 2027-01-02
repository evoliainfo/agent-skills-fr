---
name: onboarding-adoption-risque-client
description: "Piloter jalons de valeur vérifiables, adoption, échéances de renouvellement, signaux de risque et file d'actions Customer Success sous capacité ; utiliser pour plan de succès et QBR sans score prédictif inventé."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "SC-05"
  langue: "fr"
---

# Onboarding et risque client

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/onboarding.py` avec le chemin du JSON (Python 3 standard, aucun réseau). Si données manquantes, demander seulement le nécessaire ; réconcilier avant décision.

1. À la reprise d'un compte, identifier objectifs convenus, sponsor, cas d'usage, première valeur et critères d'acceptation observables. Définir un jalon mesurable (par ex. export validé, équipe autonome sur une tâche, volume convenu atteint), date, preuve, criticité contractuelle ou métier validée. Une formation terminée ne prouve pas l'adoption.
2. Vérifier date de revue, données d'usage autorisées, blocages et échéance de renouvellement ; documenter les preuves et inconnues. Le calculateur travaille sur les jalons déjà définis. Il ne recueille pas d'usage ni de sentiment et ne fabrique pas un health score. Ne pas assimiler absence de données à bonne santé ni faible usage à résiliation.
3. Classer critiques en retard, autres retards, données périmées, renouvellements proches/échus et suivi courant ; les statuts sont des signaux de revue, pas une prédiction. Examiner causes, impacts, dépendances, responsabilité et solution ; en cas d'incident, traiter via SC-01 si disponible mais ce skill reste autonome.
4. Chiffrer effort nécessaire à une prochaine action utile, sous capacité disponible ; exposer la liste non couverte pour arbitrage (ne pas écarter un compte important faute de place). Ne pas trier uniquement par montant du contrat. Vérifier disponibilité interfonctionnelle, dates et engagement client avant de proposer un plan.
5. Préparer QBR : objectif et baseline, preuve de valeur, écart, utilisation/qualité, risques confirmés, feuille de route avec responsable/date/critère, décision demandée. MRR exposé est descriptif et non pondéré, aucune prévision de revenu sauvé. Pas d'upsell forcé ; proposer expansion uniquement si valeur constatée et besoin exprimé.

Restituer avec `assets/note-decision.md`. Séparer proposition, validation humaine et résultat mesuré.
