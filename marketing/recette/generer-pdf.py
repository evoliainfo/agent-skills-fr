"""Génération de deux livrables PDF reproductibles, reportlab requis."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
D=Path(__file__).resolve().parents[2]/"distribution_MARKETING_RC1_MIT"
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
 txt(c,48,H-34,"AGENT SKILLS FR  /  COLLECTION 08",10,"Helvetica-Bold","#A6E4DB")
 txt(c,48,H-69,title,24,"Helvetica-Bold","#FFFFFF")
 txt(c,48,H-93,sub,11,col="#FFFFFF")
 txt(c,48,29,"RC1 MIT  •  2 janvier 2027  •  Cas synthétiques / marketing",9,col=muted)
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
g=build("Guide_installation_et_utilisation_Marketing.pdf","Guide des compétences Marketing et Growth")
header(g,1,3,"Marketing et Growth","Cinq décisions, cinq compétences autonomes")
y=H-146
items=[
("MG-01","Économie de l'acquisition et cohortes","CAC complet, contribution réalisée, récupération à horizon fixe."),
("MG-02","Rentabilité des campagnes et budget","ROAS, marge attribuée et scénarios budgétaires additionnels."),
("MG-03","Diagnostic du funnel et conversion","Transitions comparables, scénario et seuil économique."),
("MG-04","Expérimentation et décision A/B","Effectif indicatif, IC, répartition, garde-fou et effet utile."),
("MG-05","Attribution marketing et réconciliation","Crédits premier/dernier contact, CRM et sources inconnues.")]
for code,name,desc in items:
 color(g,light);g.roundRect(48,y-70,W-96,72,7,fill=1,stroke=0)
 txt(g,60,y-18,code,10,"Helvetica-Bold",teal);txt(g,112,y-18,name,13,"Helvetica-Bold")
 para(g,60,y-36,desc,W-120,10,14);y-=82
block(g,y-5,"Validation technique","73 tests de calcul distincts, cinq exemples CLI et contrôles des archives. Benchmark skills.sh, Stripe, Google, NIST et Microsoft documenté. Aucun compte publicitaire requis.")
g.showPage()
header(g,2,3,"Installer et démarrer","Un ZIP individuel = une compétence")
y=H-145
for a,b in [
 ("Télécharger","Décompresser uniquement le pack complet pour obtenir les cinq archives individuelles."),
 ("Claude","Dans un espace autorisant les skills, importer le ZIP individuel. Vérifier l'autorisation d'exécution de code."),
 ("ChatGPT","Dans un espace disposant de Skills, utiliser l'import prévu. Vérifier l'analyse de sécurité et les autorisations."),
 ("Sans import natif","Extraire le ZIP puis joindre le SKILL.md, les références utiles et les données autorisées. Demander explicitement de suivre le workflow. Ce n'est pas une installation native."),
 ("Contrôler le premier résultat","Rejouer les exemples fictifs, demander sources, hypothèses, calculs et décisions. Ne pas transmettre de données nominatives ni de coûts confidentiels non autorisées.")
]:y=block(g,y,a,b)
txt(g,48,y,"Documentation officielle",12,"Helvetica-Bold",teal);y-=20
for label,url in [("Claude : utiliser les skills","https://support.claude.com/en/articles/12512180-use-skills-in-claude"),("ChatGPT : utiliser les skills","https://help.openai.com/en/articles/20001066-skills-in-chatgpt")]:
 txt(g,48,y,label,11,col=teal);g.linkURL(url,(48,y-3,350,y+13),relative=0);y-=19
g.showPage()
header(g,3,3,"Mesurer la valeur","Ne pas confondre résultats fictifs et performance réelle")
y=H-145
for a,b in [
 ("Comparer à la méthode habituelle","Geler les mêmes données et résultats de référence. Alterner l'ordre de passage. Mesurer minutes actives, écarts arithmétiques, décisions validées et erreurs critiques."),
 ("Contrôler les erreurs critiques","Vérifier cohortes immatures, coût non réconcilié, attribution non causale, contrôle SRM et garde-fou, données inconnues. Aucune dépense ni modification live."),
 ("Tester les cinq cas","CAC et cohortes, campagnes, funnel, A/B et attribution. Éprouver aussi coût incomplet, chevauchement, fenêtre, SRM, manque de puissance et contrôle CRM."),
 ("Benchmark documenté","Les inspirations ont été recherchées sur skills.sh, puis rapprochées des références métier. Aucun code tiers copié ni installé. Popularité et audits automatiques ne prouvent pas la qualité."),
 ("Limites","Préversion technique, pas de test natif d'installation ni revue marketing, finance ou statistique indépendante. Aucune certification ni gain réel démontré.")
]:y=block(g,y,a,b)
txt(g,48,y,"Catalogue, cas, protocole et sources",12,"Helvetica-Bold",teal);y-=20
txt(g,48,y,"github.com/evoliainfo/agent-skills-fr",11,col=teal)
g.linkURL("https://github.com/evoliainfo/agent-skills-fr/tree/main/marketing",(48,y-3,390,y+13),relative=0)
g.showPage();g.save()

c=build("Cas_pratique_Revue_Growth.pdf","Cas pratique de revue Growth")
header(c,1,3,"Croissance rentable ?","MG-01 / MG-02  -  Cohortes et campagnes (vues distinctes)")
y=H-142
txt(c,48,y,"CAC complet vs contribution à 3 mois",14,"Helvetica-Bold",teal);y-=21
y=table(c,y,["Cohorte","Clients","CAC","Contribution","Net acquisition"],[["A","60","200 €","7,5 k€","-4,5 k€"],["B","25","400 €","12 k€","+2 k€"]],[76,68,85,125,143])
y=para(c,48,y,"B coûte deux fois plus cher à acquérir, mais récupère son CAC au mois 3 ; A reste déficitaire. Horizon observé, pas LTV ni flux de trésorerie. CAC global pondéré 258,82 €.",size=10,leading=14)-24
txt(c,48,y,"ROAS : comparer aussi la contribution",14,"Helvetica-Bold",teal);y-=21
y=table(c,y,["Campagne","Média","CA attribué","Variable + autres","ROAS","Net attribué"],[["A","5 k€","20 k€","16,5 k€","4,00","-1,5 k€"],["B","5 k€","15 k€","8 k€","3,00","+2 k€"]],[76,67,86,111,66,91])
y-=7
txt(c,48,y,"Décomposition des revenus attribués (en k€)",12,"Helvetica-Bold",teal);y-=25
for label,rev,var,other,media in [("A",20,16,.5,5),("B",15,7.5,.5,5)]:
 txt(c,48,y-10,label,12,"Helvetica-Bold")
 x0=90;scale=17
 for v,col in [(var,"#9DBEBF"),(other,gold),(media,navy)]:
  color(c,col);c.rect(x0,y-14,v*scale,16,fill=1,stroke=0);x0+=v*scale
 if rev>var+other+media:
  color(c,teal);c.rect(x0,y-14,(rev-var-other-media)*scale,16,fill=1,stroke=0)
 x=90+rev*scale;color(c,red);c.rect(x,y-18,1,25,fill=1,stroke=0)
 txt(c,480,y-10,("-1,5 k€" if label=="A" else "+2 k€"),10,"Helvetica-Bold",red if label=="A" else teal);y-=28
for label,col,x in [("Variable","#9DBEBF",48),("Hors média",gold,150),("Média",navy,264),("Contribution +",teal,350)]:
 color(c,col);c.rect(x,y-4,10,10,fill=1,stroke=0);txt(c,x+14,y-2,label,9)
y-=22
y=para(c,48,y,"Trait rouge = revenu attribué. Seuil ROAS A 5,71 ; B 2,14 au mix observé. Ces valeurs ne mesurent pas la causalité publicitaire.",size=10,leading=14)-21
txt(c,48,y,"Budget additionnel de 5 k€ : scénarios",14,"Helvetica-Bold",teal);y-=19
y=table(c,y,["Option","Dépense add.","Contribution add.","Base"],[["S0 : sans hausse","0 €","0 €","Référence"],["S1 : A","3,2 k€","-1,2 k€","Hypothèse"],["S2 : B","3,2 k€","+1,3 k€","Hypothèse"]],[164,106,126,101])
para(c,48,y,"Instruire S2 avec preuve d'incrémentalité, garde-fou de marge et capacité. Ne pas engager de budget automatiquement.",size=10,leading=14)
c.showPage()
header(c,2,3,"Où tester la conversion ?","MG-03 / MG-04  -  Funnel et expérience A/B indépendants")
y=H-142
txt(c,48,y,"Cohorte : de la visite au client",14,"Helvetica-Bold",teal);y-=22
y=table(c,y,["Étape","Volume","Taux étape"],[["Visiteurs uniques","10 000","-"],["Formulaires","1 000","10 %"],["Leads qualifiés","400","40 %"],["Clients","100","25 %"]],[235,130,132])
w=(W-116)/3
metric(c,48,y,w,"125","Clients scénario")
metric(c,58+w,y,w,"+25","Clients additionnels")
metric(c,68+2*w,y,w,"+2 k€","Contribution nette")
y-=86
y=para(c,48,y,"Qualification 40 % → 50 %, taux aval 25 % maintenu. Marge 200 €/client, coût changement 3 k€ ; seuil +15 clients. Hypothèse à tester : clarifier offre et qualification.",size=10,leading=14)-22
txt(c,48,y,"A/B : distinguer effet utile et bruit",14,"Helvetica-Bold",teal);y-=24
y=table(c,y,["Bras","Assignés","Succès","Taux","Indésirables"],[["A","10 000","1 000","10 %","200"],["B","10 000","1 300","13 %","210"]],[70,112,105,90,120])
txt(c,48,y,"Différence de conversion (points)",10,"Helvetica-Bold",teal);y-=53
x0=70;span=450
def at(v):return x0+(v+1)*span/6
color(c,"#CAD8DB");c.rect(x0,y,span,1,fill=1,stroke=0)
for v in [-1,0,1,2,3,4,5]:
 x=at(v);color(c,muted);c.rect(x,y-3,1,7,fill=1,stroke=0);txt(c,x-4,y-17,str(v),8,col=muted)
color(c,gold);c.rect(at(.5),y-6,1,40,fill=1,stroke=0);txt(c,at(.5)-14,y+38,"+0,5",9,col=gold)
color(c,teal);c.rect(at(2.1167),y+17,at(3.8833)-at(2.1167),4,fill=1,stroke=0);c.circle(at(3),y+19,5,fill=1,stroke=0)
txt(c,at(2.1167)-12,y+27,"2,12",8,col=teal);txt(c,at(3.8833)-6,y+27,"3,88",8,col=teal)
y-=35
y=para(c,48,y,"+3 points, IC95 % [2,12 ; 3,88]. Garde-fou +0,10 pt, IC95 % [-0,29 ; 0,49], borne haute < tolérance 0,8 pt. SRM p=1. B soumise à décision si protocole et intégrité vérifiés.",size=10,leading=14)-13
para(c,48,y,"Effectif primaire indicatif 3 941/bras, plan fictif 10 000/bras. Dimensionner séparément garde-fou et effet minimal utile. Pas de gain garanti.",size=10,leading=14,col=muted)
c.showPage()
header(c,3,3,"À qui attribuer les ventes ?","MG-05  -  Crédit descriptif, non causal")
y=H-142
metric(c,48,y,w,"100","Commandes CRM")
metric(c,58+w,y,w,"20 k€","Revenu net")
metric(c,68+2*w,y,w,"10 %","Sans parcours connu",gold)
y-=91
txt(c,48,y,"Même chiffre d'affaires, deux lectures",14,"Helvetica-Bold",teal);y-=23
for label,f,l in [("SOCIAL",40,0),("SEARCH",30,70),("EMAIL",20,0),("DIRECT",0,20),("INCONNU",10,10)]:
 txt(c,48,y-5,label,10,"Helvetica-Bold")
 for i,v in enumerate([f,l]):
  yy=y-6-i*13
  color(c,"#E7F2F1");c.roundRect(145,yy,320,9,2,fill=1,stroke=0)
  if v>0:color(c,teal if i==0 else "#557A90");c.roundRect(145,yy,320*v/100,9,2,fill=1,stroke=0)
  txt(c,474,yy+1,str(v),9)
 y-=37
for label,col,x in [("Premier contact",teal,145),("Dernier contact","#557A90",300)]:
 color(c,col);c.rect(x,y-5,10,10,fill=1,stroke=0);txt(c,x+14,y-3,label,9)
y-=29
y=para(c,48,y,"SEARCH : 30 → 70 commandes créditées (6 → 14 k€) selon la règle. Aucun changement de revenu réel. INCONNU conservé, DIRECT distinct.",size=11,leading=15)-15
metric(c,48,y,(W-108)/2,"150","Déclarations plateformes brutes",gold)
metric(c,60+(W-108)/2,y,(W-108)/2,"+50","Écart brut au CRM",gold)
y-=84
y=para(c,48,y,"Comparabilité supposée vérifiée dans ce cas. L'écart n'est pas un nombre exact de doublons et les déclarations ne sont pas un chiffre d'affaires. Examiner fenêtres, définitions, overlap et couverture.",size=11,leading=15)-18
txt(c,48,y,"Décision",14,"Helvetica-Bold",teal);y-=22
para(c,48,y,"Rapprochement CRM/finance, puis test d'incrémentalité et contribution pour toute réallocation. Ces cinq vues fictives sont indépendantes : ne pas additionner leurs montants ni leurs gains.",size=11,leading=15)
c.showPage();c.save()
