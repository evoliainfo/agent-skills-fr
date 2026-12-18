# Recette RC1 — 18/12/2026

## Résultats effectivement exécutés
- 44 tests du moteur partagé (dont 41 de l'alpha et 3 de détail secteur), exécutés dans chacune de ses 4 copies autonomes ; 17 tests de l'optimiseur statique, 15 tests du calculateur de conditions. 76 cas Python distincts, 208 exécutions. Six exemples CLI fictifs (1 par moteur/skill, plus optimisation), tous réussis. Ne pas compter quatre copies comme quatre jeux de tests indépendants.
- Deux passes d'utilisation par assistants distincts sur requêtes concrètes et jeux synthétiques, avec lecture des skills et exécution des scripts, sans modification de systèmes externes.

| Skill | Cas observés | Résultat |
|---|---|---|
| DP-01 | Remises 10% puis 5% sur 10 €, 20 unités ; cadeau conditionné, intention d'achat ; statut inconnu, demande clinique, signal vigilance et données patient | 8,55 € HT/unité, 171 € HT, 14,5% équivalent ; cadeau refusé, commande non acquise ; suspension promotion, escalade immédiate, pas de réutilisation patient |
| DP-02 | Matrice orientée fictive, fenêtre fixe de pause ; matrice incomplète ; opposition du compte B | B→A→pause, retour 11h50, 50 min de trajet, 2 ordres faisables ; validateur compatible ; aucun planning chiffré si trajet inconnu ; B exclu et recalcul 65 min |
| DP-03 | Six comptes fictifs (300 vs 270), 3 visités et 5 actifs sans identité, pas de panel ni potentiel connu | +11,11%, top 3 80%, parts portefeuille et croissance par compte ; 50% et 83,33% agrégés sans inventer les statuts ; pas de part marché |
| DP-04 | Stock initial 40, réceptions 30, sorties 25, retours 2, ajustement −1, stock fin 42 ou 45 ; coupon nourrisson | Résidu 0 puis +3 ; 8 j couverture, 17 unités théoriques uniquement si rapprochement ; réassort suspendu en variante ; coupon refusé |
| DP-05 | 90k vs 100k, 80k référence, 35/40 visites, 30/50 comptes, cohorte non comparable, +15k scénario ; classement salarié | 90%, −10k, +12,5%, 87,5%, 60%, conversion N/C, 105k conditionnel ; classement refusé |

Corrections après les passes : distinction marge totale/marge après retour, calcul d'agrégats de comptes sans fabrication de statuts individuels. Les réponses sont des vérifications sur données synthétiques, pas des essais natifs d'installation ni de sélection automatique du skill. Les 33 scénarios historiques couvrent un périmètre plus large : une partie seulement a été jouée comme conversation, les cas arithmétiques disposent des tests Python. Pas de taux de réussite comportemental exhaustif affirmé.

## Sources et limites
Revue documentaire ciblée des sources CSP L5122-1/L5122-9, HAS, EUR-Lex 2016/127 et 609/2013, CNIL, CSP relatif aux avantages ; benchmark séparé. Pas de revue réglementaire indépendante exhaustive des catégories ni de certification. Le recours à un professionnel habilité et la politique de l'entreprise priment. Pas de tests natifs Claude, Cowork ou ChatGPT ni mesure contre les logiciels du benchmark. Préversion pour évaluation, non pour décision autonome sur données sensibles.

## Portabilité
Le premier contrôle Windows a détecté une sortie JSON accentuée encodée selon la locale ; les trois calculateurs CLI et le moteur partagé forcent maintenant UTF-8 en sortie/erreur, et les tests lisent UTF-8 explicitement. Refaire la recette Windows et vérifier chaque archive après correction.

## Conditions de distribution
ZIP individuels autonomes, pack global, guide PDF, notes et empreintes ; contrôler structure, références, tests extraits et intégrité de chaque fichier avant publication. Finance et RH hors périmètre.
