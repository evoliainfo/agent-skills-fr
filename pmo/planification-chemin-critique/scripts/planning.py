"""CPM fin-début, calendrier unique, reste à faire à date de statut."""
from commun import schema,whole,code,unique,basis,cli

def calculate(d):
    schema(d,"unite jour_statut jour_cible taches")
    basis(d["unite"],"jours_ouvres")
    day=whole(d["jour_statut"]); target=whole(d["jour_cible"])
    tasks={}
    for t in unique(d["taches"],limit=250):
        schema(t,"code duree_reference reste etat predecesseurs")
        c=t["code"]; dur=whole(t["duree_reference"],0,10000); rem=whole(t["reste"],0,10000)
        state=t["etat"]; deps=t["predecesseurs"]
        if state not in ("termine","en_cours","a_faire") or (state=="termine")!=(rem==0):
            raise ValueError("État incompatible avec le reste ; jalon atteint = termine")
        if type(deps) is not list or len(deps)>250 or len({code(x) for x in deps})!=len(deps):
            raise ValueError("Dépendances invalides")
        tasks[c]=(dur,rem,state,deps)
    for c,(_,_,state,deps) in tasks.items():
        if any(x not in tasks or x==c for x in deps):raise ValueError("Prédécesseur inexistant ou boucle")
        if state!="a_faire" and any(tasks[x][2]!="termine" for x in deps):
            raise ValueError("Activité commencée avant achèvement d'un prédécesseur")
    order=[]; pending=set(tasks)
    while pending:
        ready=sorted(c for c in pending if set(tasks[c][3])<=set(order))
        if not ready:raise ValueError("Cycle de dépendances")
        order.extend(ready);pending.difference_update(ready)
    successors={c:[] for c in tasks}
    for c,t in tasks.items():
        for dep in t[3]:successors[dep].append(c)
    def pass_network(idx):
        early={};finish={}
        for c in order:
            early[c]=max((finish[x] for x in tasks[c][3]),default=0)
            finish[c]=early[c]+tasks[c][idx]
        end=max(finish.values())
        late={}
        for c in reversed(order):
            late[c]=min((late[x] for x in successors[c]),default=end)-tasks[c][idx]
        return early,finish,late,end
    _,_,_,base=pass_network(0)
    es,ef,ls,left=pass_network(1)
    result={}
    for c in order:
        if tasks[c][2]=="termine":
            result[c]={"etat":"termine","debut_prevu":None,"fin_prevue":None,"marge_totale":None}
        else:
            result[c]={"etat":tasks[c][2],"debut_prevu":day+es[c],"fin_prevue":day+ef[c],"marge_totale":ls[c]-es[c]}
    return {"duree_reference":base,"jour_fin_prevu":day+left,"ecart_cible":day+left-target,
            "ecart_reference":day+left-base,"critiques":sorted(c for c in result if result[c]["marge_totale"]==0),
            "taches":result,"tout_termine":all(t[2]=="termine" for t in tasks.values()),
            "ressources_nivelees":False}
if __name__=="__main__":raise SystemExit(cli(calculate))
