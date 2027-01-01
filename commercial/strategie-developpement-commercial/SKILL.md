---
name: strategie-developpement-commercial
description: "Arbitrer des initiatives de conquête et développement de comptes B2B en comparant contributions, coût, heures, réserve et scénario prudent. Utiliser pour allouer un budget commercial fini et construire un plan testable; pas pour prédire causalement les ventes ni affecter les personnes."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DC-05"
  langue: "fr"
---

# Stratégie de développement commercial

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/portefeuille.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Cadrer l'objectif (contribution incrémentale, pas chiffre d'affaires brut), horizon unique, budget, réserve, heures nettes disponibles, seuil prudent, décideur. Segmenter comptes via potentiel étayé, besoin client, capacité, rentabilité et risque ; aucune collecte nominative. Lister les initiatives autorisées et hypothèses (coûts, heures, résultat avant coût d'initiative).
2. Lire méthode et exemple. Fournir au maximum 15 initiatives avec code pseudonyme de compte ou groupe d'actions incompatibles, coût et heures, trois contributions incrémentales après coûts directs de la vente mais avant coût du projet. Si bénéfices recouvrants, séparer ou regrouper ; le script impose au plus une initiative par groupe/compte mais ne détecte pas les synergies et doubles comptes intergroupes.
3. Exécuter l'arbitrage exact. Maximiser contribution centrale nette sous budget, réserve, heures, seuil prudent et exclusivité ; montrer le compromis si le seuil change. Si aucun plan admissible, demander une décision sur hypothèses ou contraintes, ne jamais les relâcher tacitement. Aucun engagement de dépense.
4. Produire plan opérationnel : comptes à confirmer, proposition de valeur, hypothèses preuves/indicateurs, coûts, responsable fonctionnel et jalons. Comparer au statu quo, tester sur petit pilote autorisé ; mesurer contribution réellement observée sans attribuer automatiquement la causalité.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
