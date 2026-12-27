"""Render the compact Foley elements as discrete takes on this workstation."""
from pathlib import Path
import subprocess,json,os
P=Path(__file__).resolve().parents[1]
engine=os.environ.get('ANYAUDIO_JS','D:/vscode/tools/anyaudio-codex/anyaudio.mjs')
for i,name in enumerate(('key-click','cut-noise','filter-snap','fret-noise','scratch','interference','windchime')):
 wav='audio/anyaudio/'+name+'.wav'
 J=P/wav;J.parent.mkdir(exist_ok=True)
 if J.is_file():continue
 param=J.with_suffix('.json')
 d={'items':[{'preset':name,'start':0,'gainDb':-2,'durationSec':2.25 if i==6 else .75,'seed':180+i}],'sampleRate':48000,'peakDb':-6,'durationSec':2.75 if i==6 else 1.0,'output':wav}
 param.write_text(json.dumps(d,indent=2),encoding='utf-8')
 txt=subprocess.check_output(['node',engine,'sfx','--workspace',str(P),'--input',str(param)],cwd=P,encoding='utf8')
 print(name,json.loads(txt).get('rmsDb'))

