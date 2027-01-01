# Méthode et limites

## Entrée et méthode

- date_statut, devise et impacts_non_redondants booléen (atteste que les surcoûts futurs de risque et d'incident ne se recouvrent pas). Ligne code, etat risque/incident/clos, responsable code ou null, echeance ISO ou null, probabilite, impact, probabilite_residuelle, impact_residuel (null = inconnu), mesure_verifiee, preuve (référence réelle dans registre annexe).
- Exposition nominale = p × impact conditionnel ; résiduelle = p_res × impact_res lorsqu'une mesure est vérifiée avec preuve. Sinon conserver l'initiale. Probabilités exactes dans [0,1]. Incident/clos doivent avoir probabilités et champs résiduels null ; clos nécessite référence de preuve ; incident impact correspond au surcoût restant, jamais dépense passée. Clôture et calculs ne valident pas la réalité des preuves.
- Date d'échéance strictement antérieure à date_statut = retard ; action due aujourd'hui à revoir manuellement. Aucun responsable ou échéance supposé. Exposition totale = somme des espérances seulement si pas de redondance et quantification complète ; coût d'incidents connu est un sous-total distinct, drapeau de complétude. Pas de simulation de distribution, corrélation, P80, ni somme risque+incident+ETC. Recenser aussi impacts non monétaires et opportunités hors calcul.

Source : [HM Treasury, The Orange Book: Management of Risk](https://www.gov.uk/government/publications/orange-book/the-orange-book-management-of-risk-principles-and-concepts), gestion et suivi des risques ; [GovS 002](https://www.gov.uk/government/publications/project-delivery-functional-standard). Adaptation au projet privé, pas application réglementaire.
