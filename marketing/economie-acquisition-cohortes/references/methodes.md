# Méthode et limites

## Entrée et méthode

- devise, horizon_mois (1..36), base=nouveaux_clients_cohortes_couts_complets, cohortes_disjointes (clients et coûts affectés une seule fois). Chaque cohorte : code, nouveaux_clients et controle_clients (CRM indépendant), cout_marketing, cout_vente et controle_acquisition (finance indépendant), horizon_complet, mois 1..H ordonnés. Rapprocher coût M+V et clients exactement. Contrôles de source ne vérifient pas la réalité des pièces.
- CAC complet = (coût marketing + coût vente)/nouveaux clients. CAC global = somme coûts/somme clients, uniquement si contrôles et disjonction confirmés ; inclut coûts sans client. Aucun ratio quand dénominateur nul.
- Contribution mois = revenu net - coût variable ; contribution avant acquisition = somme mois, contribution nette = somme - coûts acquisition. Revenus nets peuvent être négatifs (avoirs), coûts non négatifs ; cas sans client impose revenu et coût variable nuls. Si horizon incomplet ou mois inconnu, contribution d'horizon et payback indisponibles.
- Récupération observée : premier âge où somme des contributions >= coût d'acquisition ; récupération maintenue = premier âge à partir duquel le cumul ne repasse plus sous coût sur l'horizon observé. Si non atteint, null ; aucun client = pas de payback. Coût zéro et client présent : mois 0 possible, sauf contribution négative ensuite. Les coûts fixes généraux, fiscalité et trésorerie ne sont pas inclus ; la contribution n'est pas un bénéfice comptable.
- Pas de LTV prédite, de survie ni de marge future garantie. Comparer âges identiques, saisonnalité/segment et qualité d'affectation. Payback par contribution, non cash.

Références : [Stripe, CAC SaaS: A guide for businesses](https://stripe.com/resources/more/cac-in-saas), [Stripe, période de rentabilisation du CAC](https://stripe.com/fr/resources/more/what-is-the-cac-payback-period). Retenir les définitions de coût et récupération, pas un seuil universel.
