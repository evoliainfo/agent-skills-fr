---
name: pilotage-tickets-sla
description: "Trier des tickets, vérifier les délais contractuels de première réponse et de résolution, préparer réponse et escalade ; utiliser pour un backlog, une réclamation, une revue SLA ou un incident support."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "SC-01"
  langue: "fr"
---

# Pilotage des tickets et SLA

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/tickets.py` avec le chemin du JSON (Python 3 standard, aucun réseau). Si données manquantes, demander seulement le nécessaire ; réconcilier avant décision.

1. Qualifier l'intention et le périmètre : assistance, anomalie, paiement, accès, réclamation, incident. Vérifier les faits avec une source autorisée et identifier l'impact métier, l'urgence, les règles de confidentialité ; distinguer un symptôme d'une cause prouvée.
2. Appliquer le contrat, le calendrier, le fuseau, les pauses et le point de départ de chaque horloge. Exporter les minutes contractuelles normalisées de première réponse et résolution ; réponse automatique exclue si contrat exige un humain. Ne jamais calculer des heures ouvrées depuis un simple âge calendaire. En cas de cible absente, ne pas inventer d'engagement.
3. Utiliser le calculateur pour une priorité indicative (matrice impact/urgence à valider), deux états par ticket, échéance restante, file de revue, escalades et conformité des épisodes terminés. Un ticket en retard encore ouvert n'entre pas au dénominateur des clôtures : présenter séparément son état. Sécurité ou incident critique passe avant le revenu du client.
4. Pour chaque cas urgent : confirmer propriétaire, faits, périmètre, impact, horloge, mitigation déjà autorisée, preuve demandée et prochaine échéance de mise à jour confirmée. Escalader au canal habilité ; ne pas diagnostiquer une fuite sans preuve.
5. Pour une réponse client, expliquer ce qui est connu, reformuler le besoin, préciser la prochaine action et l'heure de prochaine information seulement si validée. Ne jamais demander un secret, exposer des tiers, promettre remise, délai de résolution ou compensation non autorisés. Pour une réclamation complexe, préparer une réponse et une note interne séparées ; demander validation avant envoi. Après résolution vérifiée, proposer un article d'aide anonymisé, avec étapes testées et date de revue.

Restituer avec `assets/note-decision.md`. Séparer proposition, validation humaine et résultat mesuré.
