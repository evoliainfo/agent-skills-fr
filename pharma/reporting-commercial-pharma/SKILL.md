---
name: reporting-commercial-pharma
description: 'Produit un reporting commercial officinal et suivi des objectifs : CA net, objectifs, écarts, visites, couverture, commandes, prévision conditionnelle et plan d’action. Ne confond pas commandes, factures et sell-out.'
license: MIT
metadata:
  version: "0.1.0-alpha.1"
  reference: "DP-05"
  langue: "fr"
---

# Reporting commercial et objectifs

## Mission
Transformer les données terrain en synthèse décisionnelle courte, traçable et actionnable. Ne pas surveiller ni noter individuellement les collaborateurs ; périmètre portefeuille/secteur et activité autorisée.

## 1. Cadrer et rapprocher
Lire `references/cadre-reglementaire.md` et `references/qualite-donnees.md`. Définir semaine/mois/cumul, secteur, CA net HT, objectif de même base, visites planifiées/réalisées, comptes admissibles, engagements et pipeline. Contrôler commandes vs factures, avoirs, retours, doublons et cut-off. Ne pas agréger le sell-out au CA laboratoire. Marquer les inconnues et écarts.
## 2. Calculer
Lire `references/kpi-et-previsions.md`. Si Python, lire `references/utilisation-calculateur.md` et utiliser `scripts/calculs-pharma.py` en mode reporting. Comparer budget/objectif et réel, évolution, couverture, visites, conversion par cohorte si données admissibles. Ne pas confondre taux d'atteinte avec croissance ni nombre d'événements avec comptes distincts. Dénominateurs zéro/inconnus : non calculable. Prévision seulement comme scénario avec hypothèses explicites ; ne pas extrapoler mois partiel sans jours comparables.
## 3. Expliquer
Lire `references/analyse-et-actions.md`. Identifier trois à cinq constats, cause attestée ou hypothèse, impact et donnée de confirmation. Distinguer volume/prix/mix, retours, disponibilité, calendrier, périmètre. Une commande en attente n'est pas du CA réalisé. Pour les diagnostics détaillés de secteur, stock ou tournée, utiliser les méthodes DP-03, DP-04, DP-02 si disponibles ; ne pas supposer qu'elles le sont.
## 4. Restituer
Utiliser `assets/reporting-hebdomadaire.md`. Synthèse, tableau KPI, écarts, alertes et plan d'action de la prochaine période, avec responsables et dates. Prévoir données de vigilance par canal autorisé sans détails patient ; ne jamais différer un signal pour le reporting. Avant livraison : rapprochement sources, unités, calculs, périodes, hypothèses, confidentialité, conformité des actions, pas de chiffres inventés. Aucun envoi au manager ni modification CRM sans mandat.
