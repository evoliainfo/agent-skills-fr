"""Génération de deux livrables PDF reproductibles, reportlab requis."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
D=Path(__file__).resolve().parents[2]/"distribution_ACHATS_RC1_MIT"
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
 txt(c,48,H-34,"AGENT SKILLS FR  /  COLLECTION 06",10,"Helvetica-Bold","#A6E4DB")
 txt(c,48,H-69,title,24,"Helvetica-Bold","#FFFFFF")
 txt(c,48,H-93,sub,11,col="#FFFFFF")
 txt(c,48,29,"RC1 MIT  •  1 janvier 2027  •  Cas synthétiques / achats privés",9,col=muted)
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
g=build("Guide_installation_et_utilisation_Achats.pdf","Guide des compétences achats et approvisionnement")
header(g,1,3,"Achats et approvisionnement","Cinq décisions, cinq compétences autonomes")
y=H-146
items=[
("AC-01","Analyse des dépenses","Réconcilier factures, avoirs, couverture contractuelle et concentration."),
("AC-02","Comparaison des offres et TCO","Comparer coût complet, qualification, capacité et exigences."),
("AC-03","Négociation et économies","Séparer prix, volume, coût de transition et comparaison à l'offre initiale."),
("AC-04","Performance et risque fournisseurs","Suivre OTIF, rejets, qualification et continuité sans score opaque."),
("AC-05","Planification des approvisionnements","Projeter stock, seuil de sécurité, délai et quantité sous contraintes.")]
for code,name,desc in items:
 color(g,light);g.roundRect(48,y-70,W-96,72,7,fill=1,stroke=0)
 txt(g,60,y-18,code,10,"Helvetica-Bold",teal);txt(g,112,y-18,name,13,"Helvetica-Bold")
 para(g,60,y-36,desc,W-120,10,14);y-=82
block(g,y-5,"Validation technique","49 tests de calcul distincts, cinq exemples CLI et contrôles des archives. Benchmark skills.sh et référentiels CIPS, Oracle et ASCM documenté. Aucun connecteur ERP requis.")
g.showPage()
header(g,2,3,"Installer et démarrer","Un ZIP individuel = une compétence")
y=H-145
for a,b in [
 ("Télécharger","Décompresser uniquement le pack complet pour obtenir les cinq archives individuelles."),
 ("Claude","Dans un espace autorisant les skills, importer le ZIP individuel. Vérifier l'autorisation d'exécution de code."),
 ("ChatGPT","Dans un espace disposant de Skills, utiliser l'import prévu. Vérifier l'analyse de sécurité et les autorisations."),
 ("Sans import natif","Extraire le ZIP puis joindre le SKILL.md, les références utiles et les données autorisées. Demander explicitement de suivre le workflow. Ce n'est pas une installation native."),
 ("Contrôler le premier résultat","Rejouer les exemples fictifs, demander sources, hypothèses, calculs et décisions. Ne pas transmettre de données nominatives ni d'offres confidentielles non autorisées.")
]:y=block(g,y,a,b)
txt(g,48,y,"Documentation officielle",12,"Helvetica-Bold",teal);y-=20
for label,url in [("Claude : utiliser les skills","https://support.claude.com/en/articles/12512180-use-skills-in-claude"),("ChatGPT : utiliser les skills","https://help.openai.com/en/articles/20001066-skills-in-chatgpt")]:
 txt(g,48,y,label,11,col=teal);g.linkURL(url,(48,y-3,350,y+13),relative=0);y-=19
g.showPage()
header(g,3,3,"Mesurer la valeur","Ne pas confondre résultats fictifs et performance réelle")
y=H-145
for a,b in [
 ("Comparer à la méthode habituelle","Geler les mêmes données et résultats de référence. Alterner l'ordre de passage. Mesurer minutes actives, écarts arithmétiques, décisions validées et erreurs critiques."),
 ("Contrôler les erreurs critiques","Vérifier couverture contractuelle inconnue, coût manquant, capacité, qualification, économies non cumulables et stock avant délai. Aucune commande, paiement ou sélection automatique."),
 ("Tester les cinq cas","Dépenses, consultation/TCO, économies, QBR/continuité et stock. Tester également une facture non réconciliée, une offre non conforme et une rupture avant arrivée possible."),
 ("Benchmark documenté","Les inspirations ont été recherchées sur skills.sh, puis rapprochées des références métier. Aucun code tiers copié ni installé. Popularité et audits automatiques ne prouvent pas la qualité."),
 ("Limites","Préversion technique, pas de test natif d'installation ni validation achats ou juridique indépendante. Hors marchés publics et secteurs réglementés. Aucun gain réel démontré.")
]:y=block(g,y,a,b)
txt(g,48,y,"Catalogue, cas, protocole et sources",12,"Helvetica-Bold",teal);y-=20
txt(g,48,y,"github.com/evoliainfo/agent-skills-fr",11,col=teal)
g.linkURL("https://github.com/evoliainfo/agent-skills-fr/tree/main/achats",(48,y-3,390,y+13),relative=0)
g.showPage();g.save()

c=build("Cas_pratique_Comite_Achats.pdf","Comité achats fictif")
header(c,1,3,"Où agir sur les dépenses ?","AC-01 • Factures nettes HT / AC-02 • Consultation")
y=H-142
for i,(v,l,col) in enumerate([("1 M€","Dépenses nettes",teal),("65 %","Sous contrat",navy),("15 %","Statut inconnu",gold)]):metric(c,48+i*170,y,159,v,l,col)
y-=92
txt(c,48,y,"Couverture contractuelle (k€)",14,"Helvetica-Bold",teal);y-=20
x=48
for val,col,lab in [(650,teal,"650 sous contrat"),(200,red,"200 hors"),(150,gold,"150 inconnus")]:
 w=499*val/1000;color(c,col);c.rect(x,y-24,w,24,fill=1,stroke=0);txt(c,x+6,y-16,lab,9,"Helvetica-Bold","#FFFFFF");x+=w
y-=47
y=block(c,y,"Dépenses réconciliées : 1,01 M€ de factures - 10 k€ d'avoirs","Vérifier 150 k€ avant de qualifier le hors contrat. F1 représente 550 k€ (55 %) toutes catégories ; ce n'est pas une preuve de défaut.")
txt(c,48,y,"Offres sur 1 000 unités | horizon 1 an | taux 0 %",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Offre","Achat","Autres coûts","TCO","Admissible"],[["A","90 k€","25 k€","115 k€","Oui"],["B","96 k€","8 k€","104 k€","Oui"],["C","70 k€","1 k€","71 k€","Non"]],[78,100,115,100,106])
y=block(c,y,"B : 11 k€ de coût complet en moins","B coûte 6 k€ de plus à l'achat ; les coûts qualité et logistique compensent. C est non conforme : l'écarter. Vérifier hypothèses et capacité avant une décision.")
c.showPage()
header(c,2,3,"Négocier sans surévaluer","AC-03 • Économies / AC-04 • Revue fournisseur")
y=H-145
txt(c,48,y,"Dépense de référence 120 k€ → dépense actuelle 94 k€",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Élément du pont","Effet"],[["Volume : 1 200 → 1 000 unités","-20 k€"],["Prix : 100 → 94 €","-6 k€"],["Transition spécifique","+0,8 k€"],["Variation totale","-25,2 k€"]],[340,159])
metric(c,48,y,238,"5,2 k€","Économie nette prix à volume réel")
metric(c,299,y,248,"16 k€","Écart à offre initiale (non cumulable)",gold)
y-=90
y=para(c,48,y,"L'économie nette est réalisée uniquement si finance vérifie et valide la référence et les coûts. Ne pas présenter -25,2 k€ comme un gain de négociation.")-20
txt(c,48,y,"Performance et continuité",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Fournisseur","OTIF","Rejets","Continuité"],[["F1 (critique)","88 %","3 %","Alternative non démontrée"],["F2","97,5 %","1 %","Alternative prête"],["F3 (critique)","Inconnu","Inconnu","Non démontrée"]],[135,80,80,204])
y=para(c,48,y,"F1 : cible OTIF 95 %, rejets max 2 %, 55 % des dépenses. Prioriser qualité et continuité. F3 : qualification et données inconnues ; demander les preuves, pas un score nul.")-10
c.showPage()
header(c,3,3,"Prévenir une rupture","AC-05 • Projection journalière, article indépendant")
y=H-145
txt(c,48,y,"90 unités en stock | 30/jour | sécurité 30 unités",14,"Helvetica-Bold",teal);y-=25
# Labelled comparison of two projections.
left=92;top=y-12;bottom=top-240;step=67
zero=top-150;scale=1.35
c.setStrokeColor(HexColor("#A8B7BC"));c.line(left-15,zero,left+6*step+12,zero)
for tick in [-60,-30,0,30,60,90,120]:
 py=zero+tick*scale
 if bottom<=py<=top+12:
  txt(c,50,py-3,str(tick),9,col=muted)
def series(vals,col):
 c.setStrokeColor(HexColor(col));c.setLineWidth(2)
 for i in range(len(vals)-1):c.line(left+i*step,zero+vals[i]*scale,left+(i+1)*step,zero+vals[i+1]*scale)
 color(c,col)
 for i,v in enumerate(vals):c.circle(left+i*step,zero+v*scale,3.8,stroke=0,fill=1)
 for i,v in enumerate(vals):
  if i>2 or col==red:txt(c,left+i*step-9,zero+v*scale+8,str(v),9,"Helvetica-Bold",col)
c.setDash(4,3);c.setStrokeColor(HexColor(gold));c.line(left-15,zero+30*scale,left+6*step+12,zero+30*scale);c.setDash()
txt(c,left+6*step-37,zero+30*scale-13,"Sécurité 30",9,col=gold)
series([60,30,0,-30,-60,10,-20],red);series([60,30,0,70,40,110,80],teal)
for i in range(7):txt(c,left+i*step-5,bottom-18,"J"+str(i+1),10,col=muted)
txt(c,48,bottom-42,"Sans nouvelle réception",10,"Helvetica-Bold",red);txt(c,275,bottom-42,"Avec 100 reçues J4",10,"Helvetica-Bold",teal)
y=bottom-70
metric(c,48,y,238,"100 unités","Besoin 90 ; arrondi au multiple 20")
metric(c,299,y,248,"1 200 €","Coût indicatif (12 €/unité)")
y-=85
y=para(c,48,y,"100 unités déjà confirmées J6, 50 J3 non confirmées exclues. La réserve est entamée J3, même avec la nouvelle commande J4. Avec stock initial 60, rupture J3 avant délai : rechercher une solution plus rapide.")-13
para(c,48,y,"Cas synthétiques indépendants : aucun gain garanti. Vérifier conformité, capacité de stockage, budget et délais avant tout engagement.",size=10,col=muted)
c.showPage();c.save()
