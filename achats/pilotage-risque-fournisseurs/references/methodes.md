# Performance et risque fournisseurs — référence

## Méthodes
OTIF = lignes dues livrées intégralement à l'heure / toutes lignes dues, y compris non livrées échues. Rejets = unités rejetées / unités inspectées ; si inspection partielle ne pas extrapoler à tout le volume sans plan d'échantillonnage. Dénominateur zéro → null, jamais 100 %. Seuils locaux entrés en décimaux 0..1, strictement inférieurs (OTIF) ou supérieurs (rejets) déclenchent alerte. Part dépense = dépense fournisseur / total non négatif, calculée sur la population complète fournie. Critique et alternative non démontrée = alerte continuité ; qualification non démontrée = alerte générale. Aucune preuve de défaillance imminente ni classement pondéré.

Exemple : F1 55 % des dépenses, OTIF 88 % vs cible 95 %, rejets 3 % vs max 2 %, fournisseur critique sans alternative démontrée. F2 97,5 % OTIF et 1 % rejets. F3 données de performance nulles et qualification/alternative inconnues : demander preuve, pas un taux nul.

Sources : [CIPS Performance fournisseurs](https://1prd-dxp.cips.org/intelligence-hub/supplier-relationship-management/performance), [Anthropic vendor-management](https://www.skills.sh/anthropics/knowledge-work-plugins/vendor-management), [Happy supplier-recommendation](https://www.skills.sh/happy-technologies-llc/happy-platform-skills/supplier-recommendation).
