---
name: analyse-depenses-achats
description: "Cartographier les factures nettes HT par catégorie, fournisseur et couverture contractuelle, réconcilier avec la source finance et identifier les concentrations. Utiliser pour revue de dépenses et stratégie achat, pas pour comptabiliser ou déclencher un paiement."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "AC-01"
  langue: "fr"
---

# Analyse des dépenses achats

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/depenses.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Confirmer périmètre, période, base factures nettes HT, devise, plan de catégories et source comptable indépendante. Dédupliquer les pièces et normaliser fournisseur/groupe économique au niveau choisi. Une ligne agrège un ensemble disjoint catégorie/fournisseur/état de contrat ; une facture ventilée ne doit pas être comptée deux fois.
2. Préparer l'exemple avec factures et avoirs en montants positifs, état de couverture contractuelle oui/non/inconnu justifié par les dates et périmètre. Aucun contrat supposé actif faute de preuve. Rapprocher le total net avec le total de contrôle finance (montant indépendant, pas la somme des mêmes lignes).
3. Exécuter le calculateur. Comparer les totaux et statuts ; si écart source ou contrôle absent, ne pas conclure sur parts de dépenses ni lancer de rationalisation. Si groupe net négatif (avoirs), expliquer pourquoi ; les ratios correspondants restent inconnus. Trier les familles et fournisseurs sur le net, identifier concentration et dépenses hors contrat.
4. Proposer 2–3 investigations : contrat réellement absent vs codification manquante, échéances de renouvellement, dispersion de prix comparables, doublons, dépendance. Préparer une revue par catégorie selon impact/risque documentés, pas un Pareto 80/20 imposé. Aucun gain promis sans comparaison de coût, qualité et volumes.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
