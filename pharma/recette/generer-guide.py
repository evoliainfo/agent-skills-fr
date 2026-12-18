"""Génère le guide de la collection. Dépendance de construction: reportlab."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import sys
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path("distribution_PHARMA_RC1_MIT/Guide_installation_et_utilisation_Pharma.pdf")
out.parent.mkdir(parents=True,exist_ok=True)
c=canvas.Canvas(str(out),pagesize=A4,invariant=1)
c.setTitle("Agent Skills FR - Guide Délégués pharmaceutiques RC1")
W,H=A4
navy="#162D37"; teal="#087D78"; ink="#213640"; muted="#52666D"; light="#E8F2F1"
def col(v): c.setFillColor(HexColor(v))
def txt(x,y,t,size=11,font="Helvetica",color=ink):
    col(color);c.setFont(font,size);c.drawString(x,y,t)
def para(x,y,t,width=499,size=11,leading=16,color=ink):
    for line in simpleSplit(t,"Helvetica",size,width):
        txt(x,y,line,size,color=color);y-=leading
    return y
def head(n,title,sub):
    col(navy);c.rect(0,H-116,W,116,fill=1,stroke=0)
    txt(48,H-36,"AGENT SKILLS FR  /  COLLECTION 03",10,"Helvetica-Bold","#A6E4DB")
    txt(48,H-72,title,24,"Helvetica-Bold","#FFFFFF")
    txt(48,H-96,sub,11,color="#FFFFFF")
    txt(48,30,"RC1 MIT  •  18 décembre 2026  •  France, officine",9,color=muted)
    txt(W-70,30,f"{n} / 3",9,color=muted)
def block(y,title,body):
    txt(48,y,title,14,"Helvetica-Bold",teal)
    return para(48,y-21,body)-15
def card(y,code,name,body):
    col(light);c.roundRect(48,y-76,W-96,78,8,fill=1,stroke=0)
    txt(62,y-19,code,10,"Helvetica-Bold",teal)
    txt(118,y-19,name,13,"Helvetica-Bold")
    para(62,y-38,body,W-124,10,14)
    return y-90
head(1,"Délégués pharmaceutiques","Cinq compétences autonomes pour le terrain officinal")
y=H-146
for a in [
 ("DP-01","Préparation de visite","Préparer un rendez-vous, simuler des objections commerciales et calculer les remises immédiates attestées."),
 ("DP-02","Gestion des tournées","Vérifier créneaux, trajet et retour ; optimiser jusqu’à huit occupations sur matrice de temps statique fournie."),
 ("DP-03","Analyse de secteur","Distinguer contribution au portefeuille, croissance, couverture et potentiel étayé, sans inventer de part de marché."),
 ("DP-04","Sell-in / sell-out","Rapprocher les stocks et les flux, calculer une couverture et un besoin théorique conditionnel."),
 ("DP-05","Reporting commercial","Synthétiser CA, objectifs, visites, couverture et prévisions conditionnelles sans confondre factures et commandes.")
]: y=card(y,*a)
y=block(y-7,"Une préversion pour évaluation","76 cas Python distincts, 208 exécutions sur copies autonomes, 6 exemples et 2 passes terrain synthétiques. Tests natifs et revue juridique indépendante non réalisés.")
c.showPage()
head(2,"Installer une compétence","Le pack complet contient les cinq ZIP individuels.")
y=H-148
y=block(y,"1. Télécharger","Ouvrir la release GitHub. Choisir un ZIP individuel, ou décompresser le pack complet et conserver les cinq ZIP individuels intacts.")
y=block(y,"2. Claude","Activer l’exécution de code si nécessaire. Dans Customize > Skills, choisir +, puis la création d’un skill et l’option d’import. Sélectionner le ZIP individuel et activer le skill. L’interface dépend du compte.")
y=block(y,"3. ChatGPT","Si Skills est disponible dans votre compte, ouvrir le répertoire Skills, choisir Ajouter puis importer depuis votre ordinateur. Laisser l’analyse de sécurité se terminer. Vérifier le contenu et les règles de votre espace.")
y=block(y,"4. Alternative sans import natif","Extraire le ZIP localement. Joindre SKILL.md puis les références et fichiers utiles dans une conversation. Demander explicitement de suivre le workflow. Cette méthode ne constitue pas une installation native.")
y=block(y,"5. Vérifier le déclenchement","Essayer d’abord une demande fictive adaptée à la compétence. Contrôler que les références pertinentes ont été lues, que le résultat est cohérent et que les scripts sont exécutés ou que leur indisponibilité est annoncée.")
txt(48,y,"Aide officielle — liens cliquables",12,"Helvetica-Bold",teal);y-=18
for label,url in [("Claude : utiliser les skills","https://support.claude.com/en/articles/12512180-use-skills-in-claude"),("ChatGPT : utiliser les skills","https://help.openai.com/en/articles/20001066-skills-in-chatgpt")]:
    txt(48,y,label,11,color=teal);c.linkURL(url,(48,y-3,360,y+12),relative=0);y-=18
c.showPage()
head(3,"Utiliser avec discernement","Exemples de demandes et garde-fous")
y=H-146
for title,body in [
 ("Préparer une visite","« Prépare mon rendez-vous sur la base de ces conditions commerciales autorisées. Calcule le montant HT, puis liste les questions à poser. »"),
 ("Planifier une tournée","« Voici mes rendez-vous confirmés, mes créneaux, la pause, les temps de trajet attestés et une marge de retour : construis une journée réalisable. »"),
 ("Analyser les résultats","« Compare les périodes, explique mes écarts, vérifie le stock et propose des actions mesurables sans extrapoler les données manquantes. »"),
 ("Avant chaque utilisation","Identifier catégorie produit, canal, autorisations et supports. S’abstenir de toute promotion si le statut est inconnu. Aucune donnée patient, aucune allégation inventée, aucun avantage personnel. Signaler immédiatement la vigilance via le canal habilité."),
 ("Limites","Pas de CRM, panel, cartographie en direct ou commande connectée. Le solveur ne vérifie pas les règles de travail. Les scripts calculent sur des entrées attestées ; le pharmacien et les responsables habilités gardent la décision.")
]: y=block(y,title,body)
txt(48,y,"Documentation et code source",12,"Helvetica-Bold",teal);y-=19
txt(48,y,"github.com/evoliainfo/agent-skills-fr",11,color=teal)
c.linkURL("https://github.com/evoliainfo/agent-skills-fr/tree/main/pharma",(48,y-3,400,y+13),relative=0)
c.showPage();c.save()
