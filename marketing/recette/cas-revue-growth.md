# Cas synthétique — comité Growth

Entreprise fictive, cinq vues indépendantes (cohortes, campagnes, funnel, test et attribution) : ne pas additionner leurs montants ni prétendre qu'ils constituent un dataset unique. Chaque JSON est autonome et possède une note de décision.

| Décision | Données | Résultat et action |
|---|---|---|
| Acquisition | A 60 clients, coût 12 k€, contribution 3 mois 7,5 k€. B 25 clients, coût 10 k€, contribution 12 k€. | A CAC 200 €, net −4,5 k€ ; B CAC 400 €, net +2 k€, payback mois 3. Investiguer la qualité et rétention de A. Pas de LTV prédite. |
| Campagnes | A ROAS 4, revenu attribué 20 k€, variable 16 k€, média 5 k€, autres 0,5. B ROAS 3, revenu 15 k€, variable 7,5 k€, média 5, autres 0,5. | Attribution nette A −1,5 k€, B +2 k€. Seuils ROAS 5,71 / 2,14. Scénarios marginaux à plafond 5 k€ : S0=0, S1 A −1,2 k€, S2 B +1,3 k€ pour 3,2 k€ de dépenses. Instruire S2 sous test de causalité et stress. |
| Funnel | 10 000 → 1 000 → 400 → 100. Taux cible qualification 50 % au lieu de 40 %. Marge 200 €/client, coût 3 k€. | Conversion globale 1 % ; si aval 25 % maintenu, scénario 125 clients (+25), +2 k€ net attendu, seuil +15 clients ; vérifier qualité et capacité. |
| A/B | 10 000 assignés par bras, succès 1 000/1 300 ; indésirables 200/210. Seuil utile +0,5 pt ; tolérance +0,8 pt. | +3 points IC95 % [2,12 ; 3,88] ; garde-fou +0,10, IC [−0,29 ; 0,49] ; p SRM=1. B soumise à décision, après vérification du protocole ; minimum primaire approximatif 3 941/bras, pas puissance du garde-fou. |
| Attribution | 100 commandes CRM, 20 k€ nets ; 40 SOCIAL→SEARCH, 30 SEARCH, 20 EMAIL→DIRECT, 10 sans parcours. Plateformes 150 déclarations brutes. | SEARCH crédit premier contact 30 vs dernier 70 (6 vs 14 k€) ; 10 % inconnu ; total 100 et 20 k€ dans deux modèles. Écart brut +50, pas preuve de 50 doublons ni causalité. |

## Décisions à instruire

Finance et CRM valident périmètre et coûts. Marketing identifie segments/offres à marge positive, propose test de budget additionnel limité, prépare expérimentation et vérifie capacité. Ne pas cumuler gains de funnel, A/B et attribution ; chaque résultat est une hypothèse/mesure de son propre exemple. Aucun changement de site, tracking, annonce, campagne ou budget automatique.
