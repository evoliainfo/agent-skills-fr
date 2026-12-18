---
name: plan-action-investissement-pharma
description: "Construire un plan d’action stratégique régional pharma, arbitrer les dépenses autorisées sous budget, comparer contribution prudente/centrale/haute et mesurer un pilote sans prétendre prouver une causalité."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DR-05"
  langue: "fr"
---

# Plan d'action et arbitrage des investissements régionaux

**Décision attendue :** quelles initiatives autorisées financer, quel coût et résultat conditionnel, quel protocole de mesure et quand arrêter ?

1. Lire `references/cadre-reglementaire.md` et `references/methodes.md`. Partir des écarts diagnostiqués, des contraintes et des priorités nationales. Classer actions en obligations (non arbitrables), initiatives de service/logistique/formation interne, actions commerciales autorisées. Aucune initiative promotionnelle tant que catégorie, canal, validation et conditions sont inconnus.
2. Réserver d'abord les dépenses obligatoires et de conformité ; ne jamais sacrifier vigilance ou obligation à la rentabilité. Définir budget disponible, coût additionnel complet par action, contribution incrémentale basse/centrale/haute avant coût (cohérence de marge, période, source, hypothèse de causalité). Exclure effets redondants ; mettre alternatives mutuellement exclusives dans un groupe. Ne pas monétiser des résultats cliniques ou la prescription.
3. Si toutes conditions sont attestées, utiliser `scripts/arbitrage.py` mode portefeuille selon `assets/exemple-investissement.json`. Sélectionner un sous-ensemble de 15 initiatives maximum maximisant le résultat central conditionnel après coût sous le budget, la limite prudente et les groupes exclusifs. Les actions non approuvées sont exclues, les bénéfices ne sont pas des garanties. Comparer à ne rien engager en dehors des obligations et à un plan plus prudent. Si toutes les options sont déficitaires, proposer de ne pas investir davantage.
4. Définir un pilote avec unité d'analyse agrégée, période avant/après, groupe de comparaison pertinent, métrique, calendrier, critère de succès, seuil d'arrêt. Utiliser mode pilote `assets/exemple-pilote.json` uniquement sur bases comparables et tendances préalables examinées. Mesurer différence des évolutions, sans l'interpréter automatiquement comme causalité. Contrôler saison, prix, rupture, sélection et effets concurrents.
5. Livrer `assets/plan-action-regional.md`, registre des hypothèses, alternatives, budget engagé/non engagé, mesures et décision à prendre, rôles et dates. Aucune commande ni validation de dépense automatique.
