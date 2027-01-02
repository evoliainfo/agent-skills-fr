---
name: experimentation-ab-marketing
description: "Planifier un test A/B simple à horizon fixe et analyser deux proportions binaires avec contrôle de répartition, intervalle de confiance, seuil utile et garde-fou ; utiliser pour variantes de landing page, formulaires, offre ou activation."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "MG-04"
  langue: "fr"
---

# Expérimentation et décision A/B

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/experience.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Choisir une modification interprétable et un résultat primaire binaire par unité assignée (ITT, par exemple achat dans fenêtre), un événement indésirable binaire sur le même dénominateur (par exemple erreur), un effet minimal utile absolu et une hausse indésirable maximale tolérée. Préciser audience, stratification externe, fenêtre de conversion/congé, durée et volume, décideur, critère d'arrêt de sécurité. Exiger plan écrit avant observation ; pas de peeking, choix post hoc, nettoyage asymétrique ni métrique changée.
2. Planifier deux bras équilibrés 50/50 indépendants, randomisation au niveau de l'unité, exposition stable, pas d'interférence, pas de tests simultanés contaminant la mesure. Utiliser taux référence et effet détectable pour calcul d'effectif approximatif primaire (80 % puissance, alpha 5 % bilatéral). Planifier séparément la puissance du garde-fou et de l'exigence effet utile (IC entier au-dessus du seuil), tenir compte de maturation, saisonnalité et attrition ; le nombre indicatif n'est pas garantie. Si données rares, cluster/longue traîne, multi-variantes, séquentiel ou effet monétaire continu, référer à statisticien, hors modèle.
3. Après la fin prévue, renseigner effectifs assignés et nombres d'unités avec succès ou événement indésirable par bras, contrôles d'intégrité et de randomisation. Calculer SRM (écart répartition 50/50), différence de taux et IC 95 % approximatif ; si SRM p<0,01 ou données invalides, ne pas décider. Si trop peu observations/événements, prolongation uniquement via nouveau plan, pas adaptation opportuniste.
4. Décision : soumettre B seulement si fin/volume planifiés atteints, intégrité, effectifs suffisants, borne basse IC primaire > effet minimal utile et borne haute IC hausse indésirable < tolérance. Garde-fou pas démontré n'est pas absence de risque. Non concluant ne signifie ni égalité ni échec définitif. Un signal de dommage impose examen et arrêt de sécurité selon plan.
5. Restituer protocole, résultats, qualité, incertitude, coûts/effet commercial, limites, décision humaine et plan de surveillance. Le calculateur n'installe pas de test, ne répartit pas le trafic et ne déploie ni variante.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
