import re, sys, random, pathlib
sys.path.insert(0,"/home/claude/pp")
import build
from build import write_docx, L
ROOT=pathlib.Path("/home/claude/pieges")
def parse(f,seed):
    blocks=[];cur=None
    for raw in open(f,encoding="utf-8").read().splitlines():
        line=raw.rstrip()
        if not line.strip(): continue
        m=re.match(r"^(EX|TEXT)\s+(.*)$",line)
        if m:
            p=[x.strip() for x in m.group(2).split("|")]
            cur=dict(kind=m.group(1),title=p[0],extra=p[1:],body=[],qs=[]);blocks.append(cur);continue
        if line.startswith("QQ "):
            p=[x.strip() for x in line[3:].split("|")]
            assert len(p)==6,line
            cur["qs"].append(dict(stem=p[0],c=p[1],w=p[2:5],expl=p[5]));continue
        cur["body"].append(line)
    for bi,b in enumerate(blocks):
        rng=random.Random(seed*100+bi);n=len(b["qs"]);base=[i%4 for i in range(n)]
        while True:
            rng.shuffle(base)
            if all(base[i]!=base[i+1] for i in range(n-1)) and all(not(base[i]==base[i+1]==base[i+2]) for i in range(n-2)):break
        for i,q in enumerate(b["qs"]):
            o=q["w"][:];o.insert(base[i],q["c"]);q["opts"]=o;q["ans"]=L[base[i]]
    return blocks
def table(qs):
    out=["| N° | Rép | Explication |","| :--- | :--- | :------------------------------------------------------ |"]
    for i,q in enumerate(qs,1): out.append(f"| {i} | **{q['ans']}** | *{q['opts'][L.index(q['ans'])]}* – {q['expl']} |")
    return "\n".join(out)
def fixw(path):
    from docx import Document
    from docx.shared import Cm
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    d=Document(str(path))
    for t in d.tables:
        ncol=len(t.columns)
        if ncol!=3: continue
        W=[1.2,1.6,13.2]
        if not t.rows[0].cells[0].text.startswith("N°"): W=[3.6,5.6,6.8]
        t.autofit=False
        for i,gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))): gc.set(qn("w:w"),str(int(W[i]*567)))
        for r in t.rows:
            for i,c in enumerate(r.cells): c.width=Cm(W[i])
        pr=t._tbl.tblPr
        for e in pr.findall(qn("w:tblW"))+pr.findall(qn("w:tblLayout")): pr.remove(e)
        w=OxmlElement("w:tblW");w.set(qn("w:w"),str(int(sum(W)*567)));w.set(qn("w:type"),"dxa");pr.append(w)
        l=OxmlElement("w:tblLayout");l.set(qn("w:type"),"fixed");pr.append(l)
    d.save(str(path))
def run(key,name,folder,seed):
    O=ROOT/"out"/folder;O.mkdir(parents=True,exist_ok=True)
    SUB=f"Tutorat d'anglais – Point piège : {name} – niveau B1 (repères A2 à B2)"
    hdr=lambda t:f"# {t}\n\n*{SUB}*\n\nNom : ______________________  Date : ____________  Score : ____ / ___\n\n"
    bl=parse(ROOT/"src"/f"{key}.txt",seed)
    ex=[b for b in bl if b["kind"]=="EX" and not b["title"].startswith("Mini")]
    mini=[b for b in bl if b["title"].startswith("Mini")][0]
    p6=[b for b in bl if b["kind"]=="TEXT" and b["extra"][0]=="P6"];p7=[b for b in bl if b["kind"]=="TEXT" and b["extra"][0]=="P7"]
    corr=[f"# Corrigé : {name}\n"]
    fiche=(ROOT/"src"/f"{key}_fiche.md").read_text(encoding="utf-8")
    write_docx(fiche,O/"01_Fiche_de_cours.docx")
    for n,b in enumerate(ex,1):
        write_docx(hdr(f"Série {n} : {b['title']}")+f"**Consigne :** {b['extra'][0]}\n\n"+build.qmd(b["qs"]),O/f"{n+1:02d}_Serie_{n}_{build.slug(b['title'])}.docx")
        corr.append(f"\n## Série {n} : {b['title']}\n");corr.append(table(b["qs"]))
    k=len(ex)+2
    md=hdr("TOEIC Partie 6 : texte à compléter")+"Choisissez le mot qui complète chaque blanc.\n\n"
    for b in p6:
        md+=f"## {b['title']}\n\n"+"\n\n".join(b["body"])+"\n\n"+build.qmd(b["qs"]);corr.append(f"\n## Partie 6 : {b['title']}\n");corr.append(table(b["qs"]))
    write_docx(md,O/f"{k:02d}_TOEIC_Partie_6.docx")
    md=hdr("TOEIC Partie 7 : compréhension écrite")+"Lisez le texte, puis répondez.\n\n"
    for b in p7:
        md+=f"## {b['title']}\n\n"+"\n\n".join(b["body"])+"\n\n"+build.qmd(b["qs"]);corr.append(f"\n## Partie 7 : {b['title']}\n");corr.append(table(b["qs"]))
    write_docx(md,O/f"{k+1:02d}_TOEIC_Partie_7.docx")
    write_docx(hdr(mini["title"])+f"**Consigne :** {mini['extra'][0]}\n\n"+build.qmd(mini["qs"]),O/f"{k+2:02d}_Mini_test.docx")
    corr.append(f"\n## {mini['title']}\n");corr.append(table(mini["qs"]))
    corr.append("\n**Barème** : 18–20 : excellent · 14–17 : solide · 10–13 : à consolider · moins de 10 : revoir la fiche et la série 1.\n")
    cp=O/f"{k+3:02d}_Corrige.docx";write_docx("\n".join(corr)+"\n",cp);fixw(cp)
    tot=sum(len(b["qs"]) for b in bl)
    print(name,tot,"q; mini",len(mini["qs"]),"; positions",{L[i]:sum(q['ans']==L[i] for b in bl for q in b['qs']) for i in range(4)})
    return len(mini["qs"])
if __name__=="__main__":
    T=[("prepositions","Les prépositions","Piege_1_Prepositions",1),("modaux","Les modaux","Piege_2_Modaux",2),("conditionnels","Les conditionnels (if)","Piege_3_Conditionnels",3),("passif","Le passif","Piege_4_Passif",4),("connecteurs","Les mots de liaison","Piege_5_Mots_de_liaison",5)]
    for t in T:
        if len(sys.argv)<2 or sys.argv[1]==t[0]: run(*t)
