---
name: pilotage-pipeline-commercial
description: "Diagnostiquer un pipeline B2B de commandes : couverture du reste à faire, santé des opportunités, écarts de crédibilité, valeur pondérée par conversion historique et actions de suivi. Utiliser pour revue CRM en lecture seule, pas pour forecast scénarisé ni prospection automatisée."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DC-02"
  langue: "fr"
---

# Pilotage du pipeline commercial

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/pipeline.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Cadrer objectif de commandes, acquis signé, date snapshot, fin, étapes et critères de qualification définis par l'entreprise. Vérifier que les opportunités sont ouvertes et disjointes des acquis. Éliminer doublons et comparer même horizon/segment ; pas d'ARR mélangé à des commandes.
2. Lire l'exemple et la méthode. Renseigner seuil d'inactivité décidé localement (pas de seuil universel), historique de conversion par étape à horizon comparable, montants, date de clôture attendue, dernier contact, prochaine action et qualification documentée. Ne jamais fabriquer une probabilité.
3. Exécuter le calculateur. Distinguer pipeline nominal dans la période, crédible (pas d'alerte), pondéré crédible et dossiers exclus. Couverture calculée sur le reste à faire, pas sur l'objectif entier sauf si acquis nul. Si historique manque, pondération globale inconnue. Les taux historiques restent des hypothèses et non des garanties.
4. Examiner les dossiers avec alertes, demander preuve du budget, validation acheteur, calendrier réaliste, prochaine action. L'inactivité est un signal, pas une preuve de perte. Ne pas modifier le CRM. Restituer les actions et la date de relecture plutôt qu'un classement arbitraire des collaborateurs.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
