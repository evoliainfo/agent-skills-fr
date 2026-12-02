# Collection 02 — Ressources humaines

Statut : développement alpha. Lots 01 à 03 : onze compétences en alpha (recrutement, développement collectif, management et pilotage social). Les quatre autres restent à développer. Aucune release ni archive publique RH n'est créée par ce lot.

| ID | Compétence | Statut |
|---|---|---|
| RH-01 | Analyse du besoin de recrutement | Alpha |
| RH-02 | Rédaction de fiches de poste | Alpha |
| RH-03 | Préparation des entretiens | Alpha |
| RH-04 | Benchmark des rémunérations | Alpha |
| RH-05 | Onboarding | Alpha |
| RH-06 | Gestion des compétences | Alpha |
| RH-07 | Plan de développement des compétences | Alpha |
| RH-08 | Entretiens annuels | Alpha |
| RH-09 | GEPP | Alpha |
| RH-10 | Reporting RH | Alpha |
| RH-11 | Analyse du turnover | Alpha |
| RH-12 | Analyse de l'absentéisme | À produire |
| RH-13 | QVCT | À produire |
| RH-14 | Marque employeur | À produire |
| RH-15 | Documentation RH | À produire |

Référentiel de format : https://agentskills.io/specification. Benchmark de structure : https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources et https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/job-post-builder. Les textes métier sont rédigés en français pour ce projet, pas des copies traduites. Les sources réglementaires et méthodologiques figurent dans chaque skill.

Un calculateur déterministe est ajouté pour le benchmark salarial sur observations publiques normalisées. Les autres compétences du lot 02 sont documentaires ; les calculs simples sont explicités. Les tests Python natifs et les recettes comportementales restent à vérifier avant distribution. Chaque compétence est autonome et possède sa licence et ses références. 

Lot 03 : moteur social Python autonome et identique dans GEPP, Reporting RH et Turnover ; 47 tests unitaires/CLI exécutés sur une seule copie et empreintes des blobs Git identiques. Les trois copies ne constituent pas trois recettes indépendantes. Les tests de déclenchement et comportement natifs, la revue juridique, le conditionnement et la recette complète de collection restent à réaliser.
