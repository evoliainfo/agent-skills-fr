# Méthode et limites

## Entrée et méthode

- devise, unite=personnes_uniques (unité logique unique documentée), fenetre_complete, cohorte_imbriquee, controle_entree, controle_final indépendants ; etapes ordonnées codes et volumes entiers (ou null). Une unité ayant atteint l'étape j a atteint toutes les précédentes dans même fenêtre. Taux refusés si maturation/imbriquement/contrôle manquants ; volumes croissants même avec inconnues refusés.
- Transition vers j = N_j/N_{j-1}; pertes= N_{j-1}−N_j; taux global=N_final/N_initial. Si dénominateur nul, taux null.
- cible_etape (code destination non première), taux_cible [0,1], marge_par_conversion (contribution nette des coûts variables et coûts additionnels par résultat final, hors coût du changement), cout_changement sur horizon identique. Projection fin = entrants cible × taux_cible × (N_final/N_cible), dernier facteur=1 si dernière étape. Si cible intermédiaire observée 0, pas de taux aval, scénario null. Pas de cascade de hausses.
- Conversions add=projection−N_final, valeur nette = conversions add × marge−coût (si connus). Conversions_add_seuil=arrondi supérieur coût/marge positive. Les espérances peuvent être fractionnaires ; aucun client partiel observé. Hypothèses constantes, ne pas promettre un gain ; inclure coût de capacité marginal dans marge.

Source : [Stripe, indicateurs SaaS](https://stripe.com/fr-be/resources/more/essential-saas-metrics) (conversion de prospects), [page-cro](https://www.skills.sh/coreyhaines31/marketingskills/page-cro) (dimensions qualitatives à adapter) et [Google Analytics, fenêtre de conversion](https://support.google.com/analytics/answer/16291704).
