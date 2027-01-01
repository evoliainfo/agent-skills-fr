---
name: planification-chemin-critique
description: "Construire et recalculer la référence et le chemin critique d'un projet, chiffrer le reste à faire, les marges et l'effet des retards ; utiliser pour planning, jalons, dérive de délai et variantes de rattrapage."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "GP-01"
  langue: "fr"
---

# Planification et chemin critique

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/planning.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Confirmer objectifs, livrables, exclusions, jalon cible, référence approuvée, date de statut et calendrier. Décomposer en activités disjointes avec responsable, preuve d'achèvement, durée de référence et reste estimé. Ne jamais convertir automatiquement un % d'avancement en durée restante.
2. Transformer les liens en réseau fin-début sans délai, calendrier unique de jours ouvrés relatifs au début J0. S'il existe calendriers différents, chevauchement, contrainte datée, décalage, activité à durée nulle non achevée ou démarrage hors séquence, demander un planning adapté ; ne pas simplifier silencieusement. Ajouter les travaux d'attente explicites. Vérifier exhaustivité du réseau.
3. Exécuter le calculateur sur la référence et le reste à partir de J statut. Vérifier délais, marges du réseau restant, tâches critiques (plusieurs chemins possibles), et différence à la cible. Une marge à zéro signale une activité critique pour la date prévisionnelle et ne signifie pas une absence de retard par rapport à la cible.
4. Rejouer au moins une alternative crédible (découpage du périmètre approuvé, réduction de durée documentée, capacité supplémentaire effectivement disponible) sous forme de copie d'entrée ; comparer dates et coût/qualité/risque. Aucun nivellement des ressources réalisé : tester capacité, fournisseurs, dates externes et ressources rares avant de promettre la date.
5. Pour un projet terminé, le jour de statut est une borne supérieure d'achèvement, pas une date réelle ; demander les dates réellement constatées.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
