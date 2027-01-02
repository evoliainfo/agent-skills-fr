---
name: economie-acquisition-cohortes
description: "Comparer coûts complets d'acquisition, contribution réalisée par cohorte, rentabilité et récupération observée du CAC à horizon comparable ; utiliser pour unit economics, CAC et rétention économique, sans inventer une LTV."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "MG-01"
  langue: "fr"
---

# Économie de l'acquisition et cohortes

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/cohortes.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Confirmer stratégie, segment, définition du nouveau client (premier achat payé ou contrat signé non annulé suivant règle), date d'entrée, horizon depuis acquisition et fenêtre d'affectation des coûts. Séparer essai gratuit, leads, réactivation et clients existants. Pour cycle B2B long, rattacher coûts marketing et vente au même ensemble de nouveaux clients, documenter allocation des coûts mutualisés et décalage. Éviter comparaison mensuelle naïve coût du mois / ventes du mois.
2. Préparer cohortes disjointes au même âge et unité, avec coûts d'acquisition complets (média, agence, création, outils, temps d'acquisition marketing, SDR/vente et commissions ; aucune duplication avec coûts variables de service) ; rapprochement indépendant finance/CRM. Ne pas confondre coût média par lead et CAC complet. Inclure cohortes sans client : coût d'échec n'est pas nul.
3. Par mois d'âge, revenu net HT effectivement réalisé et coûts variables de livraison/service (produit, logistique, support incrémental, frais, remboursement traité dans revenu). Inclure clients résiliés dans dénominateur initial ; documenter remboursement/avoirs tardifs, qualité de service et horizon complet. Zéro explicite si aucun revenu, null si inconnu.
4. Exécuter le calculateur. Comparer CAC, contribution avant/après acquisition, contribution par client, ratio à horizon fixe, premier franchissement et récupération maintenue jusqu'au terme observé. Ne jamais présenter le délai observé en marge comme délai de trésorerie. Un CAC faible peut être défavorable si clients peu rentables. Ne pas extrapoler une LTV depuis 3 mois, ni utiliser règle universelle LTV/CAC.
5. Pour décider d'investir, vérifier réachat/activation, mix de clients, rétention, marges, coût du support, capacité et cash ; proposer test limité ou correction de l'offre, avec seuil de contribution et horizon de revue. Un historique non causal ne garantit pas la rentabilité marginale future.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
