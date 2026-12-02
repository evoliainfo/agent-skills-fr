---
name: benchmark-remunerations
description: 'Construit un benchmark salarial de marché par métier, zone et niveau de responsabilité à partir de sources publiques ou agrégées : normalisation en brut annuel EQTP, médianes, quartiles et limites. Ne fixe pas de rémunération individuelle.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "RH-04"
  langue: "fr"
---

# Benchmark des rémunérations

## Mission
Éclairer les pratiques de marché pour un poste ou une famille d'emplois, sans proposer de salaire pour une personne ni certifier l'équité salariale. Distinguer marché externe, minima conventionnels et données internes agrégées.

## 1. Définir le segment
Lire `references/confidentialite-equite.md` et `references/sources-comparabilite.md`. Identifier famille métier, responsabilités, zone de travail, secteur, statut, type de contrat, période et composante recherchée (fixe ou fixe + variable). Décrire le poste, pas le profil démographique. Ne pas agréger des postes hétérogènes sous un titre similaire.

## 2. Collecter et contrôler
Prioriser enquêtes documentées (APEC pour cadres), INSEE pour contexte et offres publiques pertinentes ; compléter par études sectorielles dont la méthode est accessible. Pour chaque source relever URL, date, période observée, population, taille d'échantillon si publiée, unité, composante et définition. Distinguer date de publication et millésime. Si accès Internet indisponible, demander les documents, ne pas inventer d'étude ni utiliser les chiffres d'exemple comme marché réel. Dédupliquer les annonces syndiquées et republications ; séparer salaires affichés et effectivement versés. Les statistiques agrégées publiées restent dans leur propre tableau, sans les transformer en pseudo-observations.

## 3. Normaliser et calculer
Lire `references/normalisation-statistiques.md` et `references/utilisation-calculateur.md`. Comparer seulement des données en EUR brut annuel et EQTP lorsque quotité et versements sont attestés. Ne pas convertir net en brut avec un taux arbitraire. Les fourchettes d'offres restent distinctes ; le milieu éventuel est une convention descriptive, pas un salaire observé. Ne jamais calculer une médiane globale de médianes publiées.
Si Python disponible, utiliser `scripts/calculs-benchmark.py` uniquement sur observations publiques normalisées, comparables et dédupliquées. Séparer chaque segment avant l'appel ; le script ne vérifie ni métier ni zone. Sinon reproduire les formules en expliquant les limites. Aucun résultat de distribution pour moins de cinq observations dans un groupe ; ce seuil technique ne garantit ni représentativité ni anonymat.

## 4. Restituer
Utiliser `assets/note-benchmark.md`. Présenter séparément les statistiques publiées, les observations d'offres et les exclusions ; montrer n, médiane, P25/P75, unité, méthode, date et limites. Si données faibles, restituer uniquement les sources admissibles et les lacunes. Ne pas prétendre qu'un intervalle interquartile constitue une grille de rémunération ni extrapoler nationalement. Comparer les sources compatibles sans forcer une moyenne. Les minima et obligations de transparence à date sont à vérifier auprès de RH/paie ; pas de décision individuelle.

## Contrôle final
Vérifier population, période, fixe/variable, brut/net, devise, quotité, doublons, taille, origine des chiffres, absence de données personnelles et limites. Une donnée absente ne vaut jamais zéro.
