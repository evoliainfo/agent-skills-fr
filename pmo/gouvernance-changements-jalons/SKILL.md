---
name: gouvernance-changements-jalons
description: "Structurer cadrage, décisions de passage de jalon go/no-go, contrôle des demandes de changement et budget approuvé ; utiliser pour charte, COPIL, comité des changements et acceptation des livrables."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "GP-04"
  langue: "fr"
---

# Gouvernance, changements et jalons

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/jalons.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Cadrer résultat attendu, bénéfices et mesure, sponsor, périmètre/exclusions, responsabilités, échéances, contraintes, référence budgétaire/version, critères d'acceptation, décideur habilité et preuve prévue avant évaluation. Pour projet existant, préserver les décisions approuvées.
2. Construire registre de changements : demande, raison, option sans changement, impact coûts/délai/qualité/risques/bénéfices/ressources, dépendances, décision/autorité/date. Séparer changements approuvés depuis la référence non déjà intégrés, propositions et refus. Chiffrer deltas non redondants, et recalculer planning complet plutôt qu'additionner jours de changements qui se recouvrent.
3. Préparer revue de jalon sur des critères obligatoires et consultatifs convenus. Pour chaque obligatoire, préciser exigence, source de preuve datée et fraîcheur, responsable et statut. Inconnu n'est pas réussi ; échec d'un obligatoire bloque. Une preuve positive fournie ne constitue pas certification ; vérifier son contenu, actualité, couverture et autorité.
4. Exécuter calculateur : budget autorisé théorique = référence + changements approuvés non intégrés ; scénario = + propositions, ni budget engagé ni prévision EAC. Revoir écart de délai prévisionnel séparément. Si preuve absente, coût inconnu ou recouvrement, obtenir clarification avant décision ; intégrer tolérances budget/délai/risque aux critères obligatoires lorsque mandat le prévoit.
5. Préparer COPIL : constat, option report, correction ciblée, abandon ou dérogation si autorisée (jamais contourner sécurité/conformité), coût, échéance, risque résiduel. Tous critères obligatoires satisfaits permet seulement de soumettre la décision au sponsor ; aucun go, rebaseline ou déploiement automatique. Après décision formelle mettre à jour le référentiel sur autorisation.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
