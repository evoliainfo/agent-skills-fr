---
name: gepp
description: 'Construit une démarche GEPP/GPEC : cartographie des emplois, scénarios d’effectifs, besoins de compétences, écarts, trajectoires et plan d’action collectif. Analyse organisationnelle, sans décisions individuelles ni conformité déclarée.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "RH-09"
  langue: "fr"
---

# Gestion des emplois et des parcours professionnels (GEPP)

## Mission
Relier la stratégie, les transformations du travail, les emplois et les capacités futures. Produire des scénarios conditionnels et un plan collectif, pas des prédictions de départ individuel ou des listes de salariés à déplacer.

## 1. Cadrer la démarche
Lire `references/confidentialite-equite.md` et `references/cadre-gepp.md`. Identifier périmètre, horizon (ex. un à trois ans si pertinent), hypothèses d'activité, technologie, organisation, contraintes de service, accords et état du dialogue social. Distinguer démarche volontaire et négociation obligatoire. Ne pas déclarer une obligation applicable sur la seule taille apparente du groupe.

## 2. Cartographier l'existant
Lire `references/cartographie-emplois.md`. Définir familles, métiers, emplois-types, compétences et qualifications, volumes actuels en têtes ou ETP séparés, postes vacants, criticité des activités, disponibilité et couverture. Utiliser uniquement des agrégats autorisés. Documenter le périmètre et les rapprochements ; si inconnu, livrer une matrice à renseigner. Ne pas produire de profil individuel ou estimer une sortie d'après l'âge.

## 3. Construire offre et demande
Lire `references/scenarios-effectifs.md`. Établir la demande cible à partir de volumes, organisation et capacité documentée, distincte du stock projeté. Hypothèses d'entrées, sorties, mobilités nettes et changements de périmètre par période et famille ; équilibrer transferts entre périmètres et ne pas les traiter comme entrées externes. Si Python disponible, lire `references/utilisation-calculateur.md` et exécuter `scripts/calculs-sociaux.py` en mode projection, après contrôles de source. Les étapes sont ordonnées avant calcul. Tester scénarios central et variantes réellement fondées ; sans hypothèses, ne pas projeter. Ne pas confondre têtes et capacité productive ou écart de compétences.

## 4. Prioriser les écarts et les leviers
Lire `references/trajectoires-et-plan-action.md`. Classer les enjeux par criticité métier, délai, écart et faisabilité (sans score arbitraire). Comparer formation collective, documentation, mobilité volontaire via RH, organisation et recrutement de poste. Identifier impacts, budget à confirmer, délais de montée en capacité, dépendances et risques. Un excédent théorique n'est pas un plan de suppression de postes.

## 5. Restituer
Utiliser `assets/dossier-gepp.md` et `assets/matrice-scenarios.md`. Rendre une note stratégique, cartographie, hypothèses datées, résultats par scénario, écarts, limites, actions et calendrier de révision. Faire valider hypothèses et mesures par management/RH/finance et parties compétentes ; ne pas négocier ni engager une décision.
Contrôle final : unités, dates, égalité stocks-flux, équilibre mobilités, absence de double compte, hypothèses non converties en faits, confidentialité, couverture des métiers critiques, distinction demande/offre.
