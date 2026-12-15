import sys;sys.path.insert(0,"/home/claude/pp")
from sch_lib import *
P="/home/claude/pieges/src/"
def prep():
    fig,ax=canvas("in / on / at et les pièges de durée","Du plus précis (at) au plus large (in)",h=6.4)
    cols=[(17,"AT",ORANGE,DORANGE,"heure précise\nat 9 a.m. · at noon","un point\nat the desk · at work"),
          (50,"ON",GREEN,DGREEN,"jour, date\non Monday · on 12 May","une surface, un étage\non the 3rd floor"),
          (83,"IN",LBLUE,BLUE,"mois, année, saison\nin March · in 2026","un espace, une ville\nin Lyon · in the office")]
    for x,t,fc,ec,a,b in cols:
        box(ax,x,46,28,6.5,t,fc=ec,ec=ec,fs=15,bold=True,color="white")
        txt(ax,x,39.3,"TEMPS",fs=8.5,color=ec,bold=True)
        box(ax,x,32.5,29,9,a,fc=fc,ec=ec,fs=9.5)
        txt(ax,x,24.3,"LIEU",fs=8.5,color=ec,bold=True)
        box(ax,x,17.5,29,9,b,fc="white",ec=ec,fs=9.5)
    box(ax,50,5.2,94,6.6,"by = au plus tard (by Friday)   ·   until = jusqu'à (until 8 p.m.)   ·   within = dans un délai de\nfor + durée   ·   since + départ   ·   during + nom   ·   while + sujet + verbe",fc=YELLOW,ec=DORANGE,fs=9,bold=True)
    save(fig,P+"sch_prep.png")
def mod():
    fig,ax=canvas("Les modaux : quel sens ?","Verbe de base derrière, jamais de s, jamais de to",h=6.4)
    items=[(26,41,"CAPACITÉ",LBLUE,BLUE,"can · could · be able to\nShe can speak French."),
           (74,41,"OBLIGATION",RED,DRED,"must · have to\nmustn't = interdit\ndon't have to = pas obligé"),
           (26,18,"CONSEIL",GREEN,DGREEN,"should · ought to · had better\nYou should see a doctor."),
           (74,18,"POSSIBILITÉ / DÉDUCTION",ORANGE,DORANGE,"may · might = peut-être\nmust = sûrement\ncan't = impossible")]
    for x,y,t,fc,ec,s in items:
        box(ax,x,y+8.3,42,5.2,t,fc=ec,ec=ec,fs=11,bold=True,color="white")
        box(ax,x,y-1.8,42,11,s,fc=fc,ec=ec,fs=9.5)
    box(ax,50,4.3,94,4.6,"Demandes : Could you…? Can I…?    Propositions : Shall we…?    Promesse : I will…",fc=YELLOW,ec=DORANGE,fs=9.5,bold=True)
    save(fig,P+"sch_mod.png")
def cond():
    fig,ax=canvas("Les conditionnels : if + ?","Jamais will ni would après if",h=6.4)
    hdr=[(23,"IF…"),(63,"PRINCIPALE"),(89,"SENS")]
    rows=[("0","présent","présent","vérité"),("1","présent","will + base","probable"),("2","prétérit","would + base","irréel présent"),("3","past perfect","would have + part.","irréel passé")]
    y=46
    box(ax,25,y,31,5,"if + …",fc=NAVY,ec=NAVY,fs=11,bold=True,color="white")
    box(ax,63,y,36,5,"proposition principale",fc=NAVY,ec=NAVY,fs=11,bold=True,color="white")
    box(ax,90,y,15,5,"sens",fc=NAVY,ec=NAVY,fs=11,bold=True,color="white")
    cs=[(GREY,"#888888"),(GREEN,DGREEN),(LBLUE,BLUE),(ORANGE,DORANGE)]
    for i,(n,a,b,s) in enumerate(rows):
        yy=37-i*8.2
        box(ax,4,yy,4,5.5,n,fc=cs[i][1],ec=cs[i][1],fs=12,bold=True,color="white")
        box(ax,25,yy,31,6,a,fc=cs[i][0],ec=cs[i][1],fs=10.5)
        box(ax,63,yy,36,6,b,fc=cs[i][0],ec=cs[i][1],fs=10.5)
        box(ax,90,yy,15,6,s,fc="white",ec=cs[i][1],fs=8)
    box(ax,50,4.5,94,5,"unless = if … not   ·   provided that / as long as = à condition que   ·   wish + prétérit = regret",fc=YELLOW,ec=DORANGE,fs=9.5,bold=True)
    save(fig,P+"sch_cond.png")
def pas():
    fig,ax=canvas("Le passif : on inverse","L'objet de l'actif devient le sujet du passif",h=6.4)
    box(ax,50,47,70,6,"ACTIF : The manager signed the contract.",fc=LBLUE,ec=BLUE,fs=10.5)
    arr(ax,50,43.6,50,38.4,color=NAVY)
    box(ax,50,34.5,86,6.4,"PASSIF : The contract + was signed + (by the manager).\nsujet  +  be + participe passé  +  by + agent",fc=GREEN,ec=DGREEN,fs=10)
    ts=[("présent","is signed"),("prétérit","was signed"),("pres. perfect","has been signed"),("futur","will be signed"),("en cours","is being signed"),("modal","must be signed")]
    for i,(a,b) in enumerate(ts):
        x=11+i*15.6
        box(ax,x,20,14.2,4.2,a,fc=NAVY,ec=NAVY,fs=8.5,bold=True,color="white")
        box(ax,x,13.5,14.2,5.2,b,fc=YELLOW,ec=DORANGE,fs=8.5)
    txt(ax,50,5,"have / get + objet + participe : faire faire quelque chose (We had the office repainted.)",fs=9,color="#444444",style="italic")
    save(fig,P+"sch_pas.png")
def con():
    fig,ax=canvas("Les mots de liaison : qu'est-ce qui suit ?","Regardez le mot qui vient après le connecteur",h=6.4)
    cols=[(17,"+ NOM ou -ING",GREEN,DGREEN,"despite\nin spite of\nbecause of\ndue to\nduring"),
          (50,"+ SUJET + VERBE",LBLUE,BLUE,"although\neven though\nbecause\nwhile · whereas\nsince · so that\nonce · until"),
          (83,"ADVERBE + VIRGULE",ORANGE,DORANGE,"however\ntherefore\nmoreover\nas a result\nnevertheless\nin addition")]
    for x,t,fc,ec,s in cols:
        box(ax,x,46,29,6,t,fc=ec,ec=ec,fs=10.5,bold=True,color="white")
        box(ax,x,24.5,29,31,s,fc=fc,ec=ec,fs=10.5)
    box(ax,50,4.5,94,5,"Sens : opposition · cause · conséquence · temps · addition  →  choisissez d'abord le sens, puis la construction",fc=YELLOW,ec=DORANGE,fs=9.2,bold=True)
    save(fig,P+"sch_con.png")
prep();mod();cond();pas();con()
