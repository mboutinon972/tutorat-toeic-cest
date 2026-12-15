import pathlib,subprocess,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
T=pathlib.Path.home()/"tts";kk=Kokoro(str(T/"kokoro-v1.0.onnx"),str(T/"voices-v1.0.bin"))
O=pathlib.Path("/home/claude/parts/out");TC=O/"test_complet"
A={2:"Part two. Question and response. You will hear a question or statement and three responses. Choose the best response.",
3:"Part three. Conversations. You will hear conversations between two people. Answer three questions about each conversation.",
4:"Part four. Talks. You will hear short talks given by a single speaker. Answer three questions about each talk."}
for n,t in A.items():
    s,_=kk.create(t,voice="af_heart",speed=0.95,lang="en-us");s=np.concatenate([np.zeros(24000*2,dtype=np.float32),s,np.zeros(24000*2,dtype=np.float32)])
    sf.write(f"/tmp/ann{n}.wav",s,24000)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"/tmp/ann{n}.wav","-b:a","96k",f"/tmp/ann{n}.mp3"],check=True)
fs=["/home/claude/part1/out/Partie_1_Serie_A.mp3","/tmp/ann2.mp3",O/"Partie_2.mp3","/tmp/ann3.mp3",O/"Partie_3.mp3","/tmp/ann4.mp3",O/"Partie_4.mp3"]
open("/tmp/list.txt","w").write("".join(f"file '{f}'\n" for f in fs))
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","/tmp/list.txt","-c:a","libmp3lame","-b:a","96k",str(TC/"Test_complet_Listening.mp3")],check=True)
print("done")
