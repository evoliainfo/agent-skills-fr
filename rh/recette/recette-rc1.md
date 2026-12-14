# Recette de conditionnement RC1 - 14/12/2026

Reprise depuis d526e25ddd6a5f0d936fe725494e92cd63e44042, clone frais. 89 cas Python distincts relancés en source, puis dans les archives extraites. Résultats par archive : benchmark-remunerations: 19, gepp: 47, reporting-rh: 47, analyse-turnover: 47, analyse-absenteisme: 23. Les trois suites sociales sont identiques ; 89 cas distincts et 183 exécutions de cas dans les ZIP, non 183 tests uniques.

15/15 dossiers : YAML analysé par PyYAML, champs et types, identifiants, longueur des descriptions, licences, références locales, JSON, racine ZIP, CRC, égalité des octets. Vérification du guide séparée. Aucun test natif affirmé.

## Revue ciblée
- Agent Skills : https://agentskills.io/specification (format).
- Service Public : https://www.service-public.gouv.fr/particuliers/vosdroits/F32040 et https://www.service-public.gouv.fr/particuliers/vosdroits/F31854 (EPP, évaluation). Précision de l'état des lieux à huit ans.
- CNIL : https://www.cnil.fr/fr/referentiel-durees-conservation-donnees-rh (2 avril 2026).
- Claude : https://support.claude.com/en/articles/12512180-use-skills-in-claude ; OpenAI : https://help.openai.com/en/articles/20001066-skills-in-chatgpt (installation/éligibilité).

## Benchmark documentaire
Anthropic HR plugin https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources : interview-prep, compensation-benchmarking, org-planning, people-analytics, employee-handbook et workflows associés. Points forts : intégrations HRIS/ATS, workflows et supports opérationnels. Notre périmètre : France, quinze modules autonomes, conventions de calcul, scripts reproductibles, références juridiques et analyses collectives sans décisions individuelles. Ce sont des différences documentaires, pas une mesure de performance. Tests de réponses avec/sans skill et revue métier indépendante restent nécessaires. Pas de vérification exhaustive des liens externes.
