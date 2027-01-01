# Pilotage du pipeline commercial — référence

## Méthodes
Reste à faire = max(0, objectif − acquis). Pipeline brut = somme des opportunités ouvertes dont clôture attendue entre snapshot et fin, bornes incluses. Pipeline crédible = sous-ensemble sans alerte : qualifié, contact dans le seuil, prochaine action datée entre snapshot et clôture. Les signaux servent à la revue, pas à l'effacement automatique.

Taux historique **en valeur** = valeur gagnée / valeur close totale au même point de maturité/horizon (gagné + perdu, population documentée). Ce n'est pas une conversion étape suivante, ni un taux en nombre. Le script vérifie cohérence arithmétique, non la provenance ni la comparabilité : n'utiliser des taux que si l'utilisateur valide cohortes, période, segment et méthodes. Absence d'historique/denominateur nul = null ; ne pas substituer une valeur arbitraire. Pondéré crédible = somme montant × taux ; null si une opportunité crédible a un taux inconnu. Couverture = valeurs / reste à faire ; null si objectif atteint. Le résultat pondéré n'est pas un forecast financier.

Cas fictif : reste à faire 600 k€, nominal 1 090 k€, crédible 650 k€, pondéré 320 k€, gap pondéré 280 k€. Un dossier à 440 k€ stale sans action et un hors période à 400 k€ justifient un examen, pas une requalification automatique.

Sources : [mbfinotti – couverture](https://www.skills.sh/mbfinotti/sales-skills/sales-pipeline-coverage-modeling), [Craig Hewitt – revue](https://www.skills.sh/thecraighewitt/sales-skills/pipeline-review), [Salesforce – healthy pipeline](https://trailhead.salesforce.com/content/learn/modules/sales-pipeline-basics/build-a-healthy-sales-pipeline), [HubSpot – couverture](https://www.hubspot.com/glossary/sales-pipeline-coverage).
