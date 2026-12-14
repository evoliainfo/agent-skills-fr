# Collection 02 — Ressources humaines

Statut : préversion RC1 MIT. Les quinze compétences sont conditionnées ; tests natifs et revue indépendante restent ouverts.

| ID | Compétence | Statut |
|---|---|---|
| RH-01 | Analyse du besoin de recrutement | RC1 |
| RH-02 | Rédaction de fiches de poste | RC1 |
| RH-03 | Préparation des entretiens | RC1 |
| RH-04 | Benchmark des rémunérations | RC1 |
| RH-05 | Onboarding | RC1 |
| RH-06 | Gestion des compétences | RC1 |
| RH-07 | Plan de développement des compétences | RC1 |
| RH-08 | Entretiens annuels | RC1 |
| RH-09 | GEPP | RC1 |
| RH-10 | Reporting RH | RC1 |
| RH-11 | Analyse du turnover | RC1 |
| RH-12 | Analyse de l'absentéisme | RC1 |
| RH-13 | QVCT | RC1 |
| RH-14 | Marque employeur | RC1 |
| RH-15 | Documentation RH | RC1 |

Référentiel de format : https://agentskills.io/specification. Benchmark de structure : https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources et https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/job-post-builder. Les textes métier sont rédigés en français pour ce projet, pas des copies traduites. Les sources réglementaires et méthodologiques figurent dans chaque skill.

Un calculateur déterministe est ajouté pour le benchmark salarial sur observations publiques normalisées. Les autres compétences du lot 02 sont documentaires ; les calculs simples sont explicités. Le benchmark a passé son autotest local le 14/12/2026 ; les recettes comportementales natives restent à vérifier avant distribution. Chaque compétence est autonome et possède sa licence et ses références. 

Lot 03 : moteur social Python autonome et identique dans GEPP, Reporting RH et Turnover ; 47 tests unitaires/CLI exécutés sur une seule copie et empreintes des blobs Git identiques. Les trois copies ne constituent pas trois recettes indépendantes. Les tests de déclenchement et comportement natifs, la revue juridique, le conditionnement et la recette complète de collection restent à réaliser.

Lot 04 (14/12/2026) : absentéisme, QVCT, marque employeur et documentation RH. Le calculateur d'absence et ses 23 tests Python exécutés localement sont livrés avec identité des blobs Git. Références institutionnelles récentes, dont référentiel CNIL 2026 de conservation RH. Aucun déploiement natif ou contrôle juridique final affirmé.

Recette transversale du 14/12/2026 : 15/15 dossiers, 92/92 contrôles structurels ciblés sur le contenu effectivement récupéré de GitHub, benchmark 19/19 scénarios, moteur social 47/47 tests historiques, absentéisme 23/23 tests. Voir recette/audit-transversal-01.md et recette/routage.md. Les compteurs ne démontrent ni la qualité des réponses des modèles ni la conformité juridique.

## Distribution RC1
[Publication et téléchargements](https://github.com/evoliainfo/agent-skills-fr/releases/tag/rh-v1.0.0-rc1-mit). Voir [recette RC1](recette/recette-rc1.md). Les notes de lots précédents décrivent les états historiques.
