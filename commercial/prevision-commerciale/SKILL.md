---
name: prevision-commerciale
description: "Construire trois scénarios de commandes nettes B2B à horizon fixé, simuler un retard isolé et mesurer la précision de prévisions historiques à horizon constant. Utiliser pour forecast direction commerciale; pas pour extrapoler un CA comptable ou promettre des probabilités."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DC-03"
  langue: "fr"
---

# Prévision commerciale

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json` et `assets/exemple-backtest.json`. Si Python 3 disponible, exécuter `scripts/forecast.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Cadrer devise, date de gel, fin de période, commandes acquises, objectif, pipeline ouvert sans doublon avec les acquis. Confirmer que les probabilités bas/central/haut représentent des probabilités conditionnelles de signature avant la fin (sources historiques ou jugement documenté). Si aucune preuve ou convention, demander hypothèses validées ; ne pas inventer.
2. Lire la méthode et les deux exemples. Utiliser le mode scenario pour calculer les trois valeurs conditionnelles. Ne pas inclure les dossiers hors période ou échus non replanifiés. Un retard spécifié retire uniquement la contribution centrale de l'opportunité visée ; garder les trois scénarios initiaux.
3. Utiliser le mode backtest pour quantifier biais, MAE, WAPE et baseline, sur snapshots gelés au même horizon et résultats connus. Ne jamais recalibrer sur données futures ni comparer horizons différents. Lire les erreurs par période ; indiquer la taille d'échantillon et limites.
4. Produire note avec fourchette conditionnelle, écart cible, stress, actions et prochaines dates de revue. Pas de quantile, intervalle de confiance ou promesse de revenu. L'acquis est une commande, pas une facture reconnue.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
