---
name: arbitrage-portefeuille-pmo
description: "Comparer scénarios de portefeuille sous budget, capacité par métier et période, projets obligatoires et dépendances ; utiliser pour priorisation PMO, arbitrage et comités d'investissement sans score opaque."
license: MIT
metadata:
  version: "1.0.0-rc.1"
  reference: "GP-05"
  langue: "fr"
---

# Arbitrage du portefeuille et capacité PMO

Lire `references/cadre-commun.md` et `references/methodes.md`. Entrée modèle : `assets/exemple.json`. Exécuter `scripts/portefeuille.py` avec le chemin du JSON si Python 3 disponible (standard, aucun paquet ni réseau). Si refus ou résultat incomplet, expliquer et demander uniquement les données indispensables.

1. Définir horizon, stratégie, objectifs, capacité nette réellement disponible (déduire BAU, congés, support, réserve décidée ; ne pas double compter les projets obligatoires), budget et règles de décision. Normaliser capacités par profil ET période, unités cohérentes à l'intérieur de chaque case. Définir les projets obligatoires et critères d'admissibilité avec décideur ; aucun ajustement implicite de capacité.
2. Par projet, saisir coût futur comparable, bénéfice incrémental monétisé avant déduction du coût futur (même horizon, base de valeur et scénario), demande par case, dépendances, admissibilité. Déduire coûts irrécupérables du choix : seul l'incrémental futur compte. Documenter les bénéfices non monétaires et risques à part ; ne pas inventer de prix. Vérifier doubles comptes, exclusivités, synergies ; si non additifs, reconstituer des scénarios séparés adaptés hors modèle.
3. Construire au moins un statu quo avec projets obligatoires, un scénario de valeur et un scénario de capacité tendue. Chaque scénario représente un sous-ensemble de projets à démarrer/continuer sur l'horizon. Les charges doivent inclure le calendrier concret ; les dépendances exigent inclusion mais pas ordre intra-période, à contrôler séparément.
4. Exécuter le calculateur. Expliquer scénarios impossibles (budget, surcharge par case, dépendance, obligatoire absent, non admissible), inconnus, valeur nette, ex aequo. Le classement ne porte que sur les scénarios explicitement fournis et complets ; un scénario potentiellement faisable mais incomplet bloque la conclusion. Aucun meilleur portefeuille global garanti.
5. Montrer projets déplacés, valeur/opportunité sacrifiée, sensibilité baisse bénéfice/hausse coût/capacité, effets qualitatifs et décision humaine. Rejouer après modification d'une copie de l'entrée ; ne pas lancer ni stopper un projet automatiquement.

Restituer le format `assets/note-decision.md`, en séparant faits, hypothèses, limites, décision humaine et preuve de suivi.
