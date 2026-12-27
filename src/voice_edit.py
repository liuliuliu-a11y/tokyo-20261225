"""Offline voice assembly. Keep untreated Qwen takes and work on copies."""
from worldgeo import *
from scipy import signal
from scipy.io import wavfile
import re
start=[.706,.712,.584,.67,.763,.669,.858,.737,.615,.568,.735,.805,.72,.763,.582,.678,.566,.578,.841]
S=48000
path=P/'audio';out=path/'clean';out.mkdir(exist_ok=True)
def db(db):return 10**(db*.05)
def srt(t):
 t=round(t*1000)
 return f'{t//3600000:02d}:{t//60000%60:02d}:{t//1000%60:02d},{t%1000:03d}'
def run():
 script=(path/'narration.tsv').read_text(encoding='utf-8-sig').splitlines();all=np.zeros(S*176,dtype='f')
 ss='';judgment=[]
 for i,item in enumerate(script):
  t,txt=item.split('\t');t=float(t)
  f=path/'voice'/f'{i+1:02d}.wav'
  sr,x=wavfile.read(f);x=x.astype('f')/2**31;x=x[int(sr*start[i]):]
  x=signal.resample_poly(x,S,sr)
  x=signal.sosfilt(signal.butter(3,72,'highpass',fs=S,output='sos'),x)
  # Moderate compression above the middle of the speech envelope.
  rms=np.sqrt(np.maximum(signal.sosfiltfilt(signal.butter(2,12,'lowpass',fs=S,output='sos'),x*x),0.000001))
  x*=np.maximum(1.0,rms/db(-20))**(-.42)
  rms=np.sqrt(signal.fftconvolve(x*x,np.ones(S//30)/(S//30),mode='same').clip(0))
  keep=np.where(rms>db(-51))[0]
  x=x[:keep[-1]+S//9];rms=rms[:len(x)]
  x*=db(-18.75)/max(.0001,np.sqrt(np.mean(x[rms>db(-38)]**2)))
  edge=round(.013*S)
  x[:edge]*=np.linspace(0,1,edge);x[-edge:]*=np.linspace(1,0,edge)
  x=np.tanh(x*1.07)/1.07
  wavfile.write(out/f'{i+1:02d}.wav',S,np.round(x*32766).astype('int16'))
  now=round(t*S);all[now:now+len(x)]+=x
  length=len(x)/S;duration=length+.174
  row=[t,round(t+duration,3),txt];judgment.append(row)
  ss+=f'{i+1}\n{srt(t)} --> {srt(t+duration)}\n{txt}\n\n'
  print(i+1,round(length,3),round(max(abs(x)),3),txt)
 wavfile.write(path/'narrator.wav',S,np.round(all*32767).astype('int16'))
 (path/'voice_edit.json').write_text(json.dumps(judgment,ensure_ascii=False,indent=2),encoding='utf-8')
 (path/'旁白.srt').write_text(ss,encoding='utf-8-sig')
if __name__=='__main__':run()

