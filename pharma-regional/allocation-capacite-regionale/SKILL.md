---
name: allocation-capacite-regionale
description: "Arbitrer la capacité et les renforts d’une région pharma en fonction de la charge admissible, des minima de service, des plafonds et du budget de temps ; comparer scénarios et conflits, sans affecter des salariés."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DR-02"
  langue: "fr"
---

# Allocation de capacité régionale

**Décision attendue :** comment répartir un volume limité de renforts entre territoires et montrer explicitement le service restant non couvert ?

1. Lire `references/cadre-reglementaire.md` et `references/methodes.md`. Définir cycle, population admissible, fréquence approuvée, volume d'heures de service et administrative/logistique, capacité réellement disponible, plafond de renfort par territoire et minimum de service. L'opposition au contact prime. Exclure toute donnée individuelle ou de santé ; aucune affectation nominative.
2. Convertir en blocs homogènes de capacité nette (minutes/heures/journées), en intégrant trajets, pauses et aléas séparément avant le calcul. Ne pas supposer une journée équivalente à un nombre universel de visites. Les contraintes de compétence/territoire et de déplacement doivent être validées avant agrégation.
3. Utiliser `scripts/allocation.py` avec `assets/exemple-allocation.json`. Satisfaire d'abord les minima de service attestés ; si impossibles, restituer le conflit, pas une allocation forcée. Puis maximiser les blocs de charge admissible non couverte pondérés par des priorités de service validées (sans valeur monétaire ni pression de prescription). Comparer avec une priorité neutre et une baisse de capacité. Les blocs non répartissables restent libres.
4. Présenter chaque secteur avant/après et charge résiduelle, les compromis et coûts d'opportunité. Ne pas transformer les priorités en score de salarié. Vérifier plausibilité terrain, période, temps de travail et autorisations ; demander feedback terrain et validation du manager avant tout changement.
5. Livrer `assets/arbitrage-capacite.md`. Si données inconnues, diagnostic non chiffré ou scénario conditionnel distinct ; pas de résultat prétendument optimal sur entrées inventées.
