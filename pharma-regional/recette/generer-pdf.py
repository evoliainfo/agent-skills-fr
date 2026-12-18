"""Génération de deux livrables PDF reproductibles, reportlab requis."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
D=Path(__file__).resolve().parents[2]/"distribution_DR_PHARMA_RC1_MIT"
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
 txt(c,48,H-34,"AGENT SKILLS FR  /  COLLECTION 04",10,"Helvetica-Bold","#A6E4DB")
 txt(c,48,H-69,title,24,"Helvetica-Bold","#FFFFFF")
 txt(c,48,H-93,sub,11,col="#FFFFFF")
 txt(c,48,29,"RC1 MIT  •  18 décembre 2026  •  Cas synthétiques / France",9,col=muted)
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
g=build("Guide_installation_et_utilisation_Direction_regionale.pdf","Guide des compétences de direction régionale")
header(g,1,3,"Direction régionale pharma","Cinq décisions de gestion, cinq compétences autonomes")
y=H-146
for code,name,desc in [
 ("DR-01","Diagnostic régional","Comprendre l’écart, les contributions au déficit et le pont prix-volume-mix."),
 ("DR-02","Allocation de capacité","Répartir des renforts limités en respectant minima de service et plafonds."),
 ("DR-03","Coaching terrain","Accompagner, entraîner et observer un progrès concret, sans notation automatisée."),
 ("DR-04","Prévision régionale","Construire trois scénarios, tester un choc et comparer les erreurs à une référence."),
 ("DR-05","Plan d’action et investissement","Arbitrer des initiatives autorisées sous budget, seuil de risque et protocole pilote.")
]:
 color(g,light);g.roundRect(48,y-70,W-96,72,7,fill=1,stroke=0)
 txt(g,60,y-18,code,10,"Helvetica-Bold",teal);txt(g,112,y-18,name,13,"Helvetica-Bold")
 para(g,60,y-36,desc,W-120,10,14);y-=82
y=block(g,y-5,"Un pack conçu pour être éprouvé","80 tests distincts, 160 instances internes de comparaison exhaustive, huit exemples CLI et deux passes synthétiques. Pas de validation native ni juridique indépendante. Consultez le cas pratique et le protocole de mesure avant usage réel.")
g.showPage()
header(g,2,3,"Installer les skills","Un ZIP individuel = une compétence")
y=H-145
for a,b in [
 ("1. Télécharger","Ouvrir la release GitHub. Décompresser uniquement le pack complet pour obtenir les cinq archives individuelles."),
 ("2. Claude","Activer l’exécution de code si nécessaire. Dans Customize > Skills, ouvrir l’ajout de skill et choisir l’import. Charger un ZIP individuel, puis activer."),
 ("3. ChatGPT","Si Skills est disponible dans votre espace, ouvrir son répertoire, choisir Ajouter et importer depuis l’ordinateur. Attendre l’analyse de sécurité. Vérifier contenu, autorisations de l’espace et disponibilité."),
 ("4. Sans import natif","Extraire le ZIP, joindre SKILL.md et les références utiles dans la conversation. Demander explicitement de suivre le workflow. Cette alternative ne constitue pas une installation native."),
 ("5. Vérifier l’utilisation","Utiliser un cas fictif du dossier assets, demander les sources et hypothèses, vérifier le calculateur et le format de sortie. Tester ensuite le déclenchement avec des demandes réalistes.")
]:y=block(g,y,a,b)
txt(g,48,y,"Aide officielle",12,"Helvetica-Bold",teal);y-=20
for label,url in [("Claude : utiliser les skills","https://support.claude.com/en/articles/12512180-use-skills-in-claude"),("ChatGPT : utiliser les skills","https://help.openai.com/en/articles/20001066-skills-in-chatgpt")]:
 txt(g,48,y,label,11,col=teal);g.linkURL(url,(48,y-3,360,y+12),relative=0);y-=18
g.showPage()
header(g,3,3,"Mesurer la valeur","Le résultat doit aider le manager à décider, pas le remplacer")
y=H-146
for a,b in [
 ("Comparer à la méthode actuelle","Geler les mêmes jeux de données autorisées et des réponses de référence. Alterner méthode habituelle et skill. Mesurer temps actif, justesse, qualité des hypothèses et décision exploitable."),
 ("Vérifier les erreurs critiques","Aucune invention de donnée ou de part de marché. Aucun résultat sur contraintes impossibles. Ni promotion non autorisée, ni donnée patient, ni notation individuelle."),
 ("Rejouer les cas de terrain","Utiliser les exemples du pack et le document Cas pratique. Tester ce qui change si la capacité baisse, une facture est retardée ou le budget devient insuffisant."),
 ("Faire valider le cadre","Identifier catégorie produit et mission exacte du manager. Un accompagnant sans mission promotionnelle ne délivre pas d’information promotionnelle sur un médicament. Toute vigilance suit immédiatement le canal habilité."),
 ("Limiter les conclusions","Les sorties sont des aides à la décision ; pas de CRM, de panel, d’affectation, de dépense ou de décision RH automatisée. Les résultats hypothétiques ne démontrent ni gain réel ni causalité.")
]:y=block(g,y,a,b)
txt(g,48,y,"Source, cas et protocole de pilote",12,"Helvetica-Bold",teal);y-=20
txt(g,48,y,"github.com/evoliainfo/agent-skills-fr",11,col=teal)
g.linkURL("https://github.com/evoliainfo/agent-skills-fr/tree/main/pharma-regional",(48,y-3,390,y+13),relative=0)
g.showPage();g.save()

c=build("Cas_pratique_Business_Review_Direction_regionale.pdf","Business review fictive - Direction régionale pharma")
header(c,1,3,"D'où vient l'écart régional ?","DR-01 • Cycle clos ; objectif de même période")
y=H-142
for i,(v,l,col) in enumerate([("850 k€","CA net réalisé",teal),("900 k€","Objectif de période",navy),("-50 k€","Écart net",red)]):metric(c,48+i*170,y,159,v,l,col)
y-=92
txt(c,48,y,"Déficit brut : 55 k€  |  Excédents : 5 k€  |  Atteinte : 94,44 %",12,"Helvetica-Bold")
y-=26
# Direct bar comparison with common zero at x 350.
txt(c,48,y,"Écarts à l’objectif par territoire (k€)",14,"Helvetica-Bold",teal);y-=26
zero=375;scale=6.7
c.setStrokeColor(HexColor("#A8B7BC"));c.line(zero,y+8,zero,y-105)
for lab,val,share in [("Nord",-30,"54,55 %"),("Sud",-20,"36,36 %"),("Est",5,"0 %"),("Ouest",-5,"9,09 %")]:
 txt(c,48,y-4,lab,11,"Helvetica-Bold")
 color(c,red if val<0 else teal);c.rect(min(zero,zero+scale*val),y-8,abs(scale*val),16,fill=1,stroke=0)
 txt(c,zero+scale*val-37 if val<0 else zero+scale*val+5,y-4,f"{val:+d}",10,"Helvetica-Bold")
 txt(c,470,y-4,share,10,col=muted);y-=31
txt(c,454,y+3,"Part déficit brut",9,col=muted);y-=20
y=block(c,y,"Décision","Nord et Sud concentrent 90,91 % du déficit brut. Vérifier disponibilité, retours, périmètre et facturation avant de cibler une action. Aucun lien de responsabilité individuelle. Part de marché inconnue faute de panel.")
y=block(c,y,"Pont produit indépendant : réconcilier plutôt que deviner","CA 30 k€ → 24,6 k€ : volume -3 k€, mix -3 k€, prix +0,6 k€, résidu 0. Ce mini-cas ne couvre pas le même périmètre que la région.")
c.showPage()
header(c,2,3,"Capacité et risque de fin de cycle","DR-02 • Renforts / DR-04 • Prévisions, cas distincts")
y=H-145
txt(c,48,y,"Déficit de service : 51 → 27 blocs de 60 min nettes",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Variante","Nord","Sud","Est","Ouest","Reste"],[
 ["Poids validés",10,12,0,2,"27 blocs"],["Poids neutres",13,9,0,2,"27 blocs"],["Pool 17","—","—","—","—","Min. impossibles"]],[132,62,60,60,60,125])
y=para(c,48,y,"Avec 17 blocs, il en manque 1 pour satisfaire les minima. Demander ce renfort ou revoir le périmètre admissible avec les responsables, sans réduire une obligation.")-16
txt(c,48,y,"Prévision d’une autre période : cible 900 k€",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Scénario","Atterrissage","Écart cible"],[["Prudent","860 k€","-40 k€"],["Central","883 k€","-17 k€"],["Haut","911 k€","+11 k€"],["Stress central : -8 k€","875 k€","-25 k€"]],[210,140,149])
y=para(c,48,y,"Le retard affecte le central uniquement ; les bornes initiales restent inchangées. Ne pas confondre atterrissage et réalisé.")-20
metric(c,48,y,159,"5,67 %","WAPE prévision")
metric(c,218,y,159,"21,67 %","WAPE baseline",navy)
metric(c,388,y,159,"+4,33 %","Biais de prévision",gold)
y-=88
para(c,48,y,"Résultats sur 3 snapshots de 30 jours, descriptifs. Le biais positif signale une surestimation ; l’écart à la baseline ne garantit pas une performance future.")
c.showPage()
header(c,3,3,"Choisir et apprendre","DR-03 • Coaching terrain / DR-05 • Arbitrage d'investissement")
y=H-145
txt(c,48,y,"Budget 20 k€  |  Réserve obligatoire 4 k€",14,"Helvetica-Bold",teal);y-=20
y=table(c,y,["Plan","Coût","Prudent net","Central net","Libre"],[
 ["Central", "16 k€","+0,5 k€","+17,5 k€","0 €"],["Plus prudent","10 k€","+1,5 k€","+11,5 k€","6 k€"]],[118,90,97,97,97])
y=para(c,48,y,"Le plan prudent préserve 6 k€ et améliore le résultat bas conditionnel de 1 k€, en renonçant à 6 k€ de résultat central hypothétique. Réserve obligatoire hors coût des initiatives ; aucun bénéfice garanti.")-17
y=block(c,y,"Pilote : +9 points descriptifs","Disponibilité fictive 70 → 84 contre 72 → 77 dans un groupe de comparaison. Différence des évolutions : +9 points. Vérifier comparabilité, tendances, facteurs concurrents et incertitude avant attribution.")
y=block(c,y,"Coaching : un comportement à développer","Sur une négociation cosmétique fictive, questionner le stock et le délai, reformuler le besoin, puis confirmer avant l’offre conditionnelle. Deux simulations ; observation sous deux semaines. Aucun score ni jugement individuel.")
y=block(c,y,"Décision au prochain point","Confirmer les causes documentées, valider les moyens, réviser le stress forecast, décider du plan autorisé et du protocole de mesure. Le manager reste responsable ; vigilance et qualité ne sont jamais arbitrées sur la rentabilité.")
para(c,48,y,"Exemples distincts et synthétiques. Les chiffres illustrent les calculateurs, ils ne sont ni des résultats d’entreprise ni des gains promis.",col=muted,size=10)
c.showPage();c.save()
