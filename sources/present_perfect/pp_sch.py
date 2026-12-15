from sch_lib import *
P="/home/claude/pp/pp_src/"
def s1():
    fig,ax=canvas("Present perfect ou prétérit ?","Le present perfect regarde le passé depuis le présent",h=6.4)
    T=64
    # timeline PP
    txt(ax,4,47,"PRESENT PERFECT",fs=11,bold=True,color=DGREEN,ha="left")
    timeline(ax,40,5,95,60)
    ax.add_patch(FancyArrowPatch((30,41.5),(60,41.5),arrowstyle="-",color=DGREEN,lw=4,alpha=.5))
    ax.plot([30],[40],"o",color=DGREEN,ms=9)
    txt(ax,30,45,"début (non précis)",fs=8.5,color=DGREEN)
    txt(ax,60,45.4,"lien avec maintenant",fs=8.5,color=DRED)
    box(ax,50,29,88,6.2,"I have lived here for ten years.  (j'y habite encore)   ·   She has lost her keys.  (elle ne les a pas)",fc=GREEN,ec=DGREEN,fs=9.2)
    txt(ax,4,23,"PRÉTÉRIT",fs=11,bold=True,color=DORANGE,ha="left")
    timeline(ax,15,5,95,60)
    ax.plot([25],[15],"o",color=DORANGE,ms=11)
    txt(ax,25,19.5,"moment précis, terminé",fs=8.5,color=DORANGE)
    box(ax,50,4.6,88,5,"I lived there in 2015.  ·  I lost my keys yesterday.  ·  We moved two years ago.",fc=ORANGE,ec=DORANGE,fs=9.2)
    save(fig,P+"sch_pp1.png")
def s2():
    fig,ax=canvas("for, since, ago","Durée, point de départ, il y a",h=6.0)
    cols=[(17,"FOR","+ durée",GREEN,DGREEN,"for three years\nfor two hours\nfor a long time","present perfect"),
          (50,"SINCE","+ point de départ",LBLUE,BLUE,"since 2019\nsince Monday\nsince I arrived","present perfect"),
          (83,"AGO","+ prétérit",ORANGE,DORANGE,"two years ago\nten minutes ago\nlong ago","jamais de present perfect")]
    for x,t,r,fc,ec,ex,note in cols:
        box(ax,x,43,28,7,t,fc=ec,ec=ec,fs=15,bold=True,color="white")
        box(ax,x,34,28,6,r,fc=fc,ec=ec,fs=11)
        box(ax,x,21,28,13,ex,fc="white",ec=ec,fs=10.5)
        txt(ax,x,10.5,note,fs=9.2,color=ec,bold=True)
    box(ax,50,3.6,94,4.6,"It has been ten years since I saw him.   =   I haven't seen him for ten years.",fc=YELLOW,ec=DORANGE,fs=10,bold=True)
    save(fig,P+"sch_pp2.png")
def s3():
    fig,ax=canvas("Simple ou continu ?","Résultat / quantité  contre  durée / activité",h=6.0)
    box(ax,26,43,40,7,"PRESENT PERFECT SIMPLE",fc=DGREEN,ec=DGREEN,fs=11.5,bold=True,color="white")
    box(ax,74,43,40,7,"PRESENT PERFECT CONTINU",fc=BLUE,ec=BLUE,fs=11.5,bold=True,color="white")
    box(ax,26,32,40,7,"have / has + participe passé",fc=GREEN,ec=DGREEN,fs=10.5)
    box(ax,74,32,40,7,"have / has been + verbe en -ing",fc=LBLUE,ec=BLUE,fs=10.5)
    box(ax,26,19,40,13,"résultat, quantité\nHow many …?\nI have written 4 emails.\nI have known him for years.",fc="white",ec=DGREEN,fs=10)
    box(ax,74,19,40,13,"durée, activité en cours\nHow long …?\nI have been writing all morning.\nIt has been raining since 8.",fc="white",ec=BLUE,fs=10)
    box(ax,50,4.2,94,5.2,"Verbes d'état (know, be, have, want, like, understand) : jamais de forme continue",fc=YELLOW,ec=DORANGE,fs=10,bold=True)
    save(fig,P+"sch_pp3.png")
s1();s2();s3()
