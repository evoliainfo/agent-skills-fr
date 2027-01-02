---
name: rentabilite-campagnes-budget
description: "Auditer campagnes payantes, ROAS CPA contribution attribuée, seuil de couverture et scénarios de budget additionnel ; utiliser pour allocation média, audit paid ads et seuils d'arrêt, sans présumer d'incrémentalité."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "MG-02"
  langue: "fr"
---

# Rentabilité des campagnes et arbitrage budget

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/campagnes.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Confirmer objectif vente ou valeur économique downstream, offre, audience, destination, conversion, période de conversion, fenêtre et modèle d'attribution ; séparer commande, lead et attribution fractionnée. Vérifier qualité de tracking et rapprochement finance. Consolider coût média, création/agence et coûts variables des ventes dans même périmètre. Si coût non réconcilié, ne pas classer.
2. Auditer chaîne annonce → promesse → page → qualification → vente → service : comparer coûts, panier net, marge, qualité, taux d'annulation, offre et capacité. Pas de modification ou accès live. Si conversion finale non mesurable, diagnostic qualitatif et plan de mesure, pas de ROAS inventé.
3. Exécuter calcul sur campagnes. ROAS=revenu attribué/media, CPA média=coût media/commandes attribuées, contribution attribuée nette=revenu−variable−hors média−média. Seuil ROAS au mix et coûts actuels. C'est une vue descriptive par campagne, non une marge incrémentale : les ventes peuvent être attribuées à plusieurs canaux, ne jamais sommer ces lignes comme chiffre d'affaires.
4. Construire scénarios alternatifs de variation budgétaire, y compris sans hausse, pour même horizon. Estimer revenu additionnel par contre-factuel, idéalement expérience d'incrémentalité ; documenter source, hypothèse, coûts variables additionnels, dépenses hors média et capacité. Aucun prolongement automatique du ROAS moyen. Comparer contribution additionnelle sous plafond, vérifier dans un scénario dégradé et indiquer les inconnues qui rendent classement conditionnel.
5. Restituer recommendation de garder/tester/corriger ou ne pas augmenter avec hypothèses, budget, borne de perte, délai de maturation, qualité et règle d'arrêt. Un scénario S gagnant dans le modèle autorise seulement instruction humaine, jamais campagne ou dépense.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
