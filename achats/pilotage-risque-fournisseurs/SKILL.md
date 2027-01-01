---
name: pilotage-risque-fournisseurs
description: "Construire une revue fournisseur à partir de dépenses, OTIF, rejets qualité, qualification et continuité documentée. Utiliser pour QBR et plan correctif; pas pour noter arbitrairement un tiers, certifier sa conformité ou interrompre une relation."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "AC-04"
  langue: "fr"
---

# Performance et risque fournisseurs

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/risque.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Cadrer période de suivi et population de lignes dues (incluant retard non livré), unités inspectées et unités rejetées, objectifs contractuels approuvés. Ne pas comparer des taux sans base homogène ; exclure annulations selon règle documentée. Une ligne OTIF est complète et à l'heure selon date de référence fixée, pas juste expédiée.
2. Déclarer dépenses nettes non négatives par fournisseur, criticité approuvée selon impact opérationnel, qualification et alternative prête (oui/non/inconnu). « oui » exige une preuve actuelle : capacité, qualification, délai de bascule et plan de continuité testé selon le risque. Le script ne vérifie pas cette preuve, ne remplace pas due diligence ; ne pas inférer un risque de faillite à partir d'une part de dépense.
3. Exécuter le calculateur. Séparer OTIF, rejets, concentration et signaux de continuité. Si dénominateur nul, taux inconnu. Pas de score composite arbitraire ; prioriser toute qualification ou continuité critique non démontrée avant l'optimisation de coûts. Examiner les causes avec le fournisseur ; aucun déréférencement automatique.
4. Préparer QBR : constat, cible contractuelle, causes à confirmer, plan d'action correctif, responsable fonctionnel, échéance, preuve de clôture ; pour criticité élevée, scénario alternatif validé, délai de transition, capacité et coûts. Escalader au responsable qualité/risk/achats selon l'organisation.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
