---
name: prevision-regionale-pharma
description: "Construire et challenger une prévision régionale pharmaceutique avec scénarios prudent, central et haut, distinguer facturé et attendu, mesurer WAPE, biais et erreur par horizon sur snapshots historiques."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DR-04"
  langue: "fr"
---

# Prévision régionale et fiabilité du forecast

**Décision attendue :** quel atterrissage est défendable, quel écart risque de subsister, comment savoir si les prévisions sont fiables ?

1. Lire `references/cadre-reglementaire.md` et `references/methodes.md`. Fixer date de cut-off, période, canal, CA net réalisé, objectif même base, portefeuille non chevauchant et comptes. Ne pas assimiler pipeline, commandes ou sell-out au CA réalisé.
2. Préparer les trois composantes restantes (prudente, centrale, haute) par territoire agrégé, en incluant retours/avoirs attendus, délai de livraison/facturation et contraintes de stock. Exiger justification et source pour chaque scénario ; sans donnée, indiquer inconnu et ne pas compléter la région. Le central n'est pas une espérance statistique. Ne pas attribuer de probabilité non calibrée.
3. Exécuter `scripts/prevision.py` mode scénario avec `assets/exemple-scenario.json`. Calculer atterrissages, écarts à objectif et amplitudes, jamais d'engagement. Tester un retard de livraison ou avoir additionnel avec le mode stress central isolé et `assets/exemple-stress.json` ; ne pas modifier une seule borne et prétendre disposer d'un nouveau triplet cohérent.
4. Exécuter mode backtest avec `assets/exemple-backtest.json` sur snapshots gelés avant période de réalisation, horizons identiques, réalisations closes et baseline définie ex ante. Comparer MAE, WAPE (dénominateur somme des CA réalisés absolus) et biais signé ; pas de précision garantie. Aucune fuite de données, aucun mélange d'horizon ou suppression des échecs. Sans comparabilité ou série suffisamment représentative, limiter aux constats descriptifs.
5. Restituer `assets/revue-prevision.md` : réalisé, hypothèses, scénario, risques, dates des confirmations, baseline, erreur passée et décision de gestion. Ne pas promettre un CA ni modifier un objectif.
