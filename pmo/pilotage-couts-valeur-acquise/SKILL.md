---
name: pilotage-couts-valeur-acquise
description: "Piloter la performance coût et avancement physique, réconcilier coûts encourus et valeur acquise, établir CPI SPI EAC TCPI et scénarios ; utiliser pour budget projet, reste à faire et comité de pilotage."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "GP-02"
  langue: "fr"
---

# Pilotage des coûts et valeur acquise

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/evm.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Confirmer référence de performance approuvée, date de statut, devise, WBS et règles d'acquisition objectives : lot terminé, jalon pondéré ou quantités réellement reçues. Comparer les coûts encourus (factures, charges à payer, temps valorisé selon règle finance) sur même périmètre ; exclure trésorerie, engagements non encourus et double comptage. Séparer réserve de management non distribuée du BAC.
2. Par lot disjoint, saisir BAC/PV/EV/AC/ETC et preuve EV. Le total AC de contrôle finance est indépendant, pas la somme de la même extraction. Ne pas déduire EV du coût engagé ni du temps écoulé ; sans preuve EV, signaler mesure indisponible. Un lot dont PV, EV ou AC est inconnu ne vaut pas zéro.
3. Exécuter le calculateur, expliquer écarts SV/CV, indices SPI/CPI, reste budgétaire et EAC : bottom-up (estimation indépendante du reste), efficacité future conforme au budget, et efficacité coût poursuivie. Le SPI est en valeur, pas en jours ni date de fin. Ne pas utiliser le scénario CPI mécanique si changement de périmètre, coût atypique ou base incohérente. Au BAC déjà gagné, vérifier s'il reste des coûts de clôture ; seul l'ETC bottom-up les inclut.
4. Rapprocher le bottom-up (incluant coût résiduel, engagements à encourir et risques non comptés deux fois) de la prévision statistique. Identifier causes des écarts, comparer arbitrages et faire valider le référentiel ; ne pas remplacer BAC par EAC pour masquer un écart.
5. Restituer montant, hypothèse, base, validité, écarts et action ; ne pas cumuler un impact de risque déjà inclus dans ETC.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
