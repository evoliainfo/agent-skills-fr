# Méthode et limites

## Entrée et méthode

- date_statut ISO, version_reference code, devise, base=couts_encourus_meme_perimetre. Chaque lot : BAC (budget à achèvement, >0), PV (valeur planifiée à date), EV (valeur budgétée du travail physiquement réalisé), AC (coût encouru), ETC (coût futur bottom-up), ev_justifie booléen établi après vérification, jamais généré d'après un taux de dépense. PV/EV bornées par BAC et mêmes règles cumulées. AC/ETC >=0 ; régularisations nettes négatives nécessitent rapprochement préalable hors calculateur. Contrôle AC exact à précision de saisie.
- SV=EV−PV, CV=EV−AC, SPI=EV/PV, CPI=EV/AC. En dessous de 1, signal défavorable si valeurs positives et comparables ; division par zéro => null. Si AC non réconcilié, pas de métrique basée sur AC. Si EV sans preuve, aucune métrique basée sur EV.
- EAC bottom-up=AC+ETC ; EAC efficacité prévue=AC+(BAC−EV) ; EAC CPI=AC+(BAC−EV)/CPI (équivalent BAC/CPI avant achèvement, si CPI valide). VAC bottom-up=BAC−EAC bottom-up. TCPI vers BAC=(BAC−EV)/(BAC−AC) seulement si reste de travail positif et budget restant positif ; impossible sinon, pas de division trompeuse.
- Hypothèses différentes, pas intervalle probabiliste. ETC inclut tout le reste et n'intègre pas automatiquement les changements proposés ni la réserve. EAC côté coûts, pas flux de trésorerie. Pas de calcul de délai à partir du SPI.

Références : [PMI, Earned Value Management: Reading the Numbers](https://www.pmi.org/blog/earned-value-management) ; [GAO Cost Estimating and Assessment Guide, GAO-20-195G, chapitre 18](https://www.gao.gov/assets/gao-20-195g.pdf#page=269).
