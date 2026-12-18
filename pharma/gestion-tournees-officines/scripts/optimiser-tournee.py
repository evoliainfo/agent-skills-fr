"""Ordonnancement exact d'une journée (1 à 8 occupations obligatoires).
Python 3.9+, aucun réseau. Matrice statique orientée fournie par l'utilisateur.
"""
import json
import sys
from itertools import permutations

def integer(v, low=0, high=1440):
    if type(v) is not int or not low <= v <= high:
        raise ValueError("Entier hors limites")
    return v

def exact(d, keys):
    if type(d) is not dict or set(d) != set(keys.split()):
        raise ValueError("Schéma exact requis")

def optimize(d):
    exact(d, "agregats_autorises debut fin marge_fin_min taches matrice_min")
    if d["agregats_autorises"] is not True:
        raise ValueError("Autorisation requise")
    start, end, margin = [integer(d[k]) for k in ("debut","fin","marge_fin_min")]
    if start >= end or margin > end-start:
        raise ValueError("Journée invalide")
    jobs=d["taches"]
    if type(jobs) is not list or not 1 <= len(jobs) <= 8:
        raise ValueError("1 à 8 occupations obligatoires (pauses incluses)")
    codes=set()
    for j in jobs:
        exact(j,"code duree fenetre_debut fenetre_fin")
        c=j["code"]
        if type(c) is not str or not c.strip() or c in codes or c in ("DEPART","FIN"):
            raise ValueError("Codes uniques requis")
        codes.add(c)
        dur=integer(j["duree"],1)
        lo,hi=integer(j["fenetre_debut"]),integer(j["fenetre_fin"])
        if lo+dur>hi:
            raise ValueError("Fenêtre plus courte que l'occupation")
    origins=codes|{"DEPART"}
    destinations=codes|{"FIN"}
    m=d["matrice_min"]
    if type(m) is not dict or set(m)!=origins:
        raise ValueError("Matrice exhaustive des origines requise")
    for a in origins:
        if type(m[a]) is not dict or set(m[a])!=destinations-{a}:
            raise ValueError("Matrice orientée exhaustive, hors diagonale, requise")
        for v in m[a].values():
            if v is not None: integer(v)
    if any(v is None for row in m.values() for v in row.values()):
        return {"statut":"matrice_incomplete","planning":None,"limite":"Trajets inconnus : aucune optimisation chiffrée."}
    jobs=sorted(jobs,key=lambda j:j["code"])
    best=None
    feasible=0
    for order in permutations(jobs):
        prev="DEPART"; clock=start; travel=0; planning=[]
        for j in order:
            t=m[prev][j["code"]]
            s=max(clock+t,j["fenetre_debut"])
            clock=s+j["duree"]
            if clock>min(j["fenetre_fin"],end-margin):
                break
            planning.append(dict(code=j["code"],debut=s,duree=j["duree"],
                                 fenetre_debut=j["fenetre_debut"],fenetre_fin=j["fenetre_fin"],trajet_min=t))
            prev=j["code"]; travel+=t
        else:
            ret=m[prev]["FIN"]
            arrival=clock+ret
            if arrival>end-margin:
                continue
            feasible+=1
            key=(travel+ret,arrival,tuple(j["code"] for j in order))
            if best is None or key<best[0]: best=(key,planning,ret)
    if best is None:
        return {"statut":"aucune_sequence_faisable_sur_entrees","planning":None,
                "ordres_faisables":0,"limite":"Aucune tâche supprimée : arbitrage humain requis."}
    key,planning,ret=best
    return {"statut":"minimum_trajets_sur_matrice","planning":dict(debut=start,fin=end,retour_min=ret,taches=planning),
            "trajets_min":key[0],"retour_a":key[1],"marge_fin_min":end-key[1],
            "ordres_faisables":feasible,
            "limite":"Minimum exact de trajet statique parmi les permutations de toutes les tâches fournies, puis retour le plus tôt; pas de trafic temps réel, ni contrôle des pauses légales."}
def main():
    # JSON CLI portable, y compris sous Windows.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        if len(sys.argv)!=2: raise ValueError("Usage : python optimiser-tournee.py donnees.json")
        with open(sys.argv[1],encoding="utf-8") as f:
            print(json.dumps(optimize(json.load(f)),ensure_ascii=False,indent=2))
    except (ValueError,TypeError,ArithmeticError,OSError) as e:
        print(str(e),file=sys.stderr);return 2
    return 0
if __name__=="__main__": sys.exit(main())
