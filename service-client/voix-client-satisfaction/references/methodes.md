## Méthodes

Références : [SurveyMonkey, NPS](https://help.surveymonkey.com/fr/surveymonkey/create/net-promoter-score/), [taux de réponse](https://help.surveymonkey.com/fr/surveymonkey/solutions/response-rate/), [Bain, exemple de méthodologie](https://media.bain.com/Images/BAIN_DIGEST_New_Bain_Certified_NPS_Benchmarks.pdf). NPS est une marque de ses propriétaires ; aucune certification.

Entrée base `enquete_cohorte_unique`. Segments disjoints ; invités éligibles NPS et CSAT distincts. Notes NPS 11 effectifs entier index 0..10 ; CSAT 5 effectifs index 1..5. Invitations et effectifs contrôlés, réponses <= invités. NPS =100×(promoteurs scores 9/10 − détracteurs 0..6)/répondants valides (passifs 7/8 inclus). CSAT = (notes 4+5)/répondants valides. NPS de l'ensemble est calculé avec les effectifs agrégés. Taux de réponse = répondants valides/invités éligibles. Zéro dénominateur = null. Arrondir après calcul.

Sensibilité non-réponse par segment : assigner tous non-répondants aux détracteurs, puis promoteurs. Bornes =[100×(P-D-(I-R))/I ; 100×(P-D+(I-R))/I]. Extrêmes mathématiques sous hypothèse d'une réponse par invité, pas IC ni estimation. Pas de généralisation automatique. Ex. A : 100/1 000, NPS +20, bornes -88/+92 ; B 100/100, +60 ; global +40 (200/1 100), et non pondération par invitée.

`feedback_codes` nombre d'unités examinées (pas nécessairement réponses d'enquête) ; `themes` codes uniques, nombre avec un seul thème primaire ; `sans_theme` inclut ambigu, aucun irritant, non codable. Somme obligatoire = feedback_codes. Agrégation par thème, ordre nombre desc puis code. Ne pas lier thèmes au NPS sans jointure valide ni affirmer cause. CSAT A 60 %, B 90 %, global 65 % ; délai 35, facture 20, sans thème 15 sur 70.
