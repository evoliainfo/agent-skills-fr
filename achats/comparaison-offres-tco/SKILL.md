---
name: comparaison-offres-tco
description: "Préparer une consultation fournisseurs privée et comparer les offres sur volume, horizon, coûts complets actualisés, conformité et capacité. Utiliser pour RFQ et TCO, pas pour signer, attribuer ou certifier la conformité d'un fournisseur."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "AC-02"
  langue: "fr"
---

# Comparaison des offres et coût total d'acquisition

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/tco.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Préparer une consultation : besoin fonctionnel, spécifications, unités, volumes annuels communs, niveaux de service et qualité requis, délais, capacité, critères éliminatoires et évaluation documentés avant lecture des offres. Lister les questions à poser et conditions contractuelles à valider. Ne pas envoyer de consultation ni divulguer d'offre concurrente.
2. Comparer mêmes volumes, horizon de 1 à 10 ans, devise, niveau de service, conditions de livraison et périmètre (incluant coûts non récupérables). Ventiler coût de mise en place, achats annuels, logistique, non-qualité, exploitation et frais de sortie moins valeur résiduelle. Les coûts annuels sont totaux sauf prix unitaire ; éviter double comptage. Le taux d'actualisation est une hypothèse non négative validée par finance ; flux annuels en fin d'année. Aucun taux inventé.
3. Déclarer conformité/qualification true uniquement si preuve vérifiée, false si non satisfaite/non démontrée. Capacité et chaque coût manquant = null ; ne pas le traiter comme zéro. Exécuter le calculateur. Comparer TCO nominal, actualisé et prix d'achat, vérifier les offres inéligibles, les ex aequo et les éléments non monétisés. Si comparaison incomplète le « meilleur » est seulement provisoire parmi offres complètes admissibles ; ne pas recommander une attribution sans lever l'incertitude.
4. Tester une sensibilité coûts/volume/taux avec valeurs approuvées, reconstruire une shortlist seulement si sécurité, conformité, continuité et qualité validées. Demander avis juridique/qualité selon le besoin. Aucune sélection ou commande automatique.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
