import sys, random, pathlib; sys.path.insert(0,"/home/claude/pp")
import build
from build import write_docx, L
O=pathlib.Path("/home/claude/pp/Exos_vocab")
SUB="Exercices de vocabulaire – Tutorat d'anglais – Present perfect (B1)"
def hdr(t): return f"# {t}\n\n*{SUB}*\n\nNom : ______________________  Date : ____________  Score : ____ / ___\n\n"
# gap texts: (title, instr, bank-note, text with {n}, answers list [(word, why)])
G=[
("Exercice V1 : texte à trous – verbes irréguliers (Annexe A)","Complétez chaque blanc avec le **participe passé** du verbe entre parenthèses, attention : un des blancs est au **prétérit** (cherchez-le). Dites aussi si chaque verbe est régulier ou irrégulier.",
"**Email from the HR department**\n\nDear all, this year we have {1} (hire) fourteen new employees and we have {2} (build) a new training room. Several colleagues have {3} (take) part in the first sessions, and the feedback has been {4} (be) very positive. Unfortunately, some staff have not {5} (write) their evaluation forms yet, and two managers have {6} (forget) to send their reports. Last month, the company also {7} (lose) its largest client, but we have already {8} (find) two replacements. Please tell me if you have {9} (choose) your course. The deadline has {10} (begin) to approach.",
None,[("hired","verbe régulier : hire + d"),("built","build – built – built"),("taken","take – took – taken"),("been","be – was – been"),("written","write – wrote – written"),("forgotten","forget – forgot – forgotten"),("lost","prétérit (last month) : lose – lost ; même forme que le participe passé"),("found","find – found – found"),("chosen","choose – chose – chosen"),("begun","begin – began – begun")]),
("Exercice V2 : texte à trous – vocabulaire de l'entreprise (Annexe C)","Complétez le texte avec les mots de la banque (chaque mot est utilisé une fois). Mettez les verbes au participe passé si nécessaire.",
"**Banque de mots :** invoice · shipment · supplier · refund · deadline · budget · hire · cancel · postpone · complaint (mettez au pluriel ou au participe passé si besoin)\n\n**Memo: Purchasing department**\n\nOur main {1} has raised its prices twice this year, so the {2} for next quarter has not been approved yet. The latest {3} arrived two weeks late, and we have received three {4} from customers. We have already {5} the meeting with the supplier. We have also {6} the order of one customer, who asked for a {7}, because the {8} had been paid twice. To meet the {9} for the annual report, we have decided to {10} two assistants.",
None,[("supplier","fournisseur : sujet de has raised its prices"),("budget","le budget a été approuvé"),("shipment","la livraison est arrivée en retard"),("complaints","réclamations (pluriel, après three)"),("postponed","has already + participe : reporté (postpone)"),("cancelled","has also + participe : annulé (cancel)"),("refund","a refund = un remboursement"),("invoice","la facture a été payée deux fois"),("deadline","date limite du rapport annuel"),("hire","to + verbe de base : embaucher")]),
("Exercice V3 : texte à trous – décrire une évolution (Annexe B)","Complétez avec les mots de la banque. Chaque mot est utilisé une fois.",
"**Banque de mots :** risen · dropped · doubled · steadily · sharply · slightly · reached · target · compared · trend\n\n**Quarterly report**\n\nSince January, online sales have {1} from 12 % to 41 % of our total revenue. The number of visits has {2} and the conversion rate has grown {3}, month after month. Prices have fallen {4} (by 1 %), but costs have {5} by nearly a quarter. We have {6} our {7} for the year in September, and {8} with last year, the {9} is very encouraging. Orders have also increased {10}, by 80 %, since the new website was launched.",
None,[("risen","rise – rose – risen"),("doubled","doubler : visits has doubled"),("steadily","régulièrement"),("slightly","légèrement (de 1 %)"),("dropped","les coûts ont baissé"),("reached","atteint"),("target","objectif"),("compared","compared with = par rapport à"),("trend","tendance"),("sharply","fortement")]),
("Exercice V4 : texte à trous – connecteurs et expressions de temps (Annexe D)","Complétez avec les mots de la banque. Chaque mot est utilisé une fois.",
"**Banque de mots :** however · therefore · since · so far · once · recently · for · despite · yet · although\n\n**Email to a client**\n\nDear Mr. Hall, we have {1} moved to a new office, and our phone number has changed. {2} then, we have received many calls. We have not received your payment {3}; {4}, we have not stopped your service. {5} the delay, we are happy to work with you. {6} the invoice is paid, we will send you a receipt. {7} the account has been open {8} five years, there has been no problem {9}. {10}, please keep your payment details up to date.",
None,[("recently","récemment"),("Since","Since then = depuis lors"),("yet","not … yet = pas encore"),("however","cependant (opposition)"),("Despite","malgré + nom (the delay)"),("Once","une fois que"),("Although","bien que + proposition"),("for","for five years = durée"),("so far","jusqu'ici"),("Therefore","par conséquent")]),
]
Q=[
("Exercice V5 : QCM – quel mot choisir ? (Annexes B, C, D)","Choisissez le mot qui convient.",[
("Sales have ------ by 10 % since January.","risen","rose","raised","rise","risen est le participe passé de rise (intransitif)."),
("We have ------ the meeting until next week.","postponed","attended","resumed","demanded","postpone = reporter."),
("The company has ------ two new employees.","hired","lent","left","held","hire = embaucher."),
("Please ------ in this form before Friday.","fill","fulfil","full","filled","fill in a form = remplir (impératif)."),
("------ the bad weather, the flight has left on time.","Despite","Although","However","Therefore","despite + nom."),
("The printer is ------ ; we need a technician.","out of order","out of date","out of stock","out of time","out of order = en panne."),
("We have ------ our target for this quarter.","reached","arrived","got up","come","reach a target = atteindre un objectif."),
("He has ------ his job after ten years. (démissionné)","resigned","retired","dismissed","promoted","resign = démissionner."),
("Prices have remained ------ this year.","stable","stand","stay","stead","stable est l'adjectif."),
("The shipment has not arrived ------.","yet","already","ever","ago","yet en fin de phrase négative."),
("Our ------ has grown by 20 % since the merger.","customer base","customer service","costumer","custom","customer base = clientèle."),
("We have ------ the deadline, so we must ask for more time.","missed","lost","lacked","failed","miss a deadline = rater une date limite."),
("The CEO has ------ down after the scandal.","stepped","stood","put","taken","step down = quitter son poste."),
("Sales have ------ since the new campaign, from 100 to 200 units.","doubled","tripled","halved","fallen","100 → 200 : les ventes ont doublé."),
("------ the invoice is paid, we will ship the goods.","Once","Since","While","Unless","once = une fois que."),
("We have ------ out of paper.","run","gone","come","got","run out of = être à court de."),
("I have ------ a lot of progress this week.","made","done","taken","had","make progress = progresser."),
("The meeting has been ------ because the manager is ill.","called off","called in","called on","called up","call off = annuler."),
("She has been ------ to manager, so she has a new salary.","promoted","produced","proposed","promised","promote = promouvoir."),
("The employees have ------ the training course.","attended","assisted","waited","joined to","attend = assister à (assist = aider).")]),
("Exercice V6 : QCM – faux amis et pièges (Annexe E)","Choisissez la bonne traduction ou le bon mot.",[
("« Actuellement » se dit en anglais :","currently","actually","eventually","lastly","actually = en fait."),
("« Assister à une réunion » :","to attend a meeting","to assist a meeting","to wait a meeting","to follow a meeting","to attend = assister à."),
("« Un retard » :","a delay","a deadline","a delai","a late","a delay = un retard ; a deadline = date limite."),
("« Une bibliothèque » :","a library","a librairy","a bookshop","a book store","a library ; a bookshop = librairie."),
("« Finalement » :","eventually","finally up","possibly","maybe","eventually = finalement."),
("« Il a exigé un remboursement » :","He demanded a refund.","He asked a refund.","He required a refund.","He claimed refund.","to demand = exiger."),
("« Un stage » (en entreprise) :","an internship","a stage","a stagiary","a placement stage","internship."),
("« Nous avons réalisé que… » (nous nous sommes rendu compte) :","We have realised that…","We have achieved that…","We have made that…","We have created that…","to realise = se rendre compte."),
("« Une location (de voiture) » :","a rental","a location","a rent car","a locate","a rental ; location = emplacement."),
("« Il a pris sa retraite » :","He has retired.","He has retreated.","He has resigned.","He has been fired.","retire = prendre sa retraite."),
("« Éventuellement » :","possibly","eventually","finally","at last","possibly = éventuellement."),
("« Une journée de travail » :","a working day","a working journey","a work jour","a working trip","a journey = un trajet."),
])]
import re
corr=["# Corrigé : exercices de vocabulaire\n"]
for title,instr,text,_,ans in G:
    t=text
    for i in range(1,len(ans)+1): t=t.replace("{%d}"%i,f"**({i})** ………………")
    write_docx(hdr(title)+f"**Consigne :** {instr}\n\n"+t.replace("\n\n","\n\n")+"\n",O/(title.split(":")[0].replace("Exercice ","Exercice_")+"_"+build.slug(title.split(":",1)[1])+".docx").replace(" ","_"))
    corr.append(f"\n## {title}\n\n| N° | Réponse | Explication |\n| :--- | :--------- | :------------------------------------------------ |")
    for i,(w,e) in enumerate(ans,1): corr.append(f"| {i} | **{w}** | {e} |")
seed=7
for k,(title,instr,qs) in enumerate(Q):
    rng=random.Random(seed+k); n=len(qs)
    base=[i%4 for i in range(n)]
    while True:
        rng.shuffle(base)
        if all(base[i]!=base[i+1] for i in range(n-1)) and all(not(base[i]==base[i+1]==base[i+2]) for i in range(n-2)): break
    items=[]
    for i,q in enumerate(qs):
        stem,c,w1,w2,w3,ex=q; opts=[w1,w2,w3]; opts.insert(base[i],c); items.append(dict(stem=stem,opts=opts,ans=L[base[i]],expl=ex))
    write_docx(hdr(title)+f"**Consigne :** {instr}\n\n"+build.qmd(items),O/(title.split(":")[0].replace("Exercice ","Exercice_")+"_"+build.slug(title.split(":",1)[1])+".docx").replace(" ","_"))
    corr.append(f"\n## {title}\n\n| N° | Rép | Explication |\n| :--- | :--- | :------------------------------------------------------ |")
    for i,q in enumerate(items,1): corr.append(f"| {i} | **{q['ans']}** | *{q['opts'][L.index(q['ans'])]}* – {q['expl']} |")
write_docx("\n".join(corr)+"\n",O/"Corrige_exercices_vocabulaire.docx")
