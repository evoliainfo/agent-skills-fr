---
name: negociation-rentabilite-offres
description: "Calculer une offre B2B négociée : CA net, contribution après coût direct et frais proportionnels, prix plancher, remise maximale et volume compensateur. Utiliser pour préparer une négociation et valider un seuil économique; pas pour fixer un prix de marché ni envoyer une offre."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "DC-04"
  langue: "fr"
---

# Négociation et rentabilité des offres

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/offre.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Confirmer unité de vente, montant HT catalogue, quantité, remise, coût direct unitaire complet pertinent, coûts fixes spécifiques à l'offre (pas tous les frais d'entreprise), taux de frais sur CA net, seuil de contribution souhaité et autorisations. Si coût inconnu ou taux non validé, refuser le seuil.
2. Exécuter le calculateur sur l'exemple. Distinguer taux de marge sur CA et majoration sur coût ; vérifier contribution catalogue vs négociée, seuil arrondi au centime supérieur, remise maximale compatible. La contribution n'est pas bénéfice net. Si devise sans deux décimales, adapter ce modèle hors script et le signaler.
3. Examiner volume compensateur à contribution identique au catalogue initial, sous hypothèse de coûts unitaires et coûts fixes inchangés. Ne pas recommander ce volume sans capacité et demande documentées. S'il n'existe pas, proposer une alternative ou refuser la concession.
4. Préparer une concession conditionnelle (volume ferme, durée ou périmètre, coûts de service, conditions de règlement avec validation finance), sans inventer la disposition à payer. Vérifier le contrat et délégation ; ne jamais envoyer, approuver ou communiquer à un concurrent. Pas de décision tarifaire automatique.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
