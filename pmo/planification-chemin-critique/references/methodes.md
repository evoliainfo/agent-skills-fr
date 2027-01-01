# Méthode et limites

## Entrée et méthode

- jour_statut / jour_cible : indices entiers de jours ouvrés depuis le même J0. La durée d'une activité est un intervalle [début, fin), pas un jour inclusif. Référence figée à J0, réseau identique ; pas de comparaison de deux périmètres différents.
- taches : code unique, duree_reference (0..10000), reste (0..10000), etat termine/en_cours/a_faire, predecesseurs (codes). Une activité terminée a reste 0 ; activité non terminée a un reste strictement positif. Les jalons futurs sont des résultats de fin, pas des activités zéro dans cette version. Démarrage hors séquence refusé.
- Calcul passage avant : début au plus tôt = maximum des fins des prédécesseurs (0 si aucun), fin = début + durée. Passage arrière depuis la fin du projet : début tardif = minimum des débuts tardifs des successeurs moins durée. Marge totale = début tardif moins début précoce. Toute tâche inachevée à marge nulle est critique dans le réseau restant.
- Pour la prévision, tâches terminées ont une durée restante 0 et ne sont pas déclarées critiques. Ne pas interpréter leurs dates relatives comme historique réel. Le réseau restant démarre à la date de statut.
- Réseau acyclique, fin-début, pas de lags, calendriers, ressource limitée, probabilités ou contrainte de date intermédiaire. Les estimations de délais ne sont pas des engagements.

Référence primaire : [GAO Schedule Assessment Guide, GAO-16-89G, pratiques 6 et 7](https://www.gao.gov/assets/690/687052.pdf#page=89). Approche déterministe de complexité bornée ; le guide complet traite aussi ressources et aléas.
