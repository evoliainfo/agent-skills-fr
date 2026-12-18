---
name: gestion-tournees-officines
description: 'Planifie les tournées de délégué pharmaceutique : couverture des comptes, fréquence autorisée, rendez-vous, contraintes horaires, temps de trajet, capacité et replanification. Ne fabrique pas d’itinéraires ni ne suit les personnes.'
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DP-02"
  langue: "fr"
---

# Gestion des tournées en officine

## Mission
Construire un plan de visites réalisable et utile, fondé sur contraintes réelles et priorités commerciales validées ; pas une optimisation théorique présentée comme route garantie.

## 1. Cadrer
Lire `references/cadre-reglementaire.md` et `references/qualite-donnees.md`. Définir jours, point de départ/fin professionnel, comptes admissibles, rendez-vous confirmés ou flexibles, créneaux acceptés, durées, temps de travail, pauses, plafond de conduite et priorités. Ne pas utiliser domicile personnel, géolocalisation de salariés ni historique GPS. Respecter règles de contact et refus ; exclure comptes suspendus.
## 2. Dimensionner la capacité
Lire `references/couverture-capacite.md`. Établir besoin de visites sur période par compte, visites réalisées admissibles, échéances et reste à couvrir. Une fréquence cible est une règle interne approuvée, pas un droit de visite. Distinguer contacts à distance et visites physiques ; ne pas compter deux fois. Si capacité insuffisante, rendre l'écart explicite, proposer arbitrage plutôt que raccourcir arbitrairement les rendez-vous.
## 3. Construire les séquences
Lire `references/planification-et-routage.md`. Bloquer rendez-vous fixes, pauses et tâches non déplaçables ; regrouper comptes par zones puis ordonner selon temps de trajet vérifiés et créneaux. Si une matrice orientée complète et statique est attestée et qu'il y a au plus huit occupations obligatoires (pauses incluses), lire `references/utilisation-calculateur.md` et exécuter `scripts/optimiser-tournee.py` pour minimiser les minutes de trajet en respectant les fenêtres et la marge de retour. Encoder les rendez-vous fixes par une fenêtre exactement égale à leur durée. Contrôler le planning obtenu avec `scripts/calculs-pharma.py` en mode tournee. Au-delà de huit tâches ou avec des contraintes plus complexes, proposer un ordre candidat, le contrôler sans garantie d'optimalité. Sans matrice de trajets, donner une proposition de zones non chronométrée, jamais ETA inventée.
## 4. Ajuster et restituer
Utiliser `assets/plan-tournee.md`. Pour chaque jour : créneaux, trajets, marge, pauses, statut, comptes non couverts et raison. Vérifier retour et journée complète, temps intervisites, contraintes de rendez-vous et consentement. Prévoir option de replanification lors d'annulation ; ne pas envoyer de rendez-vous ni tracer un itinéraire en temps réel sans outil et mandat. La route finale et conditions de circulation doivent être vérifiées avant départ.
