# Méthode et limites

## Entrée et méthode

- horizon code, devise, base=valeur_nette_incrementale_meme_horizon. Budget_max coût futur plafond. Capacites : dictionnaire code de case métier/période (ex. DEV_S1) → nombre disponible ; max 60 cases. Charge par projet doit contenir exactement ces cases, même si 0, jamais omission interprétée comme 0.
- Projets max 100 : code, obligatoire booléen, admissible vrai/faux/null, cout >=0 ou null, benefice signé (incrémental futur avant coût futur) ou null, charge (valeurs >=0 ou null), dependances codes internes (sans cycles).
- Scénarios max 50 : code et projets (liste éventuellement vide, sans doublons). Doivent comprendre tous obligatoires et prérequis, admissibilité, coût <= budget et demande <= capacité pour chaque case. Contrainte démontrée violée = faux, inconnue sans violation = null. Une demande inconnue n'est jamais 0.
- Valeur nette = bénéfices−coûts futurs, uniquement si additivité établie (benefices_non_redondants) et données complètes. Un scénario faisable à valeur inconnue ou faisabilité incertaine empêche le classement. Si aucun faisable complet et aucune incertitude, liste vide. Ex aequo conservés ; meilleure valeur ne préjuge pas d'une décision stratégique.
- Pas de modèle de flux actualisés, optimisation globale, calendrier/nivellement ni scores subjectifs. Comparer sur une base cohérente hors modèle si échéances éloignées, taux de risque distincts ou bénéfices dépendants. Les champs bénéficiaires et capacité représentent estimations validées, pas garanties.

Source : [GovS 002 Project Delivery](https://projectdelivery.gov.uk/library-product/government-functional-standard-govs-002-project-delivery/) : gestion de portefeuille, ressources et décision. Inspiration de scénarios à capacité finie : [portfolio-governance sur skills.sh](https://www.skills.sh/dxta/claude-code-skills/portfolio-governance).
