# Méthode et limites

## Entrée et méthode

- devise, periode code, base=attribution_non_causale_et_scenarios_incrementaux, budget_additionnel_max couvrant média + autres coûts de campagne, couts_reconcilies vrai si sources finance rapprochées (pas une preuve automatique).
- campagnes : code, depense_media, cout_hors_media, revenu_attribue net, cout_variable_attribue et commandes_attribuees dédoublonnées dans cette campagne (entier). Valeurs inconnues null. Ne pas importer crédits fractionnaires comme commandes entières. Pas de CPA/ROAS si media nul. Cohérence revenu et 0 commande.
- ROAS = revenu/media ; coût d'achat média par commande = media/commandes. Contribution disponible pour média = revenu net−coûts variables−hors média (peut être négative) ; ROAS d'équilibre à volume/mix/coût hors média observés = revenu/contribution disponible quand tous deux positifs, sinon null. Contribution nette attribuée = disponible−media. Le seuil change si marge/mix/coût changent.
- Scenarios : code, campagne, depense_media_add, cout_hors_media_add, revenu_add (peut être négatif), cout_variable_add >=0, capacite_ok vrai/faux/null, base_prevision hypothese/experience/inconnu. Alternatives exclusives, non additionnées ; plafond sur sommes des dépenses additionnelles média+hors média, pas sur coûts variables qui sont retranchés de la valeur. Si capacité/recette ou coûts inconnus, classement bloqué sauf scénario déjà impossible. Base expérience exige vérification humaine de l'étude et de son périmètre.
- Contribution additionnelle = revenu_add−cout_variable_add−media_add−hors_media_add. Meilleure valeur nette parmi scénarios donnés faisables et complets ; aucun optimum global, aucun effet causal adjugé par le calculateur. Scénario sans dépense additionnelle à coût/revenu zéro comme référence. En cas de coût de service réduit, modéliser coût évité séparément hors version.

Références : [Google Ads, attribution models](https://support.google.com/google-ads/answer/6259715), [Conversion Lift](https://support.google.com/google-ads/answer/12003020) (différence mesure attribuée et expérimentale).
