"""Batch edition of the local Qwen3-TTS male A preset, preserving the selected reference."""
from pathlib import Path
import os,sys,time
root=Path('D:/vscode/tools/qwen3-tts')
sys.path.insert(0,str(root))
import render as settings
P=Path(__file__).resolve().parents[1];out=P/'audio/voice';out.mkdir(exist_ok=True)
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',PYTHONUTF8='1',TOKENIZERS_PARALLELISM='false',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True')
import numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
print(torch.cuda.mem_get_info(),flush=True)
model=Qwen3TTSModel.from_pretrained(str(settings.BASE_MODEL),device_map='cuda:0',dtype=torch.bfloat16,attn_implementation='sdpa',local_files_only=True,use_safetensors=True)
reference,reference_rate=sf.read(settings.MALE_REFERENCE/'reference.wav',dtype='float32')
reference_text=(settings.MALE_REFERENCE/'reference.txt').read_text(encoding='utf-8-sig').strip()
lines=(P/'audio/narration.tsv').read_text(encoding='utf-8-sig').splitlines()
for n,item in enumerate(lines,1):
 if not item or (sys.argv[1:] and str(n)not in sys.argv):continue
 at,txt=item.split('\t')
 dst=out/f'{n:02d}.wav'
 if dst.exists():
  if dst.with_suffix('.txt').read_text(encoding='utf-8')==txt:continue
  raise ValueError(f'Check version before replacing {dst}')
 torch.manual_seed(int(os.environ.get('TOKYO_SEED',20261113)))
 started=time.time()
 with torch.no_grad():
  a,sr=model.generate_voice_clone(text=txt,language='Chinese',ref_audio=(reference,reference_rate),ref_text=reference_text,non_streaming_mode=True)
 v=np.array(a[0])
 assert v.ndim==1 and np.isfinite(v).all() and .001<np.max(abs(v))<=1.0
 sf.write(dst,v,sr,subtype='PCM_24')
 dst.with_suffix('.txt').write_text(txt,encoding='utf-8')
 print(n,at,txt,round(len(v)/sr,2),round(20*np.log10(np.max(abs(v))),2),'dB',round(time.time()-started,1),'s',round(torch.cuda.max_memory_allocated()/1024**2),'MB',flush=True)

