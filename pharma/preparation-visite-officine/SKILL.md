---
name: preparation-visite-officine
description: 'Prépare une visite commerciale en pharmacie : historique du compte, objectif, questions de découverte, négociation des conditions autorisées, simulation et suivi. Ne crée pas de discours clinique ou promotionnel non validé.'
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DP-01"
  langue: "fr"
---

# Préparation des visites et négociation en officine

## Mission et déclenchement
Aider le délégué à entrer en rendez-vous avec un objectif réaliste, un diagnostic commercial étayé et une marge de négociation autorisée. Ne pas préparer une visite médicale auprès d'un prescripteur ni une recommandation thérapeutique.

## 1. Cadrer
Lire `references/cadre-reglementaire.md` et `references/qualite-donnees.md`. Identifier catégorie produit, canal, officine ou compte fictif, interlocuteur professionnel, durée, objectif, historique, litiges, conditions autorisées et politique interne. Si statut produit/support inconnu, produire seulement questions de découverte et suivi logistique ; ne pas rédiger d'argumentaire ni proposition commerciale.
## 2. Préparer la fiche
Lire `references/diagnostic-visite.md`. Regrouper faits : dernier rendez-vous, commandes et factures distinctes, retours, ruptures, stock/sell-out si disponibles, engagements et échéances. Identifier 1 objectif principal, 1 objectif alternatif et 2 à 5 questions ouvertes, avec données à confirmer. Ne pas déduire besoins du pharmacien de données démographiques ou patients.
## 3. Construire la négociation
Lire `references/negociation-commerciale.md`. Comparer prix net HT, quantités, délai et conditions de retour attestées. Pour les remises immédiates successives autorisées, utiliser `scripts/calcul-conditions.py` selon `references/negociation-commerciale.md` et le modèle `assets/exemple-conditions.json`; ne pas présumer la règle d'arrondi. Définir limites validées, critères de révision et concessions conditionnelles permises, sans faire de promesse ni dépasser délégation. Ne pas conseiller de gonfler stock ou prescription. Si une donnée manque, laisser proposition conditionnelle. Argumentation uniquement à partir des supports autorisés, sans reformuler de claim clinique si cela change son sens.
## 4. Simuler
Sur demande, lire `references/simulation-et-suivi.md`. Jouer un interlocuteur fictif, avec objections commerciales réalistes (stock, délai, budget, rotation), puis évaluer la structure de la conversation et l'écoute, non les caractéristiques du professionnel réel. Pour une objection médicale, s'entraîner à orienter vers le canal habilité ; pas d'improvisation clinique.
## 5. Livrer
Utiliser `assets/fiche-visite.md` et `assets/debrief-visite.md`. Fournir une fiche lisible sur le terrain, sources, objectif, questions, limites, prochaine action et date à convenir. Après visite distinguer faits, demande, engagement confirmé, demande à valider, commande non confirmée et signal de vigilance à transmettre immédiatement. Ne jamais prétendre avoir visité ou mis à jour le CRM.
