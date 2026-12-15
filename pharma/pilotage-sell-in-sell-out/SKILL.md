---
name: pilotage-sell-in-sell-out
description: 'Pilote sell-in, sell-out, stocks et disponibilité par produit en officine : rapprochement stock-flux, couverture, réassort conditionnel et évaluation des actions autorisées. Ne conseille ni délivrance ni promotion non conforme.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "DP-04"
  langue: "fr"
---

# Pilotage sell-in et sell-out

## Mission
Relier flux commerciaux et disponibilité, sans pousser au surstock ni déduire l'usage clinique. Le sell-in facturé au compte et le sell-out aux consommateurs sont deux mesures différentes ; l'un ne permet pas de fabriquer l'autre.

## 1. Cadrer
Lire `references/cadre-reglementaire.md` et `references/qualite-donnees.md`. Identifier catégorie produit, SKU, unité, officine ou périmètre agrégé, canal direct/grossiste, dates de stock, période de sorties, livraisons effectivement réceptionnées, retours et ajustements. Exiger autorisation et règles promotionnelles avant toute action terrain. Sans statut confirmé, aucune animation/merchandising/formation produit ni offre.
## 2. Rapprocher
Lire `references/stock-et-flux.md`. Vérifier stock début + réceptions − sorties − retours fournisseur + ajustements documentés = stock fin ; distinguer facturation, réception et commande. Si Python, lire `references/utilisation-calculateur.md` et utiliser `scripts/calculs-pharma.py` en mode stock. Si résidu non nul ou incomplet, suspendre couverture et réassort proposés ; demander vérification. Aucune correction de bouclage.
## 3. Estimer couverture et besoin
Lire `references/couverture-reassort.md`. Calculer vitesse de sortie sur période connue et homogène, couverture et besoin théorique avec hypothèses de délai, intervalle de revue, stock de sécurité, commandes confirmées et engagements. Zéro sortie ne signifie pas couverture infinie utile : non calculable. Contrôler péremption, rupture passée, disponibilité, saison et conditionnements. La quantité théorique n'est jamais une commande ; le pharmacien valide indépendamment, dans le cadre autorisé.
## 4. Préparer une action et sa mesure
Lire `references/activation-officinale.md`. Uniquement actions permises et supports approuvés : disponibilité, logistique, assortiment, formation autorisée et, si catégorie le permet, merchandising validé. Pour médicament, produits à restrictions ou statut inconnu, ne pas générer de promotion ; obtenir validation réglementaire. Aucune animation pour préparations nourrissons interdite par le cadre. Mesurer avant/après avec périodes comparables et facteurs concurrents. Ne pas attribuer causalité sans preuve.
## 5. Livrer
Utiliser `assets/diagnostic-stock.md` et `assets/fiche-action-officine.md`. Tableau stock/flux, résidu, couverture, hypothèses, quantité théorique si admissible, limites et actions approuvées à confirmer. Aucun envoi de bon de commande, aucune décision clinique ni promesse commerciale.
