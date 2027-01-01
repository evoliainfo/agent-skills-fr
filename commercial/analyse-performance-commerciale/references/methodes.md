# Analyse de performance commerciale — référence

## Méthodes
Une ligne = segment disjoint, même devise et mêmes jours ; comparabilité qualitative à valider avant exécution. Le script contrôle la durée seulement. CA net et référence peuvent être négatifs (avoirs). Objectif et coûts directs non négatifs. Coût null accepté. Écart = CA − objectif. Déficit = max(0, objectif−CA), excédent inverse. Part de déficit = déficit local / déficit total ; null si zéro. Atteinte = CA / objectif, croissance = (CA − référence) / référence, ratios null si dénominateur non positif. Marge directe = CA − coût direct ; somme inconnue dès qu'une ligne manque. Ce n'est pas EBITDA ni résultat net ; ne pas changer de définition entre périodes.

Exemple : segment services 470 k€ vs 500 k€, intégration 120 vs 170, licences 210 vs 180 ; écart global -50 k€, déficits 80 k€, excédents 30 k€. Marge directe totale 344 k€ vs 338 k€. La croissance du CA n'implique pas que la marge progresse au même rythme.

Sources : [Zoho – même fenêtre de comparaison](https://www.skills.sh/zoho/zoho-billing-ai/sales-performance-analysis) et [Salesforce – Revenue Insights](https://help.salesforce.com/s/articleView?id=sales.revenue_insights.htm&language=en_US&type=5), méthode indépendante sans intégration connecteur.
