"""Génération de deux livrables PDF reproductibles, reportlab requis."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
D=Path(__file__).resolve().parents[2]/"distribution_COMMERCIAL_RC1_MIT"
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
 txt(c,48,H-34,"AGENT SKILLS FR  /  COLLECTION 05",10,"Helvetica-Bold","#A6E4DB")
 txt(c,48,H-69,title,24,"Helvetica-Bold","#FFFFFF")
 txt(c,48,H-93,sub,11,col="#FFFFFF")
 txt(c,48,29,"RC1 MIT  •  1 janvier 2027  •  Cas synthétiques B2B",9,col=muted)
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
g=build("Guide_installation_et_utilisation_Direction_commerciale.pdf","Guide des compétences de direction commerciale")
header(g,1,3,"Direction commerciale","Cinq décisions, cinq compétences autonomes")
y=H-146
items=[
("DC-01","Diagnostic commercial","Réconcilier écarts, croissance et marge directe par segment."),
("DC-02","Pipeline commercial","Séparer le portefeuille nominal, crédible et pondéré."),
("DC-03","Prévision commerciale","Scénarios conditionnels, retard isolé et backtest à horizon constant."),
("DC-04","Négociation et offres","Calculer contribution, prix plancher et volume compensateur."),
("DC-05","Développement commercial","Choisir un portefeuille d'initiatives sous budget, temps et risque.")]
for code,name,desc in items:
 color(g,light);g.roundRect(48,y-70,W-96,72,7,fill=1,stroke=0)
 txt(g,60,y-18,code,10,"Helvetica-Bold",teal);txt(g,112,y-18,name,13,"Helvetica-Bold")
 para(g,60,y-36,desc,W-120,10,14);y-=82
block(g,y-5,"Validation technique","49 tests de calcul distincts, six exemples CLI, contrôles des archives. Benchmark skills.sh et référentiels métier documenté. Aucun modèle, connecteur CRM ou script tiers requis pour les calculs.")
g.showPage()
header(g,2,3,"Installer et démarrer","Un ZIP individuel = une compétence")
y=H-145
for a,b in [
 ("Télécharger","Décompresser uniquement le pack complet pour obtenir les cinq archives individuelles."),
 ("Claude","Dans l'espace autorisant les skills, importer le ZIP individuel et vérifier l'autorisation d'exécution de code."),
 ("ChatGPT","Dans un espace disposant de Skills, utiliser l'import prévu et vérifier le résultat de l'analyse de sécurité et les autorisations."),
 ("Sans import natif","Extraire le ZIP puis joindre le SKILL.md, les références utiles et le fichier de données autorisé. Demander explicitement de suivre le workflow. Ce n'est pas une installation native."),
 ("Contrôler le premier résultat","Rejouer les exemples fictifs, demander les hypothèses, les calculs et les décisions. Ne transmettre aucune donnée nominative ou confidentielle non autorisée.")
]:y=block(g,y,a,b)
txt(g,48,y,"Documentation officielle",12,"Helvetica-Bold",teal);y-=20
for label,url in [("Claude : utiliser les skills","https://support.claude.com/en/articles/12512180-use-skills-in-claude"),("ChatGPT : utiliser les skills","https://help.openai.com/en/articles/20001066-skills-in-chatgpt")]:
 txt(g,48,y,label,11,col=teal);g.linkURL(url,(48,y-3,350,y+13),relative=0);y-=19
g.showPage()
header(g,3,3,"Mesurer la valeur","Ne pas confondre résultats fictifs et performance réelle")
y=H-145
for a,b in [
 ("Comparer à la méthode habituelle","Geler les mêmes données agrégées et résultats de référence. Alterner l'ordre de passage. Mesurer minutes actives, écarts arithmétiques, décisions validées et erreurs critiques."),
 ("Vérifier la qualité métier","Vérifier périmètre, CA net vs commandes, données sources, cohérence des conversions et coûts, seuil de marge, budget et capacité. Ne jamais inventer un taux ni prendre de décision automatique."),
 ("Tester les cinq cas","Business review, pipeline, forecast, négociation et développement. Tester également une date dépassée, un historique manquant, un prix sous plancher ou une réserve impossible."),
 ("Benchmark documenté","Les inspirations ont été recherchées sur skills.sh, puis rapprochées des références métier. Aucun code tiers copié ni installé. Popularité et audits automatiques ne prouvent pas la qualité."),
 ("Limites","Préversion technique, pas de test natif d'installation ni validation commerciale ou juridique indépendante. Une amélioration réelle de temps, de précision ou de marge reste à démontrer.")
]:y=block(g,y,a,b)
txt(g,48,y,"Catalogue, cas, protocole et sources",12,"Helvetica-Bold",teal);y-=20
txt(g,48,y,"github.com/evoliainfo/agent-skills-fr",11,col=teal)
g.linkURL("https://github.com/evoliainfo/agent-skills-fr/tree/main/commercial",(48,y-3,390,y+13),relative=0)
g.showPage();g.save()

c=build("Cas_pratique_Business_Review_Direction_commerciale.pdf","Business review fictive - Direction commerciale")
header(c,1,3,"Comprendre la performance","DC-01 • CA net HT, mois clos")
y=H-142
for i,(v,l,col) in enumerate([("800 k€","CA net réalisé",teal),("850 k€","Objectif",navy),("-50 k€","Écart net",red)]):metric(c,48+i*170,y,159,v,l,col)
y-=92
txt(c,48,y,"Déficits bruts 80 k€ | Excédents 30 k€ | Atteinte 94,12 %",12,"Helvetica-Bold");y-=31
txt(c,48,y,"Écarts à l'objectif (k€)",14,"Helvetica-Bold",teal);y-=25
zero=375;scale=4
c.setStrokeColor(HexColor("#A8B7BC"));c.line(zero,y+9,zero,y-83)
for lab,val in [("Services",-30),("Licences",30),("Intégration",-50)]:
 txt(c,48,y-4,lab,11,"Helvetica-Bold")
 color(c,red if val<0 else teal);c.rect(min(zero,zero+scale*val),y-8,abs(scale*val),16,fill=1,stroke=0)
 txt(c,zero+scale*val-30 if val<0 else zero+scale*val+6,y-4,f"{val:+d}",10,"Helvetica-Bold")
 y-=31
y-=16
y=block(c,y,"Marge directe : 344 k€ contre 338 k€","Le CA progresse de 2,56 % par rapport à la référence (780 k€), tandis que le taux de marge directe passe de 43,33 % à 43 %. Examiner prix, volumes, mix, avoirs et coûts de service avant d'attribuer une cause.")
block(c,y,"Décision","Le déficit principal concerne l'intégration et les services. Réconcilier les données par segment et vérifier les causes avant action. Ne pas confondre marge directe, EBITDA et responsabilité individuelle.")
c.showPage()
header(c,2,3,"Le pipeline suffit-il ?","DC-02 et DC-03 • Commandes HT, trimestre futur")
y=H-145
txt(c,48,y,"Reste à faire : 600 k€ (900 k€ cible, 300 k€ acquis)",14,"Helvetica-Bold",teal);y-=25
for lab,val in [("Nominal",1090),("Crédible",650),("Pondéré crédible",320)]:
 txt(c,48,y-4,lab,10,"Helvetica-Bold")
 color(c,teal if val==320 else navy);c.rect(180,y-8,val*.29,16,fill=1,stroke=0)
 txt(c,180+val*.29+5,y-4,f"{val:,} k€".replace(","," "),10);y-=31
y-=12
y=para(c,48,y,"Gap après pondération : 280 k€. C (440 k€) inactif/sans action ; D (400 k€) hors période. Les taux historiques exigent des cohortes comparables.")-15
txt(c,48,y,"Prévision conditionnelle",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Scénario","Commandes","Écart cible"],[["Bas","490 k€","-410 k€"],["Central","664 k€","-236 k€"],["Haut","838 k€","-62 k€"],["Retard B (central)","484 k€","-416 k€"]],[210,140,149])
y=para(c,48,y,"Le central suppose 44 k€ de réactivation conditionnelle de C, non crédible aujourd'hui. Sans preuve, central 620 k€. Aucun scénario n'atteint la cible.")-20
metric(c,48,y,159,"11,67 %","WAPE historique");metric(c,218,y,159,"20 %","WAPE référence",navy);metric(c,388,y,159,"-5 %","Biais historique",gold)
y-=81
para(c,48,y,"Backtest indépendant sur 3 périodes à 30 jours. Descriptif uniquement ; aucun intervalle de confiance ni gain en production démontré.")
c.showPage()
header(c,3,3,"Négocier et investir","DC-04 • Offre indépendante / DC-05 • Portefeuille")
y=H-145
txt(c,48,y,"Offre de 100 unités à 1 000 € catalogue",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Prix net","Contribution","Taux","Objectif"],[["1 000 €","33 000 €","33 %","25 %"],["850 €","18 300 €","21,53 %","25 %"]],[130,140,110,119])
y=block(c,y,"Plancher : 890,42 € HT","Remise maximale conservatrice 10,958 %. Pour retrouver la contribution catalogue à 850 €, il faudrait 164 unités avec coûts constants. Valider demande, capacité et contrepartie ; ne pas approuver automatiquement.")
txt(c,48,y,"Budget 20 k€ | Réserve 4 k€ | Capacité 100 h",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Plan","Coût","Heures","Net bas","Net central"],[["B+C","12 k€","70 h","1 k€","24 k€"],["C seul","5 k€","30 h","2 k€","14 k€"]],[100,100,90,100,109])
y=para(c,48,y,"Avec un seuil prudent relevé à 2 k€, le plan C seul devient préféré : -10 k€ central conditionnel, +1 k€ prudent et 40 h libérées. Une initiative non autorisée est exclue ; les plans ne garantissent pas la vente.")-20
block(c,y,"Prochaine revue","Confirmer coûts, qualification et hypothèses avec les fonctions finance et commerciale. Décider d'un pilote avec critères d'arrêt et date de revue. Les cinq cas sont synthétiques ; ne pas additionner CA, commandes et contributions.")
c.showPage();c.save()
