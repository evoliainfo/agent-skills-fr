# Méthode et limites

## Entrée et méthode

- base=ab_fixe_50_50_independant ; taux_reference p0, effet_detectable d>0 avec p0+d<1, effet_min_utile et hausse_max_garde_fou (différences absolues en proportions, pas % relatifs). effectif_planifie_par_bras >= effectif primaire indicatif. Flags duree_plan_atteinte, analyse_prevue, randomisation_confirmee, donnees_valides après vérification humaine. A/B avec n, succes, evenements_indesirables entiers 0..n ; même unité assignée, un événement binaire par unité, dénominateur ITT.
- Effectif indicatif par bras : ceil(((z_0.975*sqrt(2*p_bar*(1-p_bar))+z_0.8*sqrt(p0*(1-p0)+p1*(1-p1)))/d)^2 + 2/d), p1=p0+d, p_bar=(p0+p1)/2. Approximation normale avec correction indicative de continuité, test de différence nulle, pas puissance garantie pour dépasser le seuil utile ni garde-fou. Fixer volume/durée avant test ; faire dimensionnement indépendant plus exigeant si besoin.
- Différence = pB−pA. IC 95 % normal non poolé : delta ± z_0.975*sqrt(pA*(1−pA)/nA+pB*(1−pB)/nB), borné [−1,1]. Exiger >=10 succès ET échecs par bras et métrique ; prudence, approximation seulement. Garde-fou même méthode, plus élevé = pire ; borne haute < tolérance pour non-infériorité pratique. Aucun test d'équivalence ; critère conjoint, pas de correction multi-tests pour exploration hors modèle.
- SRM 50/50 : chi2=(nA−nB)^2/(nA+nB), p=erfc(sqrt(chi2/2)), 1 degré liberté, vérification à n total >=20 ; seuil de qualité 0,01. Absence de SRM ne prouve pas une randomisation saine. IC descriptif si qualité invalide, ne pas inférer causalité. Tous les contrôles de plan et d'intégrité priment avant décision.
- Taux et IC en flottants, précision d'affichage à contrôler ; le statut compare valeurs brutes. Pas de module tiers, pas de bayésien ni séquentiel.

Références : [NIST TN 2106, comparaison de proportions et dimensionnement §2.1.3](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2106.pdf#page=15), [Microsoft, Sample Ratio Mismatch](https://learn.microsoft.com/en-gb/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys).
