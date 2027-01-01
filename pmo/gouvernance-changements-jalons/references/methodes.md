# Méthode et limites

## Entrée et méthode

- version_reference, budget_reference (coût projet approuvé, devise unique), date_statut, jour_prevision et jour_cible entiers mêmes calendrier/J0. Changements_non_redondants = vrai seulement après contrôle que les deltas n'incluent aucune ligne déjà intégrée ou redondante.
- criteres : code, obligatoire booléen, etat ok/echec/inconnu, preuve code et date_preuve ISO (null pour inconnu possible). Au moins un obligatoire ; date future refusée. Aucune règle arbitraire de durée de validité ; vérifier par critère. Statut bloque si échec obligatoire ; sinon incomplet si inconnu obligatoire ; sinon soumis_decision, jamais go.
- changements : code, etat approuve/propose/rejete, delta_budget signé (null si inconnu), preuve_approbation uniquement pour approuvé. Le script ne valide pas authenticité de l'approbation. Sommes seulement si non redondantes et complètes ; budget négatif refusé. Budget autorisé calculé = référence + deltas approuvés ; budget scénario = autorisé + deltas proposés. Deltas refusés exclus. Aucun cumul d'EAC et de changements sans rapprochement.
- Ecart_jour_cible=jour_prevision−jour_cible ; utiliser un calcul réseau externe pour jour_prevision. Un dépassement n'est ni autorisé ni approuvé par le statut du jalon, et doit faire l'objet d'un critère si bloquant.

Référence : [Government Functional Standard GovS 002 Project Delivery v2.1](https://projectdelivery.gov.uk/library-product/government-functional-standard-govs-002-project-delivery/) (gouvernance, contrôle de changement, décisions et assurance).
