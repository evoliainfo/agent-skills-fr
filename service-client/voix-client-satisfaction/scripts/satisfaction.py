"""Mesures NPS et CSAT distinctes, couverture et thèmes primaires."""
from commun import *

def counts(x,n):
    if type(x) is not list or len(x)!=n:raise ValueError("Distribution sur échelle exacte attendue")
    return [whole(v) for v in x]
def nps(p,d,n):
    return fraction(Decimal(100)*(p-d),n)
def calculate(d):
    schema(d,"base segments");basis(d["base"],"enquete_cohorte_unique")
    rows=[];themes={};unknown=0;tp=td=tn=ts=tc=invn=invc=0
    for s in unique(d["segments"]):
        schema(s,"code invites_nps notes_nps invites_csat notes_csat feedback_codes themes sans_theme")
        nn=counts(s["notes_nps"],11);cc=counts(s["notes_csat"],5)
        n=sum(nn);c=sum(cc);ni=whole(s["invites_nps"]);ci=whole(s["invites_csat"])
        if n>ni or c>ci:raise ValueError("Réponses excédant population invitée")
        p=sum(nn[9:]);de=sum(nn[:7]);sat=sum(cc[3:])
        f=whole(s["feedback_codes"]);u=whole(s["sans_theme"]);t=s["themes"]
        if type(t) is not list:raise ValueError("Liste de thèmes attendue")
        if t:unique(t)
        count=0
        for line in t:
            schema(line,"code nombre");v=whole(line["nombre"]);count+=v;themes[line["code"]]=themes.get(line["code"],0)+v
        if count+u!=f:raise ValueError("Codage primaire non réconcilié")
        unknown+=u;tp+=p;td+=de;tn+=n;ts+=sat;tc+=c;invn+=ni;invc+=ci
        rows.append({"code":s["code"],"nps":nps(p,de,n),"nps_repondants":n,"taux_reponse_nps":fraction(Decimal(n),ni),"borne_nonreponse_basse":nps(p,de+ni-n,ni),"borne_nonreponse_haute":nps(p+ni-n,de,ni),"csat":fraction(Decimal(sat),c),"csat_repondants":c,"taux_reponse_csat":fraction(Decimal(c),ci),"feedback_codes":f,"sans_theme":u})
    return {"segments":rows,"nps_global":nps(tp,td,tn),"taux_reponse_nps_global":fraction(Decimal(tn),invn),"csat_global":fraction(Decimal(ts),tc),"taux_reponse_csat_global":fraction(Decimal(tc),invc),"themes":[{"code":k,"nombre":v} for k,v in sorted(themes.items(),key=lambda x:(-x[1],x[0]))],"sans_theme":unknown}
if __name__=="__main__":sys.exit(cli(calculate))
