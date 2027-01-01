---
name: negociation-economies-achats
description: "Préparer une négociation fournisseur et réconcilier variation de dépense prix-volume, économie au volume réel, coût de transition et écart à l'offre initiale. Utiliser pour mesurer économies négociées ou constatées, pas pour approuver un contrat."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "AC-03"
  langue: "fr"
---

# Négociation et mesure des économies achats

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/economies.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Fixer la référence de coût unitaire complet comparable et documentée (même produit, qualité, unité, devise, conditions, période et périmètre). Identifier volume de référence et volume acheté actuel. Si mix différent, segmenter en unités stables ; ne pas agréger un prix moyen non comparable. Ne pas inventer d'offre de marché ou alternative.
2. Préparer la négociation : objectif de coût, alternative réellement disponible, points non négociables, concession conditionnelle (volume ferme, durée, livraison, qualité, service ou conditions de règlement avec validation finance), limite d'autorité. Ne pas partager les offres confidentielles ni utiliser de faux devis. L'échange de concessions dépend du contexte, aucun prix imposé.
3. Préparer le JSON : coût par unité de référence et actuel net, quantité de chaque période, coût de transition incrémental explicitement non inclus dans le coût unitaire, offre initiale optionnelle. Le champ `realise_verifie` true seulement si finance a rapproché factures, volumes et coût transition sur la période ; sinon prévision conditionnelle. Exécuter le calculateur.
4. Distinguer effet volume, effet prix, économie nette à volume réel et écart à offre initiale. Ne pas additionner ces deux derniers ; aucune baisse de consommation attribuée à la négociation. Si économie nette négative, l'afficher. Ne pas annualiser sans volumes validés. Proposer une validation après réalisation.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
