import sys,re,random,pathlib,subprocess
sys.path.insert(0,"/home/claude/pp");sys.path.insert(0,"/home/claude/pieges")
import build
from build import write_docx,L
import build_topic as bt
R=pathlib.Path("/home/claude/parts");S=R/"src";O=R/"out";O.mkdir(exist_ok=True)
SUB="Tutorat d'anglais – Test TOEIC par partie – niveau B1/B2"
hdr=lambda t,n:f"# {t}\n\n*{SUB}*\n\nNom : ______________________  Date : ____________  Score : ____ / {n}\n\n"
def tab(qs,start=1):
    out=["| N° | Rép | Explication |","| :--- | :--- | :------------------------------------------------------ |"]
    for i,q in enumerate(qs,start): out.append(f"| {i} | **{q['ans']}** | *{q['opts'][L.index(q['ans'])]}* – {q['expl']} |")
    return "\n".join(out)
def groups(f,kw,seed):
    gs=[];cur=None
    for raw in open(f,encoding="utf-8").read().splitlines():
        if not raw.strip():continue
        m=re.match(rf"^{kw}\s+(.*)$",raw)
        if m:
            p=[x.strip() for x in m.group(1).split("|")]
            cur=dict(title=p[0],vm=dict(kv.split("=") for kv in p[1].split(",")),lines=[],qs=[]);gs.append(cur);continue
        if raw.startswith("QQ "):
            p=[x.strip() for x in raw[3:].split("|")];cur["qs"].append(dict(stem=p[0],c=p[1],w=p[2:5],expl=p[5]));continue
        sp,t=raw.split(":",1);cur["lines"].append((sp.strip(),t.strip()))
    allq=[q for g in gs for q in g["qs"]];n=len(allq);rng=random.Random(seed);base=[i%4 for i in range(n)]
    while True:
        rng.shuffle(base)
        if all(base[i]!=base[i+1] for i in range(n-1)) and all(not(base[i]==base[i+1]==base[i+2]) for i in range(n-2)):break
    for i,q in enumerate(allq):
        o=q["w"][:];o.insert(base[i],q["c"]);q["opts"]=o;q["ans"]=L[base[i]]
    return gs
# part 2
items=[]
for raw in open(S/"p2.txt",encoding="utf-8").read().splitlines():
    if raw.startswith("R "):
        p=[x.strip() for x in raw[2:].split("|")];items.append(dict(q=p[0],c=p[1],w=p[2:4],expl=p[4]))
rng=random.Random(5);base=[i%3 for i in range(len(items))]
while True:
    rng.shuffle(base)
    if all(base[i]!=base[i+1] for i in range(len(base)-1)) and all(not(base[i]==base[i+1]==base[i+2]) for i in range(len(base)-2)):break
for it,b in zip(items,base):
    o=it["w"][:];o.insert(b,it["c"]);it["opts"]=o;it["ans"]="ABC"[b]
p3=groups(S/"p3.txt","CONV",3);p4=groups(S/"p4.txt","TALK",4)
b5=bt.parse(S/"p5.txt",55);b6=bt.parse(S/"p6.txt",66);b7=bt.parse(S/"p7.txt",77)
# docs
grid=["| N° | A | B | C |","| :--- | :--- | :--- | :--- |"]+[f"| {i} | ○ | ○ | ○ |" for i in range(1,len(items)+1)]
write_docx(hdr("Partie 2 : question – réponse",len(items))+"Vous entendez une **question** puis **trois réponses** (A, B, C), une seule fois dans l'examen. Cochez la meilleure réponse. Fichier audio : **Partie_2.mp3**.\n\n"+"\n".join(grid)+"\n",O/"01_Partie_2_Question_reponse.docx")
def qdoc(gs,t,fn,aud):
    md=hdr(t,sum(len(g["qs"]) for g in gs))+f"Écoutez le fichier **{aud}**, puis répondez. Lisez les questions **avant** d'écouter.\n\n";k=1
    for gi,g in enumerate(gs,1):
        md+=f"## {g['title']} (questions {k} à {k+len(g['qs'])-1})\n\n"+build.qmd(g["qs"],k)+"\n";k+=len(g["qs"])
    write_docx(md,O/fn)
qdoc(p3,"Partie 3 : conversations","02_Partie_3_Conversations.docx","Partie_3.mp3")
qdoc(p4,"Partie 4 : exposés et annonces","03_Partie_4_Expose.docx","Partie_4.mp3")
e5=[b for b in b5][0];write_docx(hdr("Partie 5 : phrases à compléter",30)+f"**Consigne :** {e5['extra'][0]}\n\n"+build.qmd(e5["qs"]),O/"04_Partie_5_Phrases_a_completer.docx")
md=hdr("Partie 6 : textes à compléter",16)+"Choisissez le mot, le groupe de mots ou la phrase qui complète chaque blanc. Temps conseillé : 8 minutes.\n\n";k=1
for b in b6:
    md+=f"## {b['title']}\n\n"+"\n\n".join(b["body"])+"\n\n"+build.qmd(b["qs"],k)+"\n";k+=len(b["qs"])
write_docx(md,O/"05_Partie_6_Textes_a_completer.docx")
md=hdr("Partie 7 : compréhension écrite",54)+"Lisez chaque texte, puis répondez. Temps conseillé : 55 minutes.\n\n";k=1
for b in b7:
    md+=f"## {b['title']}\n\n"+"\n\n".join(b["body"])+"\n\n"+build.qmd(b["qs"],k)+"\n";k+=len(b["qs"])
write_docx(md,O/"06_Partie_7_Comprehension_ecrite.docx")
# corrige
c=["# Corrigé et transcriptions : tests par partie\n","## Partie 2\n","| N° | Rép | Question et réponse | Explication |","| :--- | :--- | :-------------------------- | :----------------------- |"]
for i,it in enumerate(items,1):c.append(f"| {i} | **{it['ans']}** | {it['q']} → *{it['c']}* | {it['expl']} |")
def sec(gs,name):
    k=1;out=[f"\n## {name}\n"]
    for g in gs:
        out.append(f"\n### {g['title']}\n");out.append(tab(g["qs"],k));k+=len(g["qs"])
        out.append("\n**Transcription**\n")
        for sp,t in g["lines"]:out.append(f"- {t}" if sp=="N" else f"- **{sp}** : {t}")
    return out
c+=sec(p3,"Partie 3")+sec(p4,"Partie 4")
c+=["\n## Partie 5\n",tab(e5["qs"])]
k=1;c.append("\n## Partie 6\n")
for b in b6:c.append(f"\n### {b['title']}\n");c.append(tab(b["qs"],k));k+=len(b["qs"])
k=1;c.append("\n## Partie 7\n")
for b in b7:c.append(f"\n### {b['title']}\n");c.append(tab(b["qs"],k));k+=len(b["qs"])
c.append("\n## Barème indicatif\n\nPour chaque partie : plus de 85 % = niveau B2 ; 65 à 85 % = niveau B1 solide ; 45 à 65 % = à consolider ; moins de 45 % = revoir les fiches. Ce n'est pas un score TOEIC officiel.\n")
p=O/"07_Corrige_et_transcriptions.docx";write_docx("\n".join(c)+"\n",p)
# widths
from docx import Document
from docx.shared import Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document(str(p))
for t in d.tables:
    n=len(t.columns);W=[1.2,1.6,13.2] if n==3 else [1.2,1.4,6.6,6.8]
    t.autofit=False
    for i,gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))):gc.set(qn("w:w"),str(int(W[i]*567)))
    for r in t.rows:
        for i,cc in enumerate(r.cells):cc.width=Cm(W[i])
    pr=t._tbl.tblPr
    for e in pr.findall(qn("w:tblW"))+pr.findall(qn("w:tblLayout")):pr.remove(e)
    w=OxmlElement("w:tblW");w.set(qn("w:w"),str(int(sum(W)*567)));w.set(qn("w:type"),"dxa");pr.append(w)
    l=OxmlElement("w:tblLayout");l.set(qn("w:type"),"fixed");pr.append(l)
d.save(str(p))
write_docx("""# Tests TOEIC par partie : mode d'emploi

*Tutorat d'anglais – niveau B1/B2*

## Principe

Un test par partie du TOEIC Listening & Reading, à faire **chronométré** et **sans dictionnaire**, puis à corriger avec le corrigé.

| Fichier | Partie | Questions | Temps conseillé |
| :------------------ | :------------------------ | :-------- | :-------------- |
| 00b + Partie_1.mp3 | Partie 1 : photographies (3 séries de 6) | 6 par série | 5 min |
| 01 + Partie_2.mp3 | Partie 2 : question – réponse | 25 | 12 min |
| 02 + Partie_3.mp3 | Partie 3 : conversations | 39 | 17 min |
| 03 + Partie_4.mp3 | Partie 4 : exposés | 30 | 14 min |
| 04 | Partie 5 : phrases à compléter | 30 | 20 min |
| 05 | Partie 6 : textes à compléter | 16 | 10 min |
| 06 | Partie 7 : compréhension écrite | 54 | 55 min |

Parties 2 à 7 ont **la longueur réelle de l'examen**. Le dossier `6_Test_complet_200q/` contient un test complet (200 questions).

## Déroulement conseillé

1. Faire un test par séance (ou deux courts), en conditions d'examen.
2. Corriger **avec le tuteur** : pour chaque erreur, trouver le mot-clé et la règle.
3. Noter le score dans le tableau de suivi Excel.
4. Refaire la partie la plus faible une semaine plus tard.

## Remarques

- Les photos de la Partie 1 viennent de Pexels (licence libre) ; crédits dans le corrigé 07b.
- Les audios sont à voix de synthèse ; dans l'examen, vous les entendez **une seule fois**.
- Ces tests sont des créations inspirées du format TOEIC, pas des sujets officiels. Le barème est indicatif.
""",O/"00_Mode_d_emploi.docx")
print("docs ok")

# ---- TEST COMPLET 200 Q ----
import json
TC=O/"test_complet";TC.mkdir(exist_ok=True)
p1a=json.load(open("/home/claude/part1/out/p1_answers.json"))[:6]
IMGD="/home/claude/part1/img"
H=lambda t,n:f"# {t}\n\n*Tutorat d'anglais – Test complet TOEIC Listening & Reading (200 questions)*\n\nNom : ______________________  Date : ____________\n\n"
md=H("Livret Listening (Parties 1 à 4)",100)+"**Durée : environ 21 minutes d audio (45 minutes à l examen réel).** Écoutez le fichier **Test_complet_Listening.mp3** d'une traite. Répondez sur la **feuille de réponses**. Les Parties 1 et 2 n'ont pas de texte imprimé (sauf les photos).\n\n# Partie 1 : photographies (questions 1 à 6)\n\nPour chaque photo, vous entendez quatre phrases (A, B, C, D). Choisissez celle qui décrit le mieux la photo.\n\n"
for i in range(1,7):md+=f"## Photo {i}\n\n![]({IMGD}/p{i:02d}.jpg){{width=9cm}}\n\n"
md+="# Partie 2 : question – réponse (questions 7 à 31)\n\nVous entendez une question puis trois réponses (A, B, C). Rien n'est imprimé : répondez directement sur la feuille.\n\n# Partie 3 : conversations (questions 32 à 70)\n\n";k=32
for g in p3:
    md+=f"## {g['title']} (questions {k} à {k+len(g['qs'])-1})\n\n"+build.qmd(g["qs"],k)+"\n";k+=len(g["qs"])
md+="# Partie 4 : exposés (questions 71 à 100)\n\n"
for g in p4:
    md+=f"## {g['title']} (questions {k} à {k+len(g['qs'])-1})\n\n"+build.qmd(g["qs"],k)+"\n";k+=len(g["qs"])
write_docx(md,TC/"01_Livret_Listening.docx")
md=H("Livret Reading (Parties 5 à 7)",100)+"**Durée : 75 minutes.** Répondez sur la **feuille de réponses**.\n\n# Partie 5 : phrases à compléter (questions 101 à 130)\n\n"+f"{e5['extra'][0]}\n\n"+build.qmd(e5["qs"],101)+"\n# Partie 6 : textes à compléter (questions 131 à 146)\n\n";k=131
for b in b6:
    md+=f"## {b['title']}\n\n"+"\n\n".join(b["body"])+"\n\n"+build.qmd(b["qs"],k)+"\n";k+=len(b["qs"])
md+="# Partie 7 : compréhension écrite (questions 147 à 200)\n\n"
for b in b7:
    md+=f"## {b['title']}\n\n"+"\n\n".join(b["body"])+"\n\n"+build.qmd(b["qs"],k)+"\n";k+=len(b["qs"])
write_docx(md,TC/"02_Livret_Reading.docx")
# answers
ans=list(p1a)+[it["ans"] for it in items]+[q["ans"] for g in p3 for q in g["qs"]]+[q["ans"] for g in p4 for q in g["qs"]]+[q["ans"] for q in e5["qs"]]+[q["ans"] for b in b6 for q in b["qs"]]+[q["ans"] for b in b7 for q in b["qs"]]
assert len(ans)==200,len(ans)
def grid(cells):
    hd="| N° | A | B | C | D | | N° | A | B | C | D |";sp="| :-- | :-: | :-: | :-: | :-: | :-: | :-- | :-: | :-: | :-: | :-: |"
    rows=[]
    for i in range(1,101):
        def c(n):
            a=cells(n);return f"| {n} | "+" | ".join(a)+" "
        rows.append(c(i)+"| | "+c(i+100)[2:]+"|")
    return "\n".join([hd,sp]+rows)
def blank(n):
    return ["·" if (7<=n<=31 and l=="D") else "○" for l in "ABCD"]
def key(n):
    return [f"**{l}**" if l==ans[n-1] else "" for l in "ABCD"]
write_docx(H("Feuille de réponses (200 questions)",200)+"Noircissez une seule case par question. Parties : 1 = Q1-6, 2 = Q7-31, 3 = Q32-70, 4 = Q71-100, 5 = Q101-130, 6 = Q131-146, 7 = Q147-200.\n\n"+grid(blank)+"\n",TC/"03_Feuille_de_reponses.docx")
conv="\n## Estimation du score\n\nComptez vos bonnes réponses : **Listening** (Q1 à 100) et **Reading** (Q101 à 200). Estimation indicative (conversion linéaire ; le barème officiel ETS n'est pas linéaire) :\n\n| Bonnes réponses (sur 100) | Score estimé (5 à 495) |\n| :--- | :--- |\n"+"\n".join(f"| {r} | {5+round(r*4.9/5)*5} |" for r in range(0,101,10))+"\n\nTotal estimé = Listening + Reading (sur 990). Repères CECRL : 550 = B1, 785 = B2, 945 = C1.\n\n## Bilan par partie\n\n| Partie | Questions | Mon score | % |\n| :--- | :--- | :--- | :--- |\n| 1 | 6 | | |\n| 2 | 25 | | |\n| 3 | 39 | | |\n| 4 | 30 | | |\n| 5 | 30 | | |\n| 6 | 16 | | |\n| 7 | 54 | | |\n"
write_docx(H("Corrigé : réponses et estimation du score",200)+"Les explications détaillées et les transcriptions sont dans `07_Corrige_et_transcriptions.docx` (Parties 2 à 7) et `07b_Partie_1_Corrige_et_transcriptions.docx` (Partie 1, photos 1 à 6 = série A).\n\n"+grid(key)+"\n"+conv,TC/"04_Corrige_et_estimation_score.docx")
write_docx("""# Test complet : mode d'emploi

*Tutorat d'anglais – TOEIC Listening & Reading*

Ce test reproduit la structure de l'examen : **200 questions**, 2 heures.

| Étape | Fichier | Durée |
| :----------- | :-------------------------------- | :------ |
| 1. Listening | `01_Livret_Listening.docx` + `Test_complet_Listening.mp3` | environ 21 min d audio (examen réel : 45 min avec les pauses) |
| 2. Reading | `02_Livret_Reading.docx` | 75 min |
| 3. Réponses | `03_Feuille_de_reponses.docx` (à imprimer) | |
| 4. Correction | `04_Corrige_et_estimation_score.docx` | |

## Conseils

1. Imprimer la feuille de réponses et faire le test **sans pause** entre les parties.
2. Ne pas rembobiner l'audio : dans l'examen, il passe **une seule fois**.
3. Corriger avec le tuteur, puis noter le score dans le tableau de suivi Excel.
4. Refaire le test **un mois plus tard** pour mesurer les progrès.

*Les audios sont à voix de synthèse. Le test est inspiré du format TOEIC ; ce n'est pas un sujet officiel et l'estimation du score est indicative.*
""",TC/"00_Mode_d_emploi_test_complet.docx")
# fixed widths for grid docs
from docx import Document as _D
from docx.shared import Cm as _Cm
for fn in ("03_Feuille_de_reponses.docx","04_Corrige_et_estimation_score.docx"):
    d=_D(str(TC/fn))
    for t in d.tables:
        n=len(t.columns)
        if n!=11:continue
        W=[1.1,1.0,1.0,1.0,1.0,0.5,1.1,1.0,1.0,1.0,1.0]
        t.autofit=False
        for i,gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))):gc.set(qn("w:w"),str(int(W[i]*567)))
        for r in t.rows:
            for i,cc in enumerate(r.cells):cc.width=_Cm(W[i])
        pr=t._tbl.tblPr
        for e in pr.findall(qn("w:tblW"))+pr.findall(qn("w:tblLayout")):pr.remove(e)
        w=OxmlElement("w:tblW");w.set(qn("w:w"),str(int(sum(W)*567)));w.set(qn("w:type"),"dxa");pr.append(w)
        l=OxmlElement("w:tblLayout");l.set(qn("w:type"),"fixed");pr.append(l)
    d.save(str(TC/fn))
print("test complet ok")
# audio
if "--audio" in sys.argv:
    import numpy as np,soundfile as sf
    from kokoro_onnx import Kokoro
    T=pathlib.Path.home()/"tts";kk=Kokoro(str(T/"kokoro-v1.0.onnx"),str(T/"voices-v1.0.bin"))
    def say(t,v,sp=0.95):
        s,sr=kk.create(t,voice=v,speed=sp,lang="en-gb" if v.startswith("b") else "en-us");return s
    def save(name,ch):
        sr=24000;w=O/f"{name}.wav";sf.write(str(w),np.concatenate(ch),sr)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(w),"-b:a","96k",str(O/f"{name}.mp3")],check=True);w.unlink();print(name,round(sum(len(x) for x in ch)/sr/60,2),flush=True)
    z=lambda s:np.zeros(int(24000*s),dtype=np.float32)
    ch=[]
    for i,it in enumerate(items,1):
        ch+=[say(f"Number {i}.","af_heart"),z(0.5)]
        qv="am_adam" if i%2 else "bf_emma";rv="bf_emma" if i%2 else "am_adam"
        ch+=[say(it["q"],qv),z(0.8)]
        for lt,o in zip("ABC",it["opts"]):ch+=[say(f"{lt}. {o}",rv),z(0.7)]
        ch.append(z(3.5))
    save("Partie_2",ch)
    for name,gs,lab in (("Partie_3",p3,"Conversation"),("Partie_4",p4,"Talk")):
        ch=[]
        for n,g in enumerate(gs,1):
            ch+=[say(f"{lab} {n}.","af_heart"),z(1.0)]
            for sp,t in g["lines"]:ch+=[say(t,g["vm"][sp]),z(0.9)]
            ch.append(z(4))
        save(name,ch)
