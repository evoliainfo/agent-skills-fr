---
name: diagnostic-funnel-conversion
description: "Mesurer transitions d'une cohorte imbriquée, pertes, conversion de bout en bout et scénario de contribution d'une amélioration ; utiliser pour CRO, qualification, parcours commercial et priorisation des tests."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "MG-03"
  langue: "fr"
---

# Diagnostic du funnel et optimisation de conversion

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/funnel.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Définir résultat final (achat payé, contrat signé ou autre événement unique), segment, période d'entrée, fenêtre de conversion mûre, unité unique (personnes ou comptes analysés comme unités uniques cohérentes), étapes ordonnées et preuve de chaque transition. Ne pas mixer sessions, clics et clients ; éviter données de périodes ou dénominateurs différents. Dédupliquer, contrôler entrées et conversions finales avec sources indépendantes.
2. Rejouer parcours réel si autorisé : cohérence annonce/offre, promesse et titre, clarté preuve/objection, CTA, mobile/accessibilité, erreurs, délais, champs de formulaire, passage au commercial et suivi. Distinguer bugs certains (à corriger avec mandat) et hypothèses (à tester). Observer événements et verbatim autorisés ; éviter faux témoignage, pression et collecte intrusive.
3. Exécuter diagnostic sur cohorte imbriquée. Taux transition = sortants/entrants étape, pertes brutes, taux global. Ne pas déclarer le plus gros drop comme cause première : étapes et intentions diffèrent, fuite peut être saine (qualification). Vérifier segmentation trafic, qualité et capacité.
4. Choisir UNE transition et taux cible justifié (scénario, pas prévision) ; maintenir volumes au début et taux aval inchangés. Estimer conversions supplémentaires et contribution après coût du changement. Si aval non observable (0 entrant), ne pas extrapoler. Vérifier effet possible sur qualité des leads, marge, refunds, capacité et acquisition ; tester hypothèses plutôt que cumuler gains de plusieurs optimisations.
5. Fournir 1–3 interventions précises, preuve et hypothèse, modification, test, métrique primaire finale, garde-fou et propriétaire. Rejouer scénario stress. Faible trafic : test utilisateur qualitatif ou mesure descriptive, sans conclure causalité ni significativité.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
