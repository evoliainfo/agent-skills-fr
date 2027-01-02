"""Génération de deux livrables PDF reproductibles, reportlab requis."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
D=Path(__file__).resolve().parents[2]/"distribution_SERVICE_CLIENT_RC1_MIT"
D.mkdir(exist_ok=True)
W,H=A4
navy="#172D38"; teal="#137F78"; ink="#213640"; muted="#52666D"; light="#E7F2F1"; red="#AC4747"; gold="#9F6A22"
def build(name,title):
 c=canvas.Canvas(str(D/name),pagesize=A4,invariant=1);c.setTitle(title);return c
def color(c,v):c.setFillColor(HexColor(v))
def txt(c,x,y,text,size=11,font="Helvetica",col=ink):
 color(c,col);c.setFont(font,size);c.drawString(x,y,text)
def para(c,x,y,t,w=W-96,size=11,leading=15,col=ink):
 for line in simpleSplit(t,"Helvetica",size,w):
  txt(c,x,y,line,size,col=col);y-=leading
 return y
def header(c,n,total,title,sub):
 color(c,navy);c.rect(0,H-112,W,112,fill=1,stroke=0)
 txt(c,48,H-34,"AGENT SKILLS FR  /  COLLECTION 09",10,"Helvetica-Bold","#A6E4DB")
 txt(c,48,H-69,title,24,"Helvetica-Bold","#FFFFFF")
 txt(c,48,H-93,sub,11,col="#FFFFFF")
 txt(c,48,29,"RC1 MIT  •  2 janvier 2027  •  Cas synthétiques / service client",9,col=muted)
 txt(c,W-70,29,f"{n} / {total}",9,col=muted)
def block(c,y,title,body):
 txt(c,48,y,title,14,"Helvetica-Bold",teal)
 return para(c,48,y-21,body)-15
def metric(c,x,y,w,value,label,col=teal):
 color(c,light);c.roundRect(x,y-64,w,64,7,fill=1,stroke=0)
 txt(c,x+10,y-24,value,19,"Helvetica-Bold",col);para(c,x+10,y-40,label,w-20,9,11,muted)
def table(c,y,heads,rows,widths):
 x=48; color(c,navy);c.rect(x,y-22,sum(widths),22,fill=1,stroke=0)
 pos=x
 for a,w in zip(heads,widths):txt(c,pos+6,y-14,a,9,"Helvetica-Bold","#FFFFFF");pos+=w
 y-=22
 for i,row in enumerate(rows):
  color(c,"#F0F4F4" if i%2==0 else "#FFFFFF");c.rect(x,y-26,sum(widths),26,fill=1,stroke=0)
  pos=x
  for a,w in zip(row,widths):
   txt(c,pos+6,y-16,str(a),9.2);pos+=w
  y-=26
 return y-16
g=build("Guide_installation_et_utilisation_Service_Client.pdf","Guide des compétences Service client et Customer Success")
header(g,1,3,"Service client et Customer Success","Cinq décisions, cinq compétences autonomes")
y=H-146
items=[
("SC-01","Pilotage des tickets et SLA","Priorité, délais contractuels, escalade et réponse à valider."),
("SC-02","Capacité, backlog et coût du service","Réconcilier la charge, calculer coût et renfort nécessaire."),
("SC-03","Voix du client et satisfaction","NPS, CSAT, taux de réponse, thèmes et limites."),
("SC-04","Rétention et revenus récurrents","Pont MRR, GRR, NRR, pertes et expansion."),
("SC-05","Onboarding et risque client","Jalons prouvés, fraîcheur et capacité de suivi.")]
for code,name,desc in items:
 color(g,light);g.roundRect(48,y-70,W-96,72,7,fill=1,stroke=0)
 txt(g,60,y-18,code,10,"Helvetica-Bold",teal)
 txt(g,112,y-18,name,13,"Helvetica-Bold")
 para(g,60,y-37,desc,size=10,col=muted)
 y-=82
y=block(g,y-14,"Validation technique","75 tests distincts, cinq exemples CLI, contrôles des archives et benchmark skills.sh. Aucun compte d'outil support requis.")
g.showPage()
header(g,2,3,"Installer et démarrer","Un ZIP individuel = une compétence")
y=H-146
for title,body in [
("Télécharger","Décompresser uniquement le pack complet pour obtenir les cinq archives individuelles."),
("Claude","Dans un espace autorisant les skills, importer le ZIP individuel. Vérifier l'autorisation d'exécution de code."),
("ChatGPT","Dans un espace disposant de Skills, utiliser l'import prévu. Vérifier l'analyse de sécurité et les autorisations."),
("Sans import natif","Extraire le ZIP puis joindre le SKILL.md, les références utiles et les données autorisées. Demander explicitement de suivre le workflow. Ce n'est pas une installation native."),
("Contrôler le premier résultat","Rejouer les exemples fictifs, demander sources, hypothèses, calcul et décision. Ne pas transmettre de données nominatives ou de secrets.")]:
 y=block(g,y,title,body)
txt(g,48,y,"Documentation officielle",12,"Helvetica-Bold",teal);y-=20
for label,url in [("Claude : utiliser les skills","https://support.claude.com/en/articles/12512180-use-skills-in-claude"),("ChatGPT : utiliser les skills","https://help.openai.com/en/articles/20001066-skills-in-chatgpt")]:
 txt(g,48,y,label,11,col=teal);g.linkURL(url,(48,y-3,300,y+12),relative=0);y-=18
g.showPage()
header(g,3,3,"Mesurer la valeur","Ne pas confondre résultats fictifs et performance réelle")
y=H-146
for title,body in [
("Comparer à la méthode habituelle","Geler les mêmes données et corrigés, alterner l'ordre de passage. Mesurer minutes actives, écarts de calcul et décisions validées."),
("Contrôler les erreurs critiques","Vérifier horloges SLA, flux, cohortes d'enquêtes, MRR et preuves de valeur. Ne pas inventer de délai, de score prédictif ni de gain."),
("Tester cinq cas","SLA, capacité, satisfaction, rétention et adoption. Éprouver aussi échéances ouvertes, faible réponse, écart de rapprochement, données périmées et effort inconnu."),
("Benchmark documenté","Inspirations recherchées sur skills.sh, confrontées aux références Zendesk, Atlassian, Stripe, SurveyMonkey, Gainsight et CNIL. Aucun code tiers installé ou copié."),
("Limites","Préversion technique, pas de test d'installation natif, revue métier/finance indépendante ni gain réel démontré. Aucune action sur CRM, envoi client ou connexion externe.")]:
 y=block(g,y,title,body)
txt(g,48,y,"Catalogue, cas, protocole et sources",12,"Helvetica-Bold",teal);y-=20
txt(g,48,y,"github.com/evoliainfo/agent-skills-fr",11,col=teal)
g.linkURL("https://github.com/evoliainfo/agent-skills-fr",(48,y-3,350,y+12),relative=0)
g.showPage();g.save()

c=build("Cas_pratique_Revue_Relation_Client.pdf","Revue de la relation client — Cas pratique")
header(c,1,3,"Faire face à la charge","SC-01 / SC-02  -  SLA et capacité (vues distinctes)")
y=H-142
txt(c,48,y,"Triage et horloges contractuelles",14,"Helvetica-Bold",teal);y-=24
y=table(c,y,["Ticket","Priorité","Réponse (min)","Résolution (min)","Revue"],[["T1","P1","45 / 60","300 / 240 ouverte","2 - P1"],["T2","P4","60 / 60 ouverte","60 / 240 ouverte","3 - échéance"],["T3","P4","5 / 60 ouverte","5 / 240 ouverte","1 - sensible"]],[58,57,120,139,123])
y=para(c,48,y,"100 % de conformité des réponses terminées... sur un seul événement. T1 a dépassé son SLA de résolution de 60 min. T3 sensible est prioritaire pour une revue habilitée.",size=10,leading=14)-24
txt(c,48,y,"Backlog hebdomadaire réconcilié",14,"Helvetica-Bold",teal);y-=25
y=table(c,y,["Ouverture","Nouveaux","Réouverts","Transferts nets","Résolutions","Clôture"],[["200","+500","+50","+10","-600","160"]],[80,82,82,99,91,63])
w=(W-116)/3
metric(c,48,y,w,"20 €","Coût / résolution")
metric(c,58+w,y,w,"8 %","Réouverture cohorte mature")
metric(c,68+2*w,y,w,"160","Backlog semaine prévue")
y-=88
txt(c,48,y,"Réduire le backlog à 100 : scénario de capacité",13,"Helvetica-Bold",teal);y-=32
x=165;span=375
for label,v,tone in [("Capacité actuelle",600,navy),("Résolutions requises",660,teal)]:
 txt(c,48,y-2,label,10);color(c,light);c.roundRect(x,y-5,span,13,3,fill=1,stroke=0)
 color(c,tone);c.roundRect(x,y-5,span*v/760,13,3,fill=1,stroke=0)
 txt(c,x+span*v/760+5,y-2,str(v),10,"Helvetica-Bold",tone);y-=27
y-=5
y=para(c,48,y,"Hypothèses : 760 tickets disponibles, 300 h payées, 80 % productif, 24 min/résolution. Il faut 60 résolutions supplémentaires : 30 h payées à 40 €/h.",size=10,leading=14)-17
metric(c,48,y,240,"+30 h","Renfort nécessaire")
metric(c,298,y,249,"1 200 €","Coût additionnel hypothétique")
y-=87
para(c,48,y,"Plafond 80 h : scénario faisable selon le modèle, à valider selon compétences, horaires, SLA et budget. Capacité moyenne ≠ garantie de temps d'attente.",size=10,leading=14)
c.showPage()
header(c,2,3,"Écouter et fidéliser","SC-03 / SC-04  -  Satisfaction et MRR (vues distinctes)")
y=H-142
txt(c,48,y,"NPS : lire le score avec la couverture",14,"Helvetica-Bold",teal);y-=24
y=table(c,y,["Segment","Répondants / invités","NPS","CSAT"],[["A","100 / 1 000","+20","60 %"],["B","100 / 100","+60","90 %"],["Global","200 / 1 100","+40","65 %"]],[80,190,115,112])
y=para(c,48,y,"Pour A, les non-répondants peuvent théoriquement faire varier le score de -88 à +92 : bornes extrêmes, pas intervalle de confiance. CSAT global : 78/120. Feedbacks : délai 35, facture 20, sans thème 15 sur 70.",size=10,leading=14)-20
txt(c,48,y,"La croissance peut masquer une rétention fragile",14,"Helvetica-Bold",teal);y-=31
w=(W-116)/3
metric(c,48,y,w,"+30 %","Croissance du MRR")
metric(c,58+w,y,w,"70 %","GRR - rétention brute",gold)
metric(c,68+2*w,y,w,"90 %","NRR - rétention nette",gold)
y-=88
txt(c,48,y,"Pont du revenu mensuel récurrent (k€)",12,"Helvetica-Bold",teal);y-=31
# Waterfall with directly labeled start and end.
vals=[100,20,-10,-20,40,130];labs=["Début","Expansion","Contraction","Churn","Nouv./réact.","Fin"]
width=54;step=80;x0=59;basey=y-132;scale=0.92;prev=0
for i,(v,l) in enumerate(zip(vals,labs)):
 x=x0+i*step
 if i==0 or i==5:lo=0;hi=v;shade=navy
 else:lo=min(prev,prev+v);hi=max(prev,prev+v);shade=teal if v>0 else red
 color(c,shade);c.rect(x,basey+lo*scale,width,(hi-lo)*scale,fill=1,stroke=0)
 label=str(v) if i in (0,5) else f"{v:+}"
 txt(c,x+5,basey+hi*scale+6,label,10,"Helvetica-Bold",shade)
 txt(c,x,basey-15,l,8.5,col=muted)
 prev=v if i==0 or i==5 else prev+v
y=basey-38
y=para(c,48,y,"MRR début 100 k€, fin 130 k€. Les 40 k€ de nouveaux/réactivés ne changent pas la rétention de la cohorte historique. 30 k€ de MRR brut perdus ; 1 compte sur 3 perdu.",size=10,leading=14)-18
para(c,48,y,"Décision : expliquer les motifs de perte et de contraction avant d'augmenter le budget d'acquisition. Pas de revenu sauvé ou de churn prédit.",size=10,leading=14)
c.showPage()
header(c,3,3,"Prouver la valeur client","SC-05  -  Onboarding et actions sous capacité finie")
y=H-142
txt(c,48,y,"Actions à examiner",14,"Helvetica-Bold",teal);y-=24
y=table(c,y,["Compte","Signal","Effort","Scénario"],[["A","Jalon critique non prouvé en retard","4 h","Proposé"],["B","Jalon non critique en retard","2 h","Non couvert"],["C","Revue périmée, terme proche","1 h","Proposé"]],[65,243,70,119])
w=(W-116)/3
metric(c,48,y,w,"5 h","Capacité disponible")
metric(c,58+w,y,w,"5 h","Actions A + C proposées")
metric(c,68+2*w,y,w,"2 h","Action B non couverte",gold)
y-=91
y=block(c,y,"A — obtenir une preuve de valeur","Identifier le blocage, confirmer le critère métier, le responsable et la date. Un jalon critique non prouvé ne signifie pas que le compte va résilier.")
y=block(c,y,"B — arbitrer le manque de capacité","Signaler l'action non couverte. Soumettre réaffectation, renfort ou révision de l'échéance au responsable ; ne pas effacer le retard.")
y=block(c,y,"C — actualiser la revue avant le terme","Recouper adoption, objectifs et preuve existante avec interlocuteur habilité. Une ancienne preuve n'établit pas l'état actuel.")
y=block(c,y,"Revue de succès","Préparer objectifs, baseline, preuve de valeur, écart, plan, responsables et prochaine revue. MRR exposé descriptif, aucun score de churn ou revenu sauvé.")
para(c,48,y,"Les cinq vues sont indépendantes et fictives. Ne pas additionner leurs montants ni présenter leurs hypothèses comme des gains réalisés.",size=10,leading=14,col=muted)
c.showPage();c.save()
