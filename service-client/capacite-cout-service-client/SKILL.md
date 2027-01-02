---
name: capacite-cout-service-client
description: "Mesurer charge et coût du support, réconcilier backlog et réouvertures, dimensionner un scénario de capacité hebdomadaire ; utiliser pour arbitrer horaires, renfort ou amélioration de processus."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "SC-02"
  langue: "fr"
---

# Capacité, backlog et coût du service

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/capacite.py` avec le chemin du JSON (Python 3 standard, aucun réseau). Si données manquantes, demander seulement le nécessaire ; réconcilier avant décision.

1. Organiser une file de tickets et une semaine comparables : ouverture, nouveaux, réouvertures, transferts entrants/sortants, épisodes résolus et inventaire clôture indépendant. Les épisodes et clients uniques sont des unités différentes ; compter les sorties une seule fois.
2. Rapprocher coût complet sur même base : rémunération chargée, prestataires, outils, management et allocations justifiées sans double compte. Calculer coût par épisode clos, pas coût par client ni bénéfice d'automatisation.
3. Mesurer réouverture sur cohorte de résolutions arrivée au terme d'une fenêtre d'observation identique ; comparer qualité (SLA en souffrance, CSAT, incidents et erreurs de clôture) pour empêcher optimisation par clôture prématurée.
4. Simuler semaine suivante avec volume prévu, temps effectif par résolution incluant traitement et suivi, heures payées et taux productif net des pauses, réunions et formation. Évaluer sensibilité volume, mix/complexité, temps et absentéisme. Rejouer avec hypothèses alternative basse/haute, ne pas confondre capacité moyenne et SLA en pointe.
5. Soumettre coût et heures supplémentaires à validation, vérifier disponibilité/compétences, horaires, droit et budget. Si insuffisant, définir la file restant à traiter, triage et révision de la prévision. Pour automatisation, comparer coût complet, qualité, charge réallouable, temps réellement libéré, coût d'exceptions et effet mesuré ; pas d'économie de cash supposée.

Restituer avec `assets/note-decision.md`. Séparer proposition, validation humaine et résultat mesuré.
