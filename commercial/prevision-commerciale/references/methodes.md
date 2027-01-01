# Prévision commerciale — référence

## Méthode
Scénario = acquis + somme des montants ouverts éligibles × probabilités de signature **avant fin de période** (0..1, bas ≤ central ≤ haut). Le script vérifie ordre et horizon, pas qualité des hypothèses. Les trois résultats ne sont pas des percentiles d'une distribution ; la dépendance entre dossiers et la capacité ne sont pas modélisées. Stress retard = central moins contribution centrale du seul dossier sélectionné. Ne pas modifier les bornes initiales.

Backtest : chaque ligne représente une période close, prévision et baseline gelées exactement au même horizon déclaré. Documenter date de gel et provenance dans la note ; le champ horizon est vérifié mais le script ne peut authentifier les snapshots. MAE = moyenne des erreurs absolues (devise), WAPE = somme erreurs absolues / somme réalisés (null si réalisés tous nuls), biais = somme(prévision − réalisé) / somme réalisés. Positif = surestimation. Baseline indépendante à définir avant examen des résultats (ex. dernier comparable). N=3 insuffisant pour prouver supériorité.

Cas : acquis 300 k€, prudent 490 k€, central 664 k€, haut 838 k€, stress retard B 484 k€. Historique indépendant : WAPE 11,67 % vs 20 % baseline, biais -5 %. Aucune extrapolation.

Sources : [Craig Hewitt – forecast](https://www.skills.sh/thecraighewitt/sales-skills/forecast), [Salesforce – forecast](https://trailhead.salesforce.com/content/learn/modules/sales-territories-and-forecasting/sales-forecast-with-precision).
