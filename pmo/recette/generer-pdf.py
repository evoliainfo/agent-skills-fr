"""Génération de deux livrables PDF reproductibles, reportlab requis."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
D=Path(__file__).resolve().parents[2]/"distribution_PMO_RC1_MIT"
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
 txt(c,48,H-34,"AGENT SKILLS FR  /  COLLECTION 07",10,"Helvetica-Bold","#A6E4DB")
 txt(c,48,H-69,title,24,"Helvetica-Bold","#FFFFFF")
 txt(c,48,H-93,sub,11,col="#FFFFFF")
 txt(c,48,29,"RC1 MIT  •  1 janvier 2027  •  Cas synthétiques / gestion de projet",9,col=muted)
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
g=build("Guide_installation_et_utilisation_PMO.pdf","Guide des compétences gestion de projet et PMO")
header(g,1,3,"Gestion de projet et PMO","Cinq décisions, cinq compétences autonomes")
y=H-146
items=[
("GP-01","Planification et chemin critique","Recalculer le reste, les marges et les effets d'un retard."),
("GP-02","Pilotage des coûts et valeur acquise","Distinguer dépense et progrès ; prévoir le coût final."),
("GP-03","Gestion des risques et incidents","Séparer exposition résiduelle, coûts d'incident et actions."),
("GP-04","Gouvernance, changements et jalons","Vérifier preuves obligatoires et changements approuvés."),
("GP-05","Arbitrage du portefeuille et capacité","Comparer scénarios, valeur nette et capacité disponible.")]
for code,name,desc in items:
 color(g,light);g.roundRect(48,y-70,W-96,72,7,fill=1,stroke=0)
 txt(g,60,y-18,code,10,"Helvetica-Bold",teal);txt(g,112,y-18,name,13,"Helvetica-Bold")
 para(g,60,y-36,desc,W-120,10,14);y-=82
block(g,y-5,"Validation technique","65 tests de calcul distincts, cinq exemples CLI et contrôles des archives. Benchmark skills.sh, PMI, GAO, GovS 002 et Orange Book documenté. Aucun outil PPM imposé.")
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
 ("Contrôler les erreurs critiques","Vérifier planning non nivelé, coût non réconcilié, risque inconnu, critère obligatoire en échec et surcharge. Aucune décision ou modification automatique."),
 ("Tester les cinq cas","Planning, valeur acquise, registre de risques, changements/jalons et arbitrage PMO. Éprouver aussi les cas incomplets et les décisions refusées."),
 ("Benchmark documenté","Les inspirations ont été recherchées sur skills.sh, puis rapprochées des références métier. Aucun code tiers copié ni installé. Popularité et audits automatiques ne prouvent pas la qualité."),
 ("Limites","Préversion technique, pas de test natif d'installation ni revue PMO ou financière indépendante. Pas de certification ni de pilotage automatisé. Aucun gain réel démontré.")
]:y=block(g,y,a,b)
txt(g,48,y,"Catalogue, cas, protocole et sources",12,"Helvetica-Bold",teal);y-=20
txt(g,48,y,"github.com/evoliainfo/agent-skills-fr",11,col=teal)
g.linkURL("https://github.com/evoliainfo/agent-skills-fr/tree/main/pmo",(48,y-3,390,y+13),relative=0)
g.showPage();g.save()

c=build("Cas_pratique_COPIL_PMO.pdf","Cas pratique de comité de pilotage")
header(c,1,3,"Le projet va-t-il dériver ?","GP-01 / GP-02  -  Référence V1, état à J5")
y=H-142
w=(W-116)/3
metric(c,48,y,w,"J15","Cible de fin")
metric(c,58+w,y,w,"J16","Fin prévisionnelle",red)
metric(c,68+2*w,y,w,"+1 j","Écart à la cible",red)
y-=94
txt(c,48,y,"Reste à faire à J5 (jours ouvrés)",14,"Helvetica-Bold",teal);y-=32
x0=175; step=28
for j in range(5,17):
 x=x0+(j-5)*step
 color(c,"#DCE7E8");c.rect(x,y-104,.7,110,fill=1,stroke=0)
 txt(c,x-4,y+9,str(j),8,col=muted)
for i,(label,start,end,crit) in enumerate([("B - intégration",5,13,True),("C - préparation",5,7,False),("D - recette",13,16,True)]):
 yy=y-20-32*i
 txt(c,48,yy+4,label,10,"Helvetica")
 color(c,red if crit else teal);c.roundRect(x0+(start-5)*step,yy,(end-start)*step,14,3,fill=1,stroke=0)
 color(c,red);c.rect(x0+(15-5)*step,y-104,1,108,fill=1,stroke=0)
y-=129
y=para(c,48,y,"B et D critiques ; C a 6 jours de marge sur la fin prévisionnelle. Si B prend 2 jours de plus, fin J18. Calendrier unique et liens fin-début ; capacité non nivelée.",size=10,leading=14)-20
txt(c,48,y,"Valeur acquise : 50 % du budget dépensé",14,"Helvetica-Bold",teal);y-=24
for label,val in [("PV - planifié",120),("EV - réalisé",90),("AC - encouru",100)]:
 txt(c,48,y-10,label,10);color(c,light);c.roundRect(170,y-14,308,16,3,fill=1,stroke=0)
 color(c,teal if label.startswith("PV") else red if label.startswith("AC") else "#44869A")
 c.roundRect(170,y-14,308*val/200,16,3,fill=1,stroke=0);txt(c,485,y-10,f"{val} k€",10)
 y-=27
y-=5
metric(c,48,y,w,"0,90","CPI : coût",red)
metric(c,58+w,y,w,"0,75","SPI : avancement",red)
metric(c,68+2*w,y,w,"225 k€","Coût final bottom-up",red)
y-=88
para(c,48,y,"BAC 200 k€ ; ETC 125 k€ + AC 100 k€ = EAC 225 k€ (+25 k€). Scénarios efficacité prévue 210 k€ ou CPI constant 222,22 k€. SPI en valeur, pas en jours.",size=10,leading=14)
c.showPage()
header(c,2,3,"Que décider au COPIL ?","GP-03 / GP-04  -  Risques, changements, jalon")
y=H-142
txt(c,48,y,"Risques : une exposition partiellement quantifiée",14,"Helvetica-Bold",teal);y-=21
y=table(c,y,["Code","Nature","Exposition / coût","Action"],[["R1","Risque","20 → 6 k€","Revue échue"],["R2","Risque","Inconnue","Nommer responsable"],["I1","Incident","15 k€ de coût futur","Vérifier l'ETC"]],[56,84,156,201])
y=para(c,48,y,"R1 : p 40 % × 50 k€ avant mesure, p 20 % × 30 k€ après preuve. R2 : impact connu mais probabilité inconnue. Total des risques non calculable ; un incident n'est pas une exposition à additionner sans rapprochement.",size=10,leading=14)-24
txt(c,48,y,"Changements : ne pas confondre autorisé et proposé",14,"Helvetica-Bold",teal);y-=25
metric(c,48,y,w,"200 k€","Référence V1")
metric(c,58+w,y,w,"208 k€","+8 k€ approuvés")
metric(c,68+2*w,y,w,"223 k€","+15 k€ proposés",gold)
y-=90
y=para(c,48,y,"Budgets théoriques hors chevauchement. Le coût final EAC n'est pas recalculé par addition des changements : revoir les estimations dans la nouvelle référence.",size=10,leading=14)-20
txt(c,48,y,"Passage de jalon",14,"Helvetica-Bold",teal);y-=19
y=table(c,y,["Critère","Obligatoire","Statut"],[["Recette","Oui","Échec"],["Sécurité","Oui","Inconnu"],["Formation","Non","OK"]],[190,140,167])
txt(c,48,y,"BLOQUÉ",19,"Helvetica-Bold",red);y-=25
para(c,48,y,"Corriger la recette ; obtenir la preuve de sécurité ; réévaluer coût et délai. Le sponsor décide après preuves, jamais le script.",size=11,leading=15)
c.showPage()
header(c,3,3,"Quel portefeuille retenir ?","GP-05  -  Scénarios T1, périmètre indépendant")
y=H-142
metric(c,48,y,w,"100 k€","Budget plafond")
metric(c,58+w,y,w,"100 j","Capacité DEV")
metric(c,68+2*w,y,w,"40 j","Capacité QA")
y-=93
txt(c,48,y,"Comparer les scénarios soumis au comité",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Scénario","Coût","Valeur nette","DEV / QA","Faisable"],[["S0 : P0","20 k€","10 k€","20 / 10 j","Oui"],["S1 : P0 + A","90 k€","80 k€","110 / 30 j","Non"],["S2 : P0+B+C","90 k€","75 k€","100 / 40 j","Oui"],["S3 : P0+C","45 k€","35 k€","40 / 20 j","Non"]],[110,74,102,107,104])
y-=8
txt(c,48,y,"Charge DEV (jours)",14,"Helvetica-Bold",teal);y-=23
for label,val,crit in [("S0",20,False),("S1",110,True),("S2",100,False),("S3",40,False)]:
 txt(c,48,y-12,label,11,"Helvetica-Bold");color(c,light);c.roundRect(100,y-15,360,18,3,fill=1,stroke=0)
 color(c,red if crit else teal);c.roundRect(100,y-15,360*val/120,18,3,fill=1,stroke=0)
 txt(c,470,y-12,f"{val} j",10);y-=30
color(c,gold);c.rect(400,y+11,1,120,fill=1,stroke=0);txt(c,390,y-3,"100 j",9,col=gold);y-=30
txt(c,48,y,"S2 à instruire, pas à approuver automatiquement",14,"Helvetica-Bold",teal);y-=21
y=para(c,48,y,"S1 dépasse la capacité DEV de 10 jours ; S3 omet le prérequis B. S2 offre la meilleure valeur nette des scénarios fournis faisables (75 k€), mais sans marge de charge. Si budget limité à 80 k€, seul S0 est faisable parmi les scénarios soumis.",size=11,leading=15)-15
para(c,48,y,"Vérifier séquencement B/C, bénéfices non redondants et capacité réelle ; tester un scénario dégradé. Cas fictif : aucune économie ni valeur réalisée démontrée.",size=10,leading=14,col=muted)
c.showPage();c.save()
