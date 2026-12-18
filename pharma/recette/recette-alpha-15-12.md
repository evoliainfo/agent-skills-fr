# Recette alpha — 15/12/2026

Clone frais du commit 73c874e4feebe24ec5c54ef220b15c44f8e9533c sur Windows, Python 3.14.
Commande : python pharma/pilotage-sell-in-sell-out/scripts/test_pharma.py
Résultat réel : Ran 41 tests in 0.152s — OK.
Quatre appels CLI effectués depuis chacun des skills et leurs exemples JSON ; code de sortie 0, PHARMA_EXAMPLES_PASS.

| Mode | Résultat synthétique |
|---|---|
| tournee | compatible_sur_entrees, 75 min de trajets, 60 min d'occupation, 405 min de marge non affectée |
| secteur | total 300 EUR, concentration top 3 80%, couverture 50% |
| stock | résidu 0, vitesse 2,5 unités/jour, couverture 8 jours, besoin théorique 17 unités |
| reporting | 90% atteinte, -10 000 EUR écart, croissance 12,5%, conversion 40%, scénario 105 000 EUR |

Arbre contrôlé : 5 SKILL.md, 59 fichiers avant ajout de cette note. Les quatre copies du moteur ont le même blob 71727a2c6848c8ffb528b5423c2aa19d16f75feb ; les quatre copies des tests ont le même blob b2b77ea66489a2bd9d13290e30c34e3795dd5f77. 41 tests uniques, non multipliés par quatre. 30 contrôles ciblés de construction et 33 scénarios comportementaux préparés. Aucune recette native ni comparaison de performance de modèles exécutée. Le moteur valide un planning déjà fourni, ne résout pas d'optimisation routière. Il ne certifie ni la conformité des offres ni la validité des données ni la pertinence du réassort pour un produit réel.

Avant RC1 : revue métier/réglementaire indépendante, vérification des références et du format complet, benchmark documentaire concurrent, recette de comportement/routage et conditionnement autonome des archives avec guide. Les conclusions et chiffres de test sont fictifs, non des normes du secteur.
