# Méthode et limites

## Entrée et méthode

- devise, periode_conversion code, fenetre_jours 1..365, base=commandes_uniques_net_ht, controle_commandes et controle_revenu (indépendants), parcours_exhaustifs_disjoints vrai seulement si exhaustivité et unicité prouvées. Chaque parcours agrégé code, canaux liste ordonnée de codes dans fenêtre (vide=pas de parcours connu), commandes entières, revenu_net signé (retours/avoirs inclus dans même périmètre). INCONNU réservé, DIRECT n'est pas remplacé automatiquement. Aucun ordre individuel. Pas d'estimation pour une visite non reliée.
- Somme commandes et revenus doit être égale aux contrôles. Premier contact attribue 100 % à cs[0], dernier 100 % à cs[-1] ; chemin vide 100 % à INCONNU dans chaque modèle. Conservation exacte des totaux. Part inconnue=commandes sans parcours/commandes totales.
- plateformes : éventuellement [] ou codes uniques, commandes_declarees numériques (fractionnaires admises si plateforme), null si inconnues. Somme brute uniquement, jamais total commercial. Écart affiché si contrôle CRM réconcilié et declarations_comparables vrai établi pour fenêtre/événement/périmètre ; peut refléter overlap, différences de mesure ou couverture – pas une mesure exacte des doubles comptes. Aucun écart forcé en absence de comparabilité.
- Attribution = règle de crédit sur contacts observés, pas causalité, ni modèle data-driven, ni modèle GA4. Les contacts non observés peuvent modifier conclusions ; comparer fenêtres et tester expérimentalement si mandat. Aucun revenu réattribué à un client identifié.

Sources : [Google Analytics, fenêtre d'attribution](https://support.google.com/analytics/answer/16291704), [paramètres d'attribution](https://support.google.com/analytics/answer/10597962), [Google Ads, Conversion Lift](https://support.google.com/google-ads/answer/14102450) pour distinction attribution/incrémentalité.
