---
name: diagnostic-performance-regionale
description: "Diagnostiquer la performance d’une région pharmaceutique : écarts sectoriels comparables, contributions au déficit, marché et pont prix-volume-mix réconcilié. Utiliser pour décider des leviers régionaux, pas classer les délégués."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DR-01"
  langue: "fr"
---

# Diagnostic de performance régionale

**Décision attendue :** quelles causes chiffrées expliquent l'écart régional, dans quels périmètres intervenir, avec quelles vérifications ?

1. Lire `references/cadre-reglementaire.md` et `references/methodes.md`. Cadrer période, canal, produits, devise, CA net de retours/avoirs, objectif et référence, périmètre constant ou mouvements de secteurs. Distinguer marché sell-out d'un CA laboratoire sell-in. Ne pas comparer des bases hétérogènes.
2. Regrouper des territoires agrégés, non identifiants. Si Python disponible, préparer `assets/exemple-diagnostic.json` et exécuter `scripts/diagnostic.py`. Calculer écart régional, contributions des territoires au déficit brut, croissance et couverture éventuelle ; isoler données manquantes et périmètres non comparables. Ne pas masquer les territoires excédentaires par une moyenne. Pas de classement de personnes ni d'inférence de responsabilité.
3. Sur un univers produit stable et unités homogènes, exécuter le mode pont de `scripts/diagnostic.py` selon `assets/exemple-pont.json`. Réconcilier les effets volume, mix et prix avec le CA calculé et expliquer séparément les différences de périmètre/retours. Sans prix ou unité comparable, ne pas inventer l'effet.
4. Construire au maximum trois hypothèses testables : volume, mix/assortiment, prix net/retours, stock/disponibilité, couverture ou calendrier. Distinguer constat, déduction arithmétique et causalité non établie. Part de marché uniquement si numérateur/dénominateur correspondants et source autorisée.
5. Restituer `assets/note-diagnostic.md` : chiffre d'écart réconcilié, secteurs non comparables, pont, hypothèses, action/validation, responsable fonctionnel et date de revue. Si Python indisponible appliquer les formules, vérifier les totaux et annoncer la limite. Ne modifier aucun objectif ou système.
