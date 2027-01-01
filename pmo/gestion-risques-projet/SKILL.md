---
name: gestion-risques-projet
description: "Identifier, quantifier et suivre risques futurs et incidents, distinguer exposition conditionnelle et coût d'incident, action en retard et preuve de mitigation ; utiliser pour registre RAID, revue de risques et escalades."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "GP-03"
  langue: "fr"
---

# Gestion des risques et incidents projet

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/risques.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Définir période de validité, objectifs menacés (délai, coût, qualité, sécurité, adoption), tolérance validée par sponsor. Tenir registre vivant : cause, événement, conséquence, déclencheur, propriétaire, réponse, échéance, dépendances, preuves et évolution. Les hypothèses et points de décision sont distincts des risques.
2. Distinguer risque futur, incident déjà survenu et clos avec preuve. Pour un risque chiffrable, fournir probabilité [0,1] et surcoût futur conditionnel en devise commune ; ne pas transformer une catégorie ordinale en probabilité ou argent. Risques qualitatifs ou non quantifiables gardent null et un traitement explicite.
3. Saisir mitigation résiduelle uniquement si preuve d'efficacité à la date de revue ; sinon conserver l'exposition initiale. Un coût de réponse certain n'est pas le produit probabilité × impact ; le saisir séparément dans ETC et expliciter. Un incident a un coût futur estimé distinct, pas un risque à probabilité 100 % à cumuler.
4. Exécuter le calculateur. Revoir séparément exposition, déclencheurs, actions échues, responsables manquants et impacts non redondants. Pour sécurité, qualité critique ou conformité, escalader indépendamment de la valeur monétaire. Une faible espérance ne signifie pas gravité faible. Ne pas annoncer une réserve P80 ou un coût total si risques inconnus, mêmes conséquences, dépendances non modélisées ou incertitudes fortes.
5. Proposer réponse proportionnée (éviter, réduire, transférer, accepter par l'autorité) pour chaque risque prioritaire et plan de contingence avec seuil de déclenchement. Fournir lien vers preuve, responsable, date de prochaine revue, coût de mitigation, et mise à jour des autres plans si validée.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
