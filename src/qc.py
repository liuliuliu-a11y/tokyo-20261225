"""Offline QC: count, colour metadata, luminance/hue, full timeline decode, discontinuities and sound."""
from online import *
from scipy.signal import find_peaks
import re,csv,sys,math
Q=P/'qa'/'checks';Q.mkdir(exist_ok=True,parents=True)
def sound(file,stream=0):
 cmd=['ffmpeg','-hide_banner','-nostdin','-nostats','-xerror','-i',str(file),'-map',f'0:a:{stream}','-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-']
 r=subprocess.run(cmd,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,creationflags=PRI)
 log=r.stderr.decode('utf8',errors='replace')
 if r.returncode!=0:raise ValueError(log[-490:])
 last=log.split('Summary:')[-1]
 def value(k):return float(re.search(k+r':\s+(-?[\d.]+)',last).group(1))
 return {'integrated_LUFS':value('I'),'range_LU':value('LRA'),'true_peak_dBTP':value('Peak')}
def slides(file,w=384,section=None):
 specs=meta(file);v=next(q for q in specs if q['codec_type']=='video')
 h=round(v['height']/v['width']*w)
 ff=subprocess.Popen(['ffmpeg','-v','error','-xerror','-nostdin','-threads','4','-i',str(file),'-map','0:v:0','-filter_threads','2','-vf',f'scale={w}:{h}:flags=area:in_color_matrix=bt709','-pix_fmt','bgr24','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE,bufsize=2**19,creationflags=PRI)
 n=w*h*3;idx=0
 try:
  while 1:
   raw=ff.stdout.read(n)
   if not len(raw):break
   if len(raw)!=n:raise EOFError((file,idx))
   frame=np.frombuffer(raw,np.uint8).reshape(h,w,3)
   yield idx,frame
   idx+=1
  ff.stdout.close()
  if ff.wait():raise RuntimeError('could not decode '+str(file))
 finally:
  if ff.poll() is None:ff.kill();ff.wait()
 if idx!=int(v['nb_frames']):raise ValueError((file,idx,v['nb_frames']))
def sheet(groups,page,w=352,nc=4,top=18):
 masks=[];first=next(iter(groups.values()))
 h=round(w*first.shape[0]/first.shape[1])
 for caption,frame in groups.items():
  p=np.full((h+top,w,3),11,'uint8')
  p[top:]=cv2.resize(frame,(w,h),interpolation=cv2.INTER_AREA)
  if top>0:cv2.putText(p,caption,(8,top-4),cv2.FONT_HERSHEY_SIMPLEX,.41,(169,207,235),1,cv2.LINE_AA)
  masks.append(p)
 masks.extend([np.zeros_like(masks[0])]*((-len(masks))%nc))
 image=np.vstack([np.hstack(masks[j:j+nc])for j in range(0,len(masks),nc)])
 cv2.imwrite(str(page),image,[1,95])
def video_qc(file,start=0,width=400,seq=False,check_color=True):
 label=file.stem;info=meta(file)
 v=next(t for t in info if t['codec_type']=='video')
 n=int(v['nb_frames']);previous=None
 if v['r_frame_rate']!='25/1':raise ValueError(v)
 want=SHOTS if seq else [loc(start)[0]]
 blocks={z.ix:[] for z in want}
 full=n==4400
 picks={}
 flag=[];gathers=[];mattes=[];greens=[]
 for i,frame in slides(file,width):
  f=start+i;sh,j=loc(f)
  gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
  diff=cv2.absdiff(gray,previous) if previous is not None else np.zeros_like(gray)
  previous=gray
  mu=np.mean(gray);sdev=np.std(gray)
  diffmean=np.mean(diff)
  hot=np.mean(gray>=252)
  green=np.mean((frame[:,:,1]>163)&(frame[:,:,0]<102)&(frame[:,:,2]<84))
  if green>.04:greens.append([f,round(float(green),4)])
  if (mu<2.15 and sdev<6.):mattes.append(f)
  if sh.ix not in blocks:blocks[sh.ix]=[]
  blocks[sh.ix].append((float(f),mu,sdev,diffmean,hot,green))
  if j in {1,round(.165*sh.num),round(.39*sh.num),round(.6*sh.num),round(.824*sh.num),sh.num}:
   picks[f'{f//1500:02d}:{f//25%60:02d}:{f%25:02d}   shot {sh.ix+1:02}  /  {j:03d}']=frame.copy()
 aa={}
 for si,r in blocks.items():
  if not len(r):continue
  b=np.asarray(r,'d')
  if len(b)<2:continue
  dif=b[1:,3];delta=np.diff(b[:,1]);mx=int(np.argmax(dif));nearzero=(dif<.113)
  inf={'frames':len(b),'mean_avg':round(float(b[:,1].mean()),3),'min_luma':round(float(b[:,1].min()),2),'max_luma':round(float(b[:,1].max()),2),'max_diff':round(float(dif[mx]),3),'largest_change_frame':int(b[mx+1,0]),'mean_diff':round(float(dif.mean()),3),'peak_hot_percent':round(float(b[:,4].max()*100),3),'near_static_pairs':int(nearzero.sum())}
  if si!=9:
   for x in np.where((dif>max(10.3,6*np.median(dif)))|(abs(delta)>18.)|(dif<.03))[0]:
    f=int(b[x+1,0])
    if (f in [891,4399,4398,4397]) or (f>4386 and dif[x]<.03):continue
    flag.append([f,round(float(dif[x]),2),round(float(delta[x]),2)])
  aa[str(si+1)]=inf
 if check_color and not all(v.get(k)=='bt709' for k in ('color_space','color_primaries','color_transfer')):raise ValueError('metadata '+str(v))
 if full:
  if len(aa)!=34:raise ValueError('shot count')
  for ix,s in enumerate(SHOTS):
   if aa[str(ix+1)]['frames']!=s.num:raise ValueError(ix)
 sound_checks=[]
 if len(info)>1:
  for i,q in enumerate([q for q in info if q['codec_type']=='audio']):
   sound_checks.append(sound(file,i))
 notes={'file':str(file),'streams':info,'decode_count':n,'shot_checks':aa,'dark_frames':mattes,'unexpected_dark':[p for p in mattes if not(877<=p<=892 or p>=4391)],'changes_to_review':flag,'green_areas':greens,'sound_checks':sound_checks}
 (Q/(label+'.json')).write_text(json.dumps(notes,ensure_ascii=False,indent=2,default=float),encoding='utf8')
 if picks:
  if not full:sheet(picks,Q/(label+'.jpg'),w=400,nc=3)
  else:
   for pg in range(0,34,7):
    g=dict(list(picks.items())[pg*6:pg*6+42])
    sheet(g,Q/(label+f'-{pg+1:02d}.jpg'),w=318,nc=6)
 print(label,'decoded',n,'unexpected dark',notes['unexpected_dark'][:4],'green',len(greens),'cuts',len(flag),flag[:4],sound_checks,flush=True)
 return notes
def master_qc(nolist=False,idx=None):
 for s in SHOTS:
  f=master_path(s)
  if not f.exists() or idx and s.ix not in idx:continue
  log=Q/(f.stem+'.json')
  if not nolist and log.exists()and log.stat().st_mtime>f.stat().st_mtime:continue
  video_qc(f,s.start)
def sounds():
 out={}
 for f in sorted((P/'audio').glob('mix-*.wav')):
  out[f.stem]=sound(f);print(f.name,out[f.stem],flush=True)
 (Q/'stereo-buses.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='audio':sounds()
 elif mode=='master':master_qc(False,[int(t)for t in sys.argv[2:]])
 elif mode=='all':master_qc(True)
 elif mode=='final':
  for file in sys.argv[2:]:video_qc(Path(file),0,480,seq=True)
 elif mode=='excerpt':video_qc(P/'qa'/'从六点的银座到东京塔亮灯_正片试剪.mp4',2040,400,check_color=False)

