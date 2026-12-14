"""Calculs RH sur agrégats autorisés. Python >= 3.9, sans dépendance.
Entrée JSON: mode flux, reporting ou projection. Voir références du skill.
"""
import json
import math
import sys

FLUX = {"debut", "fin", "entrees", "sorties", "ajustement", "moyen", "methode_moyen", "demissions"}
REPORT = {"heures_prevues", "heures_absence", "heures_formation", "etp_moyen", "masse_brute", "formations_realisees", "formations_exigibles"}
STEP = {"periode", "entrees", "sorties", "transferts_nets", "ajustement", "cible"}


def schema(obj, keys):
    if not isinstance(obj, dict) or set(obj) != keys:
        raise ValueError("Champs exacts requis; aucune donnée individuelle")


def count(v, signed=False):
    if v is None:
        return None
    if type(v) is not int or (not signed and v < 0):
        raise ValueError("Effectifs/événements: entier valide ou null requis")
    return v


def number(v):
    if v is None:
        return None
    if type(v) not in (int, float) or not math.isfinite(v) or v < 0:
        raise ValueError("Nombre fini non négatif ou null requis")
    return v


def ratio(n, d, factor=100):
    if n is None or d is None or d == 0:
        return None
    return round(factor * n / d, 4)


def bounded(n, d, label):
    if n is not None and d is not None and n > d:
        raise ValueError(label + ": numérateur supérieur au dénominateur")


def flow(d):
    schema(d, FLUX)
    a, b, en, so = [count(d[k]) for k in ("debut", "fin", "entrees", "sorties")]
    adj, dem = count(d["ajustement"], True), count(d["demissions"])
    bounded(dem, so, "Démissions")
    m = number(d["moyen"])
    method = d["methode_moyen"]
    if method == "moyenne_bornes":
        if m is not None:
            raise ValueError("Moyenne des bornes: moyen doit être null")
        m = (a + b) / 2 if a is not None and b is not None else None
    elif method == "observe":
        if m is None:
            raise ValueError("Moyenne observée: valeur requise")
    elif method == "inconnu":
        if m is not None:
            raise ValueError("Moyenne inconnue: moyen doit être null")
    else:
        raise ValueError("Méthode d'effectif moyen inconnue")
    residual = None if None in (a, b, en, so, adj) else b - (a + en - so + adj)
    status = "incomplet" if residual is None else ("rapproche" if residual == 0 else "ecart")
    if m == 0 and method == "observe" and any(v is not None and v > 0 for v in (a, b, en, so)):
        raise ValueError("Effectif moyen observé nul incompatible avec activité")
    # Un rapprochement réussi n'atteste pas la qualité ou l'anonymat des données.
    ok = status == "rapproche"
    return {"statut": status, "residu_effectif": residual, "effectif_moyen": m,
            "methode_moyen": method, "variation_effectif": None if None in (a, b) else b-a,
            "solde_mouvements": en-so if ok else None,
            "taux_entree_pct": ratio(en,m) if ok else None,
            "taux_sortie_pct": ratio(so,m) if ok else None,
            "taux_rotation_pct": ratio(en+so,m,50) if ok else None,
            "taux_demission_pct": ratio(dem,m) if ok else None,
            "part_demissions_sorties_pct": ratio(dem,so) if ok else None}


def reporting(d):
    schema(d, {"flux", "indicateurs"})
    r = flow(d["flux"])
    v = d["indicateurs"]
    schema(v, REPORT)
    h, ab, form, etp, masse = [number(v[k]) for k in ("heures_prevues", "heures_absence", "heures_formation", "etp_moyen", "masse_brute")]
    fait, du = count(v["formations_realisees"]), count(v["formations_exigibles"])
    bounded(ab, h, "Heures d'absence")
    bounded(fait, du, "Actions de formation")
    return {"mouvements": r, "autres_indicateurs": {
        "taux_absence_pct": ratio(ab,h), "heures_formation_par_etp": ratio(form,etp,1),
        "masse_brute_par_etp_eur": ratio(masse,etp,1), "taux_realisation_formation_pct": ratio(fait,du)}}


def projection(d):
    schema(d, {"debut", "etapes"})
    stock = count(d["debut"])
    steps = d["etapes"]
    if not isinstance(steps,list) or not steps:
        raise ValueError("Étapes ordonnées non vides requises")
    seen, out = set(), []
    for s in steps:
        schema(s, STEP)
        p = s["periode"]
        if not isinstance(p,str) or not p.strip() or p in seen:
            raise ValueError("Période non vide et unique requise")
        seen.add(p)
        en, so, target = [count(s[k]) for k in ("entrees","sorties","cible")]
        tr, adj = count(s["transferts_nets"],True), count(s["ajustement"],True)
        end = None if None in (stock,en,so,tr,adj) else stock+en-so+tr+adj
        if end is not None and end < 0:
            raise ValueError("Effectif projeté négatif: scénario incohérent")
        gap = None if None in (end,target) else target-end
        out.append({"periode":p,"debut":stock,"fin_projetee":end,"cible":target,
                    "ecart_cible":gap,"besoin_theorique":None if gap is None else max(0,gap),
                    "excedent_theorique":None if gap is None else max(0,-gap)})
        stock = end
    return {"statut":"scenario_conditionnel","etapes":out}


def calculate(d):
    schema(d,{"mode","agregats_autorises","donnees"})
    if d["agregats_autorises"] is not True:
        raise ValueError("Utiliser uniquement des agrégats dont l'usage est autorisé")
    modes = {"flux":flow,"reporting":reporting,"projection":projection}
    if not isinstance(d["mode"],str) or d["mode"] not in modes:
        raise ValueError("Mode inconnu")
    return {"mode":d["mode"],"resultats":modes[d["mode"]](d["donnees"]),
            "limite":"Contrôle arithmétique seulement; périmètre, sources et confidentialité à valider."}


def main():
    try:
        if len(sys.argv)!=2:
            raise ValueError("Usage: python calculs-sociaux.py donnees.json")
        with open(sys.argv[1],encoding="utf-8") as f:
            result=calculate(json.load(f))
        print(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2))
    except (ValueError,TypeError,OverflowError,OSError) as exc:
        print(str(exc),file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
