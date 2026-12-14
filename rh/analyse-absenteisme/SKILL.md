---
name: analyse-absenteisme
description: 'Analyse l’absentéisme collectif et ses évolutions : taux en heures, fréquence des débuts d’absence, part des personnes absentes, durée des épisodes clos, comparaisons et prévention. N’analyse pas les dossiers médicaux ni les comportements individuels.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "RH-12"
  langue: "fr"
---

# Analyse de l'absentéisme

## Mission et routage
Éclairer les perturbations de l'activité et les conditions du travail à partir de mesures collectives cohérentes. Pour une démarche QVCT plus large, coordonner RH-13 si disponible ; pour reporting périodique global, RH-10. Ne pas détecter les « faux arrêts », identifier un salarié à risque, analyser des certificats médicaux ou justifier des sanctions. Ne pas conclure à un diagnostic de santé.

## 1. Cadrer
Lire `references/confidentialite-equite.md` et `references/perimetre-et-sources.md`. Identifier période, sites, catégories d'emploi, population et heures prévues avant absence, source, définition des motifs inclus et exclusions. Documenter les chevauchements, changements de périmètre et convention de comptage des épisodes. N'utiliser que des agrégats autorisés et non réidentifiants. Si un motif sensible ou un petit groupe est identifiable, supprimer la ventilation et empêcher sa reconstruction par les totaux.

## 2. Contrôler et calculer
Lire `references/indicateurs-et-controles.md`. Distinguer heures d'absence dans la fenêtre, événements débutés, personnes uniques exposées/absentes, durée totale des épisodes clos d'une cohorte mature. Vérifier les bornes, dénominateurs et périodes. Ne pas diviser des heures tronquées dans la période par des épisodes débutés dans une autre cohorte. Les données inconnues restent null, jamais zéro. Si Python disponible, lire `references/utilisation-calculateur.md` et utiliser `scripts/calculs-absenteisme.py` sur les seuls agrégats prévalidés ; sinon appliquer les mêmes formules et vérifier indépendamment. Les erreurs bloquent le calcul concerné ; ne pas corriger arbitrairement l'entrée.

## 3. Comparer et interpréter
Lire `references/comparaisons-et-couts.md`. Comparer périodes et groupes de définitions identiques ; calculer écarts en points et séparer effet volume et effet taux. Examiner saisonnalité, calendriers, composition des emplois, intensité de travail, continuité et moyens. Distinguer constat, hypothèse et preuve à rechercher. Ne pas attribuer une cause médicale ou personnelle à un signal collectif. Ne pas assimiler baisse des absences à amélioration automatique des conditions de travail (présentéisme possible).

## 4. Construire la prévention
Lire `references/prevention-et-suivi.md`. Proposer une investigation collective des situations de travail, en impliquant les acteurs compétents ; isoler les signaux graves et les orienter sans délai vers le dispositif de prévention approprié. Prioriser les mesures sur l'organisation et les risques à la source ; éviter primes de présence ou pression au retour comme réponse automatique. Pour chaque action préciser hypothèse, responsable fonctionnel, calendrier, mesure de résultat et garde-fou contre effets indésirables. Ne pas enquêter sur des personnes ni produire de classement.

## 5. Restituer
Utiliser `assets/rapport-absenteisme.md` et, si nécessaire, `assets/plan-prevention.md`. Fournir synthèse, dictionnaire des données, tableau de taux, comparaisons, biais, hypothèses et plan d'action. Distinguer coûts directs documentés, temps mobilisé et coûts hypothétiques. Avant livraison, contrôler comparabilité avec RH-10, absence de réidentification, distinction épisode/personne/heure, cohortes matures, exactitude des formules, limites et validation humaine.
