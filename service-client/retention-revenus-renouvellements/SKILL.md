---
name: retention-revenus-renouvellements
description: "Réconcilier évolution du MRR, rétention brute et nette (GRR/NRR), contraction, expansion et résiliation par comptes ; utiliser pour revue Customer Success ou renouvellements d'abonnements B2B."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "SC-04"
  langue: "fr"
---

# Rétention et revenus récurrents

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/retention.py` avec le chemin du JSON (Python 3 standard, aucun réseau). Si données manquantes, demander seulement le nécessaire ; réconcilier avant décision.

1. Définir période, contrat, compte, devise, unité et MRR en fin de période (valeur mensuelle nette HT récurrente, hors frais ponctuels et variations de change à neutraliser). Ne pas confondre MRR, chiffre d'affaires reconnu, facturation et cash. Pour activité non récurrente utiliser analyse de réachat/cohortes distincte.
2. Rapprocher les deux snapshots au système de facturation/finance indépendamment de l'export compte. Apparier comptes stables, traiter fusion, changement de devise, migration, suspension, réactivation explicite. Fournir tous comptes actifs à l'une des deux dates. Aucun revenu initial pour nouveaux/réactivés hors cohorte ; pas de croissance masquant les départs.
3. Calculer pont, GRR, NRR, churn comptes et MRR. Vérifier que le pont retombe sur la clôture ; si contrôle divergent, bloquer ratios et décision jusqu'à rapprochement. Segmenter par produit, ancienneté, canal sur cohortes disjointes et agréger montants, pas moyennes de ratios.
4. Identifier les comptes ayant perdu du revenu et motifs documentés ; distinguer résiliation volontaire, impayé, downsell, non renouvellement et variation contractuelle. Une variation aux bornes ne révèle ni la date exacte ni les mouvements intermédiaires. Pour prévision, exiger dates de terme, montant à renouveler, signaux et scénario ; ne pas transformer MRR perdu en probabilité de churn.
5. Soumettre plan rétention avec responsable, étape de valeur client, coût de traitement, échéance et mesure sur prochaine cohorte ; aucune remise, prolongation, reconduction ou pression commerciale automatique.

Restituer avec `assets/note-decision.md`. Séparer proposition, validation humaine et résultat mesuré.
