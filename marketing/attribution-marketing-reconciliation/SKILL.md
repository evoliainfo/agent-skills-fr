---
name: attribution-marketing-reconciliation
description: "Rapprocher parcours agrégés, ventes uniques et chiffre d'affaires net, comparer crédits premier/dernier contact et écarts de déclarations ; utiliser pour attribution multi-canal, audit mesure et reporting sans preuve causale."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "MG-05"
  langue: "fr"
---

# Attribution marketing et réconciliation CRM

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/attribution.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Confirmer résultat (commande unique payée nette HT), date de conversion, fenêtre d'observation en jours, fuseau, règles de retours, sources autorisées et identité dédoublonnée à la source. Vérifier que tous les parcours couvrent EXACTEMENT la même population CRM/finance, y compris achats sans source ; aucun identifiant individuel dans le JSON. Ne pas joindre des parcours personnels ou contourner consentement.
2. Auditer définitions des plateformes : clic/vue, fenêtres, conversions assistées, modèle, devise, event date/ad date et dédoublonnage. Distinguer attribution descriptive et incrémentalité expérimentale. Un code DIRECT déclaré n'est pas une preuve de contact direct réel, ni un inconnu à redistribuer. Conserver les parcours absents en INCONNU.
3. Normaliser des agrégats disjoints par séquence de canaux observés (répétitions permises). Rapprocher total commandes et revenu avec contrôle indépendant CRM/finance, sans ajustement forcé. Exécuter calcul : premier et dernier contact observés dans la fenêtre inclusive du parcours ; aucun modèle dit vrai, aucune imitation des règles GA4.
4. Comparer sensibilités du crédit, part inconnue, canaux d'introduction et fin ; si déclarations plateformes définies comparables, afficher somme brute et écart à commandes CRM, non preuves de doublons individuels ou fraude. Ne jamais sommer comme chiffre d'affaires ni allouer les inconnues au prorata arbitraire. Identifier anomalies de tagging, délai, retours, sources et couverture sans lancer de tracking.
5. Recommander mesure améliorée (nomenclature documentée, rapprochement agrégé et test d'incrémentalité autorisé), avec responsable, échéance, contrôle et estimation économique. Ne pas déplacer budget uniquement parce qu'un modèle donne plus de crédit ; tester causalité et contribution.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
