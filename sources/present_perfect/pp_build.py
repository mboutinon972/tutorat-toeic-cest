import re, sys, pathlib, subprocess
sys.path.insert(0, "/home/claude/pp")
import build
from build import write_docx, L
B = pathlib.Path("/home/claude/pp")
OUT = B / "Present_perfect"; OUT.mkdir(exist_ok=True)
SUB = "Tutorat d'anglais – Present perfect"
PERM = [[0,2,1,3],[1,3,0,2],[2,0,3,1],[3,1,2,0]]

def parse():
    blocks=[]; cur=None
    for raw in (B/"pp_src/PP_auth.txt").read_text(encoding="utf-8").splitlines():
        line=raw.rstrip()
        if not line.strip(): continue
        m=re.match(r"^(EX|TEXT|AUDIO)\s+(.*)$",line)
        if m:
            parts=[p.strip() for p in m.group(2).split("|")]
            cur=dict(kind=m.group(1),title=parts[0],extra=parts[1:],body=[],audio=[],qs=[]); blocks.append(cur); continue
        if line.startswith("QQ "):
            p=[x.strip() for x in line[3:].split("|")]
            stem,correct,wrong,expl=p[0],p[1],p[2:-1],p[-1]
            assert len(wrong)==3,(line)
            cur["qs"].append(dict(stem=stem,correct=correct,wrong=wrong,expl=expl)); continue
        if cur["kind"]=="AUDIO":
            sp,t=line.split(":",1); cur["audio"].append((sp.strip(),t.strip()))
        else: cur["body"].append(line)
    import random
    for bi,b in enumerate(blocks):
        rng=random.Random(100+bi); n=len(b["qs"])
        base=[k%4 for k in range(n)]
        while True:
            rng.shuffle(base)
            if all(not(base[i]==base[i+1]==base[i+2]) for i in range(n-2)) and all(base[i]!=base[i+1] for i in range(n-1)): break
        for i,q in enumerate(b["qs"]):
            pos=base[i]

            opts=q["wrong"][:]; opts.insert(pos,q["correct"])
            q["opts"]=opts; q["ans"]=L[pos]
    return blocks

def hdr(title,sub):
    return f"# {title}\n\n*{sub} – {SUB}*\n\nNom : ______________________  Date : ____________  Score : ____ / ___\n\n"

def table(qs):
    out=["| N° | Rép | Explication |","| :--- | :--- | :------------------------------------------------------ |"]
    for i,q in enumerate(qs,1): out.append(f"| {i} | **{q['ans']}** | *{q['opts'][L.index(q['ans'])]}* – {q['expl']} |")
    return "\n".join(out)

def fix(s): return s.replace("------","……")  # blank marker as ellipsis? keep visual
def main():
    bl=parse()
    ex=[b for b in bl if b["kind"]=="EX"]; tx=[b for b in bl if b["kind"]=="TEXT"]; au=[b for b in bl if b["kind"]=="AUDIO"]
    corr=["# Corrigé – Present perfect\n"]
    names={}
    # series 1..5 and 7(translation)->6, mini-test
    series=[b for b in ex if not b["title"].startswith("8.")]
    mini=[b for b in ex if b["title"].startswith("8.")][0]
    for n,b in enumerate(series,1):
        title=re.sub(r"^\d+\.\s*","",b["title"])
        md=hdr(f"Série {n} : {title}",f"{len(b['qs'])} questions")+f"**Consigne :** {b['extra'][0]}\n\n"+build.qmd(b["qs"])
        fn=f"{n+1:02d}_Serie_{n}_{build.slug(title)}.docx"
        write_docx(md,OUT/fn)
        corr.append(f"\n## Série {n} : {title}\n"); corr.append(table(b["qs"]))
    # part 6
    p6=[t for t in tx if t["extra"][0]=="P6"]; p7=[t for t in tx if t["extra"][0]=="P7"]
    md=hdr("TOEIC Partie 6 : textes à compléter","2 textes, 8 questions")+"Choisissez le mot ou le groupe de mots qui complète chaque blanc.\n\n"
    for n,t in enumerate(p6,1):
        md+=f"## Texte {n} : {t['title']}\n\n"+"\n\n".join(t["body"])+"\n\n"+build.qmd(t["qs"])+"\n"
        corr.append(f"\n## Partie 6, texte {n} : {t['title']}\n"); corr.append(table(t["qs"]))
    write_docx(md,OUT/"08_TOEIC_Partie_6_Textes_a_trous.docx")
    md=hdr("TOEIC Partie 7 : compréhension écrite","2 textes, 10 questions")+"Lisez chaque texte, puis répondez. Temps conseillé : 1 minute par question.\n\n"
    for n,t in enumerate(p7,1):
        md+=f"## Texte {n} : {t['title']}\n\n"+"\n\n".join(t["body"])+"\n\n"+build.qmd(t["qs"])+"\n"
        corr.append(f"\n## Partie 7, texte {n} : {t['title']}\n"); corr.append(table(t["qs"]))
    write_docx(md,OUT/"09_Comprehension_ecrite_Partie_7.docx")
    # audio
    md=hdr("Compréhension orale","2 pistes audio")+"Écoutez chaque piste (MP3 joint), deux fois si besoin. Lisez les questions **avant** d'écouter.\n\n"
    for n,a in enumerate(au,1):
        md+=f"## Piste {n} : {a['title']}\n\n*Fichier : Piste_{n}.mp3*\n\n"+build.qmd(a["qs"])+"\n"
        corr.append(f"\n## Compréhension orale, piste {n} : {a['title']}\n"); corr.append(table(a["qs"]))
        corr.append(f"\n**Transcription, piste {n}**\n")
        for sp,t in a["audio"]: corr.append(f"- {t}" if sp=="N" else f"- **{sp}** : {t}")
    write_docx(md,OUT/"10_Comprehension_orale.docx")
    # mini-test
    md=hdr("Mini-test : 30 questions","20 minutes")+f"**Consigne :** {mini['extra'][0]}\n\n"+build.qmd(mini["qs"])
    write_docx(md,OUT/"11_Mini_test_30_questions.docx")
    corr.append("\n## Mini-test (30 questions)\n"); corr.append(table(mini["qs"]))
    corr.append("\n**Barème** : 27–30 : excellent (B2+) · 22–26 : solide (B1+) · 16–21 : à consolider · moins de 16 : refaire la fiche de cours et les séries 1 à 3.\n")
    write_docx("\n".join(corr)+"\n",OUT/"12_Corrige.docx")
    total=sum(len(b["qs"]) for b in bl)
    print("blocks",len(ex),len(tx),len(au),"questions",total,"mini",len(mini["qs"]))
    for b in bl:
        if b["qs"]: print(b["title"][:40],len(b["qs"]),"".join(q["ans"] for q in b["qs"]))
    if "--audio" in sys.argv:
        build.TTS=pathlib.Path.home()/"tts"
        for n,a in enumerate(au,1):
            tmp=OUT; 
            one=dict(a)
            import numpy as np, soundfile as sf
            from kokoro_onnx import Kokoro
            k=Kokoro(str(build.TTS/"kokoro-v1.0.onnx"),str(build.TTS/"voices-v1.0.bin"))
            vmap=dict(kv.split("=") for kv in a["extra"][0].split(","))
            speed=float(a["extra"][1]); ch=[]; sr=24000
            for sp,t in a["audio"]:
                v=vmap[sp]; s,sr=k.create(t,voice=v,speed=speed,lang="en-gb" if v.startswith("b") else "en-us")
                ch.append(s); ch.append(np.zeros(int(sr*0.9),dtype=np.float32))
            w=OUT/f"Piste_{n}.wav"; sf.write(str(w),np.concatenate(ch),sr)
            m=OUT/f"Piste_{n}.mp3"
            subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(w),"-b:a","96k",str(m)],check=True); w.unlink()
            print("audio",n,len(np.concatenate(ch))/sr/60)
main()
