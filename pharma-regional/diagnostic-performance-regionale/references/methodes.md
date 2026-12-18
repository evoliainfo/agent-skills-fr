# Méthode de diagnostic et contrôles de calcul
## 1. Registre
Un secteur est un périmètre agrégé de comptes, pas un salarié. Fixer période, devise, CA net HT, définition objectif, sources et date de clôture. L'univers complet ne suffit pas à prouver la comparabilité : contrôler transferts, ouvertures, arrêts, changement de canal et avoirs. Si un secteur ne peut pas être rapproché, marquer comparable_reference=false ; mettre null les chiffres inconnus. CA signé possible. L'objectif est non négatif et de même périmètre. Ne pas additionner des chiffres de vente laboratoire et sell-out.
## 2. Écarts
Écart = CA − objectif. Déficit brut = somme des seuls écarts négatifs en valeur absolue ; excédents = somme des écarts positifs. Écart net = excédents − déficit brut. Part du déficit brut sectoriel = déficit du secteur / déficit brut régional, si celui-ci est positif et exhaustif ; une part de 70 % ne prouve ni faute ni potentiel de récupération. Taux d'atteinte = CA / objectif positif ; croissance = variation / CA référence positif avec comparaison attestée. Région non exhaustive ou base inconnue : total et ratios concernés non calculables. Pas de moyenne simple de parts de marché : ratio de sommes uniquement pour territoires non chevauchants, mêmes produits, périodes, canaux, valeur/volume et source. Sell-out et marché doivent être exprimés dans la même unité et ne sont pas CA sell-in.
## 3. Pont prix-volume-mix
Sur un univers de SKU stable, unités commerciales homogènes et volumes strictement positifs aux deux dates, prix nets moyens attestés par SKU :
- CA0 = Σ q0×p0 ; CA1 = Σ q1×p1 ; Q0 = Σ q0 ; Q1 = Σ q1.
- Volume = (Q1−Q0)×CA0/Q0.
- Mix = Σ (q1−Q1×q0/Q0)×p0.
- Prix = Σ q1×(p1−p0).
Cette convention séquentielle attribue d'abord volume/mix aux prix de référence puis prix aux volumes actuels. Les nouveaux/sortis, retours négatifs ou unités non homogènes doivent être isolés du pont et analysés séparément. Un prix net moyen inclut effets de remises/mix interne non identifiables ; ne pas en déduire une hausse tarifaire causale. Les effets sont arrondis au centime et le résidu d'arrondi explicite ; comparer le CA calculé aux données comptables et expliquer tout autre écart.
## 4. Script
Python 3.9+, bibliothèque standard. Depuis ce dossier : python scripts/diagnostic.py assets/exemple-diagnostic.json ; python scripts/diagnostic.py assets/exemple-pont.json. Validation JSON stricte, champs exacts, booléens autorise et comparabilité attestés (pas preuve réglementaire), montants décimaux jusqu'à six décimales. Résultats décimaux encodés en chaînes à six décimales, null pour non calculable. Exécuter python scripts/test_diagnostic.py. Si outil indisponible, reproduire les formules et contrôler à la main.

Le booléen marche_regional_comparable doit être vrai seulement si les bases entre secteurs sont elles-mêmes comparables (même métrique/unité/période/canal et périmètres non chevauchants). Les ratios sectoriels peuvent être admissibles sans ratio régional.
