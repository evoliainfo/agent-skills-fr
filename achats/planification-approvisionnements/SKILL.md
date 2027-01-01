---
name: planification-approvisionnements
description: "Projeter stock net en jours, réceptions confirmées, demande, délai et sécurité; calculer une quantité de réapprovisionnement sous MOQ, multiple et maximum. Utiliser pour préparer une décision MRP simple d'article indépendant, pas pour passer commande ni calculer un plan de production multi-niveaux."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "AC-05"
  langue: "fr"
---

# Planification des approvisionnements

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Si Python 3 disponible, exécuter `scripts/stock.py` avec le chemin du JSON (aucun paquet tiers). Sortie JSON sur stdout. Si le script refuse, expliquer la condition, demander uniquement l'information indispensable ; ne pas contourner.

1. Confirmer date de photographie, stock net disponible (physique libéré moins engagements antérieurs non inclus dans la demande future ; peut être négatif si backlog), demande journalière future non tronquée par ruptures passées, réceptions datées confirmées et non confirmées, délai réaliste entier en jours calendaires, stock de sécurité validé, MOQ/multiple/maximum et coût. Cohérence unité, pas d'engagement double-compté. Aucun taux de service inventé.
2. Construire un horizon de 1 à 366 jours incluant délai et période de revue, avec demande chaque jour, jours sans demande explicitement 0. Réceptions supposées début de journée et demande fin de journée ; les jours sont relatifs à la photographie (J1 lendemain). Délai = jour le plus tôt de réception d'une nouvelle commande, pas date garantie. Réceptions hors horizon à documenter, non intégrées ; ne pas compter réceptions non confirmées.
3. Exécuter projection. Distinguer stock net négatif (besoin non couvert), seuil de sécurité entamé et quantité suggérée. Une quantité calculée à partir du jour de réception ne résout pas la rupture avant ce jour. Si délai incompatible, maximum insuffisant, demande nulle avec besoin ou coût inconnu, signaler plutôt que forcer une commande.
4. Contrôler projection avec commande (hypothétique), capacité de stockage, péremption, budget et faisabilité fournisseur ; tester demande plus forte ou retard de réception. Demander accélération ou solution alternative en cas de risque avant délai, sans engager. Aucun ordre MRP, commande, paiement ou réservation automatique.

Restituer `assets/note-decision.md`, distinguer données, hypothèses et actions proposées. Ne pas exécuter d'action externe.
