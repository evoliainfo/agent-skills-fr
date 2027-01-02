---
name: voix-client-satisfaction
description: "Calculer NPS, CSAT, couverture d'enquête et thèmes de feedback ; utiliser pour voix du client, analyse des irritants, comité qualité, comparaison de segments ou plan d'amélioration."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "SC-03"
  langue: "fr"
---

# Voix du client et satisfaction

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/satisfaction.py` avec le chemin du JSON (Python 3 standard, aucun réseau). Si données manquantes, demander seulement le nécessaire ; réconcilier avant décision.

1. Cadrer population invitée, période, méthode et question exacte. Ne pas mélanger NPS relationnel, NPS post-transaction et CSAT ; même échelle, unité, point de parcours et fenêtre par segment disjoint. Dédupliquer au niveau répondant dans chaque enquête selon règle écrite ; exclure invalides, garder les non-répondants.
2. Calculer distributions, taille et taux de réponse, NPS en points, CSAT en part de notes 4/5 ; mettre les bases à côté des scores. Ne pas moyenner les scores de segments, agréger les effectifs. Signaler biais de non-réponse et de sélection, petits échantillons, changement de canal ; les bornes extrêmes ne sont pas un intervalle de confiance.
3. Coder les verbatims autorisés en thème primaire mutuellement exclusif par unité de feedback ; conserver sans thème, coder manuellement un échantillon de contrôle et documenter désaccords. Conserver les liens internes vers les éléments anonymisés, pas de citation inventée. Volume d'un thème n'est pas prévalence population ; un incident rare critique mérite escalade séparée.
4. Restituer deux ou trois irritants concrets avec exemples anonymisés, fait vs hypothèse de cause, fréquence, segment et coût/effet observé ; proposer propriétaire, action correctrice, mesure et garde-fou. Enquête de suivi à population et fenêtre comparables, vérifier taux de réponse et qualité de traitement ; ne pas pousser les seuls clients satisfaits à répondre.

Restituer avec `assets/note-decision.md`. Séparer proposition, validation humaine et résultat mesuré.
