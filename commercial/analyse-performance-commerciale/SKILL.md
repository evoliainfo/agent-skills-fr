---
name: analyse-performance-commerciale
description: "Analyser le CA net HT, écarts à objectif, contributions au déficit, croissance et marge directe par segment B2B comparable. Utiliser pour business review et décisions correctrices; pas pour calculer des comptes statutaires ni évaluer individuellement les salariés."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DC-01"
  langue: "fr"
---

# Analyse de performance commerciale

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/performance.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Lire les ressources communes et la méthode. Confirmer période close, durée et périmètre identiques, objectifs de même période, CA net HT, coûts directs selon définition stable, données source. Si la comparaison n'est pas valide, isoler le périmètre comparable ou refuser le total.
2. Préparer les données selon l'exemple (codes de segments, montants en devise). Exécuter le calculateur. Comparer les totaux de sortie aux extraits autorisés. Un écart net peut cacher des déficits et des excédents ; ne pas sommer des parts nettes trompeuses.
3. Distinguer variations de CA et contribution directe. Si un coût manque, ne pas annoncer une marge totale. Examiner poids des déficits, marge absolue et taux de marge, puis demander preuves sur prix, mix, volumes, retours ou calendrier avant de conclure à une cause. Le calcul ne décompose pas les effets prix-volume-mix sans données unitaires.
4. Sortir la note décisionnelle. Proposer au maximum trois actions vérifiables ; ne pas imposer de baisse de prix pour compenser une baisse de CA. Contrôler que déficit brut moins excédents réconcilie l'écart net.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
