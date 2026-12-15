import re,sys,random,pathlib,subprocess
sys.path.insert(0,"/home/claude/pp");sys.path.insert(0,"/home/claude/pieges")
import build
from build import write_docx,L
from build_topic import table,fixw
ROOT=pathlib.Path("/home/claude/pieges")
MAP={"prepositions":"Piege_1_Prepositions","modaux":"Piege_2_Modaux","conditionnels":"Piege_3_Conditionnels","passif":"Piege_4_Passif","connecteurs":"Piege_5_Mots_de_liaison"}
NAME={"prepositions":"Les prépositions","modaux":"Les modaux","conditionnels":"Les conditionnels (if)","passif":"Le passif","connecteurs":"Les mots de liaison"}
D={};key=None
for raw in open(ROOT/"src/audio_all.txt",encoding="utf-8").read().splitlines():
    if raw.startswith("#KEY"):key=raw.split()[1];continue
    if raw.startswith("AUDIO"):
        p=[x.strip() for x in raw[6:].split("|")];D[key]=dict(title=p[0],vm=dict(kv.split("=") for kv in p[1].split(",")),speed=float(p[2]),lines=[],qs=[]);continue
    if raw.startswith("QQ "):
        p=[x.strip() for x in raw[3:].split("|")];D[key]["qs"].append(dict(stem=p[0],c=p[1],w=p[2:5],expl=p[5]));continue
    if raw.strip():
        sp,t=raw.split(":",1);D[key]["lines"].append((sp.strip(),t.strip()))
for k,(key,a) in enumerate(D.items()):
    rng=random.Random(900+k);n=len(a["qs"]);base=[i%4 for i in range(n)]
    while True:
        rng.shuffle(base)
        if all(base[i]!=base[i+1] for i in range(n-1)):break
    for i,q in enumerate(a["qs"]):
        o=q["w"][:];o.insert(base[i],q["c"]);q["opts"]=o;q["ans"]=L[base[i]]
    O=ROOT/"out"/MAP[key];SUB=f"Tutorat d'anglais – Point piège : {NAME[key]} – niveau B1"
    write_docx(f"# Compréhension orale : {a['title']}\n\n*{SUB}*\n\nNom : ______________________  Date : ____________  Score : ____ / 6\n\nÉcoutez la piste (fichier **Piste_{key}.mp3**), deux fois si besoin. Lisez les questions **avant** d'écouter.\n\n"+build.qmd(a["qs"]),O/"09_Comprehension_orale.docx")
    c=[f"# Corrigé et transcription : {a['title']}\n",table(a["qs"]),"\n**Transcription**\n"]
    for sp,t in a["lines"]:c.append(f"- {t}" if sp=="N" else f"- **{sp}** : {t}")
    p=O/"10_Corrige_oral_et_transcription.docx";write_docx("\n".join(c)+"\n",p);fixw(p)
if len(sys.argv)>1 and sys.argv[1]=="--audio":
    import numpy as np,soundfile as sf
    from kokoro_onnx import Kokoro
    T=pathlib.Path.home()/"tts";kk=Kokoro(str(T/"kokoro-v1.0.onnx"),str(T/"voices-v1.0.bin"))
    for key,a in D.items():
        ch=[];sr=24000
        for sp,t in a["lines"]:
            v=a["vm"][sp];s,sr=kk.create(t,voice=v,speed=a["speed"],lang="en-gb" if v.startswith("b") else "en-us");ch.append(s);ch.append(np.zeros(int(sr*0.9),dtype=np.float32))
        O=ROOT/"out"/MAP[key];w=O/f"Piste_{key}.wav";sf.write(str(w),np.concatenate(ch),sr)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(w),"-b:a","96k",str(O/f"Piste_{key}.mp3")],check=True);w.unlink()
        print(key,round(len(np.concatenate(ch))/sr/60,2),flush=True)
