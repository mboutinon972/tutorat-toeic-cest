import sys,random,pathlib,subprocess
sys.path.insert(0,"/home/claude/pp")
import build
from build import write_docx
R=pathlib.Path("/home/claude/part1");IMG=R/"img";O=R/"out";O.mkdir(exist_ok=True)
IDS=[17781874,9034773,8297621,4487361,20008774,30729159,7255370,16898981,32222811,7841809,34670925,3182837,7782893,6474483,4971954,5481705,3777966,7651920]
# (correct, [w1,w2,w3], explication FR)
D=[
("He's typing on a laptop.",["He's answering the phone.","He's writing on a whiteboard.","He's turning off the lights."],"On voit les mains d'un homme sur le clavier d'un ordinateur portable."),
("A woman is pointing at a board.",["A woman is taking a photograph.","The audience is leaving the room.","Some people are sitting on the floor."],"Une femme présente devant un tableau, des personnes sont assises."),
("Two people are shaking hands.",["They are opening a window.","One of them is making a phone call.","They are moving a table."],"Deux personnes se serrent la main."),
("Two men are carrying boxes.",["A man is driving a forklift.","Some shelves are being painted.","The boxes are being loaded onto a truck."],"Deux hommes portent des cartons dans un entrepôt."),
("Passengers are waiting on a platform.",["People are buying tickets at a machine.","A man is cleaning the tracks.","Passengers are boarding a ship."],"Des voyageurs attendent sur un quai de gare."),
("A waiter is carrying some plates.",["A chef is cooking in a kitchen.","Customers are paying at the register.","A server is pouring water into glasses."],"Un serveur tient des assiettes dans un restaurant."),
("A man is reading a newspaper.",["A man is pouring a drink.","A man is using a computer.","A man is writing a letter."],"Un homme lit un journal, une tasse devant lui."),
("A worker is hanging from ropes.",["A worker is painting a fence.","Some people are climbing stairs.","A man is repairing a road."],"Un laveur de vitres est suspendu à des cordes devant un bâtiment vitré."),
("Some people are crossing the street.",["Some people are riding bicycles.","A crowd is gathered in a square.","A car is being washed."],"Des piétons traversent sur un passage piéton."),
("A woman is talking on the phone.",["A woman is typing on a keyboard.","A woman is watering some plants.","A woman is handing out papers."],"La femme tient un combiné téléphonique à l'oreille."),
("A man is standing outdoors wearing a helmet.",["A man is climbing a ladder.","A man is driving a truck.","A man is holding a shovel."],"Un homme en gilet orange et casque se tient debout dehors."),
("Some colleagues are sharing food at a table.",["A man is cooking pizza in an oven.","Some people are washing dishes.","A woman is delivering a package."],"Des collègues partagent une pizza autour d'une table."),
("Some people are working in a garden.",["A man is cutting the grass.","Some people are picking fruit from trees.","A woman is riding a tractor."],"Deux personnes jardinent, l'une tient un arrosoir."),
("A man is painting a wall.",["A man is hanging a picture.","A man is washing a window.","A man is cutting a board."],"Un homme peint un mur avec un rouleau à manche long."),
("A woman is looking at her phone.",["A woman is paying at a cash register.","A man is stocking the shelves.","A woman is carrying a basket."],"Une femme dans un supermarché regarde son téléphone, son chariot rempli devant elle."),
("Some people are waiting to get on a bus.",["A driver is repairing a bus.","Passengers are buying tickets from a machine.","Some people are crossing a bridge."],"Des personnes montent dans un bus, des sacs à la main."),
("A man in a suit is riding a bicycle.",["A man is locking a bicycle.","A man is repairing a wheel.","A man is crossing a bridge on foot."],"Un homme en costume pédale dans la rue."),
("Some colleagues are working at a table.",["A man is cleaning a table.","A woman is handing out documents.","Some people are leaving a room."],"Quatre collègues travaillent sur ordinateurs autour d'une table."),
]
rng=random.Random(11);base=[i%4 for i in range(18)]
while True:
    rng.shuffle(base)
    if all(base[i]!=base[i+1] for i in range(17)) and all(not(base[i]==base[i+1]==base[i+2]) for i in range(16)):break
items=[]
for (c,w,e),b in zip(D,base):
    o=w[:];o.insert(b,c);items.append(dict(opts=o,ans="ABCD"[b],c=c,expl=e))
SUB="Tutorat d'anglais – Test TOEIC par partie – Partie 1"
TIPS="\n## Avant de commencer : 5 réflexes\n\n1. **Regardez la photo 5 secondes** avant l'audio : personnes ? objets ? lieu ? action ?\n2. **Présent continu** pour les actions (*is carrying*, *are waiting*) ; **présent simple ou passif** pour un état (*boxes are stacked*).\n3. **Piège du son** : *ship / sheep*, *walk / work*, *light / right*. Écoutez le mot entier.\n4. **Éliminez** toute phrase qui décrit une action absente, un objet invisible ou un lieu faux.\n5. **Ne retenez pas** une phrase vraie « en général » : elle doit être vraie **sur cette photo**.\n\n| Pour décrire… | Vocabulaire utile |\n| :----------- | :---------------------- |\n| Actions | carry, point at, shake hands, wait, serve, read, type, hang |\n| Lieux | platform, warehouse, shelf, crosswalk, desk, table |\n| Objets | box, laptop, newspaper, phone, helmet, plate |\n\n"
md=f"# Partie 1 : photographies\n\n*{SUB}*\n\nNom : ______________________  Date : ____________  Score : ____ / 18 (3 séries de 6)\n\nPour chaque photo, vous entendez **quatre phrases** (A, B, C, D), une seule fois dans l'examen. Cochez la phrase qui décrit **le mieux** la photo. Fichiers audio : **Partie_1.mp3** (les 3 séries) ou **Partie_1_Serie_A/B/C.mp3**. Dans l'examen, la Partie 1 compte **6 photos** : faites une série à la fois.\n\n"+TIPS
for i,id_ in enumerate(IDS,1):
    md+=(f"# Série {'ABC'[(i-1)//6]}\n\n" if (i-1)%6==0 and i>1 else "")+f"## Photo {i}\n\n![]({IMG}/p{i:02d}.jpg){{width=9.5cm}}\n\nA ○   B ○   C ○   D ○\n\n"
write_docx(md,O/"Partie_1_Photographies.docx")
L="ABCD"
c=f"# Corrigé et transcriptions : Partie 1\n\n*{SUB}*\n\n| N° | Rép | Phrase correcte | Explication |\n| :--- | :--- | :-------------------------- | :----------------------- |\n"
for i,it in enumerate(items,1):c+=f"| {i} | **{it['ans']}** | {it['c']} | {it['expl']} |\n"
c+="\n## Transcription\n\n"
for i,it in enumerate(items,1):
    c+=f"**Photo {i}**\n\n"+"\n".join(f"- **{l}.** {o}" for l,o in zip(L,it['opts']))+"\n\n"
c+="\n## Crédits des photos\n\nPhotos libres de droits issues de Pexels (licence Pexels : usage libre, sans attribution obligatoire). Références : "+", ".join(f"photo {i} = pexels.com/photo/{n}/" for i,n in enumerate(IDS,1))+".\n"
p=O/"Partie_1_Corrige_et_transcriptions.docx";write_docx(c,p)
from docx import Document
from docx.shared import Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document(str(p));W=[1.2,1.4,6.2,7.4]
for t in d.tables:
    t.autofit=False
    for i,gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))):gc.set(qn("w:w"),str(int(W[i]*567)))
    for r in t.rows:
        for i,cc in enumerate(r.cells):cc.width=Cm(W[i])
    pr=t._tbl.tblPr
    for e in pr.findall(qn("w:tblW"))+pr.findall(qn("w:tblLayout")):pr.remove(e)
    w=OxmlElement("w:tblW");w.set(qn("w:w"),str(int(sum(W)*567)));w.set(qn("w:type"),"dxa");pr.append(w)
    l=OxmlElement("w:tblLayout");l.set(qn("w:type"),"fixed");pr.append(l)
d.save(str(p))
print("docs ok",[i['ans'] for i in items])
if "--audio" in sys.argv:
    import numpy as np,soundfile as sf
    from kokoro_onnx import Kokoro
    T=pathlib.Path.home()/"tts";kk=Kokoro(str(T/"kokoro-v1.0.onnx"),str(T/"voices-v1.0.bin"))
    def say(t,v):
        s_,sr=kk.create(t,voice=v,speed=0.95,lang="en-gb" if v.startswith("b") else "en-us");return s_
    z=lambda s_:np.zeros(int(24000*s_),dtype=np.float32)
    def save(name,ch):
        w=O/(name+".wav");sf.write(str(w),np.concatenate(ch),24000)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(w),"-b:a","96k",str(O/(name+".mp3"))],check=True);w.unlink();print(name,round(sum(len(x) for x in ch)/24000/60,2),flush=True)
    allch=[]
    for k,ser in enumerate("ABC"):
        ch=[say(f"Part one. Photographs. Series {ser}.","af_heart"),z(1.5)]
        for i in range(k*6,k*6+6):
            it=items[i];ch+=[say(f"Number {i+1}.","af_heart"),z(0.6)]
            v=["bf_emma","am_adam","bm_lewis"][i%3]
            for l,o in zip(L,it["opts"]):ch+=[say(f"{l}. {o}",v),z(0.9)]
            ch.append(z(4.0))
        save("Partie_1_Serie_"+ser,ch);allch+=ch
    save("Partie_1",allch)
import json;json.dump([it["ans"] for it in items],open(O/"p1_answers.json","w"))
