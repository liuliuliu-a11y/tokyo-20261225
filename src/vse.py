"""Run inside Blender 4.5 with --app-template Video_Editing. VSE channels are independently editable."""
from pathlib import Path
import json,sys,os,bpy,math
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P/'src'))
from sequence import *
E=P/'edit'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
s=bpy.context.scene
def add_keys(obj,path,keys):
 for pos,val in keys:
  setattr(obj,path,val)
  obj.keyframe_insert(data_path=path,frame=pos)
def build(rough=False):
 bpy.context.preferences.filepaths.save_version=0
 s.name='灯火正盛时  /  2560 × 1600'
 r=s.render;r.resolution_x=2560;r.resolution_y=1600;r.resolution_percentage=100
 r.fps=25;r.fps_base=1.;r.use_sequencer=True;r.use_compositing=False
 s.frame_start=1;s.frame_end=4400
 s.view_settings.view_transform='Standard';s.view_settings.look='None'
 s.sequencer_colorspace_settings.name='sRGB'
 s.sync_mode='AUDIO_SYNC'
 r.image_settings.file_format='FFMPEG'
 r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264'
 r.ffmpeg.constant_rate_factor='PERC_LOSSLESS'
 r.ffmpeg.ffmpeg_preset='GOOD';r.ffmpeg.gopsize=25;r.ffmpeg.audio_codec='AAC';r.ffmpeg.audio_bitrate=320
 r.ffmpeg.audio_mixrate=48000;r.ffmpeg.audio_channels='STEREO'
 r.filepath=str(E/'preview'/'东京_剪辑输出_')
 r.use_file_extension=True
 editor=s.sequence_editor_create();seq=editor.strips
 for z in list(seq):seq.remove(z)
 for m in list(s.timeline_markers):s.timeline_markers.remove(m)
 for j,text in enumerate(['画面  ·  ProRes 4444','地名  ·  章节','题字  ·  取景','字幕  ·  旁白','素材署名','淡出','人声  VO','城市  FX','音乐  MX','备选  无旁白','备选  完整讲述','备选  无音乐讲述','备选  无音乐无旁白'],1):editor.channels[j].name=text
 for sh in SHOTS:
  src=master_path(sh)
  if not src.exists():
   if rough:continue
   raise FileNotFoundError(src)
  item=seq.new_movie(f'{sh.ix+1:02}  {sh.place}    /    {sh.name.split("+")[0]}',str(src),1,1+sh.start,fit_method='ORIGINAL')
  item.blend_type='REPLACE'
  item.color_tag='COLOR_05' if sh.ix<10 else ('COLOR_04' if sh.ix<20 else 'COLOR_06')
  item.select=False
  if item.frame_duration!=sh.num:raise RuntimeError((sh,item.frame_duration))
  s.timeline_markers.new(sh.place,frame=sh.start+1)
 for row in json.loads((E/'screen-graphics.json').read_text('utf8')):
  path=E/'screen-graphics'/row['file'];t=row['start']+1;end=row['stop']+1
  im=seq.new_image(row['label'],str(path),row['channel'],t,fit_method='ORIGINAL')
  if row['seq']:
   for l in range(2,row['seq']+1):im.elements.append(path.stem[:-3]+f'{l:03d}.png')
  im.frame_final_duration=end-t;im.alpha_mode='STRAIGHT';im.blend_type='ALPHA_OVER';im.select=False
  if im.frame_final_start!=t or im.frame_final_end!=end:raise RuntimeError(row)
  im.color_tag='COLOR_03' if row['channel']!=4 else 'COLOR_02'
  x,y=row['offset_x'],row['offset_y']
  im.transform.offset_x=x;im.transform.offset_y=y
  if row['dx']:add_keys(im.transform,'offset_x',[(t,x+row['dx']),(t+row['hold'],x)])
  if row['dy']:add_keys(im.transform,'offset_y',[(t,y-row['dy']),(t+row['hold'],y)])
  r0=row['rise'];r1=row['fall']
  if r0 or r1:
   keys=[]
   if r0:keys.extend([(t,0.),(t+r0,1.)])
   if r1:keys.extend([(end-r1,1.),(end,0.)])
   add_keys(im,'blend_alpha',keys)
 for j,(path,label) in enumerate([(E/'stems'/('Film-'+nm+'.wav'),label)for nm,label in zip(['VO','FX','MX'],['旁白  ·  电影版','现场录音与拟音','配乐  ·  真夜中のドア'])]+[(P/'audio'/('mix-'+nm+'.wav'),label)for nm,label in zip(['record','narrated','voice','city'],['原唱与城市声（无旁白）','完整旁白与伴奏','完整旁白与城市声（无音乐）','环境声与拟音（无音乐）'])]):
  q=seq.new_sound(label,str(path),7+j,1)
  if abs(q.frame_duration-4400)>1:raise RuntimeError((path,q.frame_duration))
  q.show_waveform=j<3
  if j>=3:
   q.mute=True
   q.color_tag='COLOR_08'
  else:q.color_tag=['COLOR_02','COLOR_04','COLOR_07'][j]
  q.select=False
 for name,f in [('六点',2122),('铁塔亮灯',2405),('唱针落下',3377)]:
  s.timeline_markers.new(name,frame=f+1)
 txt=bpy.data.texts.new('剪辑说明.txt')
 txt.write('《东京 · 灯火正盛时》\\n25 fps，2560 × 1600。时间线第 1 帧是影片的 00:00:00:00。\\n画面片段在 panel 文件夹中，单镜头三维工程在上一级 blend 目录。\\n第 7、8、9 轨是电影版分轨，默认开启。切换其他声音先将这三轨静音，再任选一条备选混音。电影版对白字幕在第 4 轨。\\n更换解说后，匹配的字幕时码见 audio 目录。无音乐版需注意替换片尾署名。\\n此项目用于本地编辑，原唱及伴奏未确认发布许可。请保留素材来源信息。'.replace('\\n','\n'))
 s.frame_set(1)
 for area in bpy.context.screen.areas:
  if area.type!='SEQUENCE_EDITOR':continue
  space=area.spaces.active;space.show_region_ui=False
  space.proxy_render_size='PROXY_50'
  if space.view_type=='PREVIEW':
   reg=next(z for z in area.regions if z.type=='PREVIEW')
   with bpy.context.temp_override(area=area,region=reg):bpy.ops.sequencer.view_all_preview()
  else:
   if hasattr(space,'show_region_channels'):space.show_region_channels=True
   reg=next(z for z in area.regions if z.type=='WINDOW')
   with bpy.context.temp_override(area=area,region=reg):bpy.ops.sequencer.view_all()
 path=P/'tmp'/'check-vse.blend'if rough else E/'灯火正盛时_剪辑.blend'
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=False,relative_remap=True)
 bpy.ops.file.make_paths_relative()
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=False)
 print('VSE',len(editor.strips_all),'strips, saved',path,flush=True)
def check(files):
 path=P/'tmp'/'check-vse.blend'if 'rough' in args else E/'灯火正盛时_剪辑.blend'
 bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
 sc=bpy.context.scene
 nmb=len(sc.sequence_editor.strips_all)
 missing=[]
 for a in sc.sequence_editor.strips_all:
  if a.type=='IMAGE':
   for item in a.elements:
    if not (Path(bpy.path.abspath(a.directory))/item.filename).is_file():missing.append(a.name)
  if a.type=='MOVIE' and not Path(bpy.path.abspath(a.filepath)).is_file():missing.append(a.name)
  if a.type=='SOUND' and not Path(bpy.path.abspath(a.sound.filepath)).is_file():missing.append(a.name)
 print('Opened',nmb,'strips. Missing',missing,flush=True)
 if missing:raise FileNotFoundError(missing)
 if 'rough' not in args:
  strips=list(sc.sequence_editor.strips_all)
  clips=sorted([strip for strip in strips if strip.type=='MOVIE'],key=lambda a:a.frame_final_start)
  assert [(v.frame_final_start,v.frame_final_duration)for v in clips]==[(s.start+1,s.num)for s in SHOTS]
  sounds=sorted([a for a in strips if a.type=='SOUND'],key=lambda a:a.channel)
  assert [q.mute for q in sounds]==[False,False,False,True,True,True,True]
  assert nmb==92 and sc.frame_start==1 and sc.frame_end==4400
  assert (sc.render.resolution_x,sc.render.resolution_y,sc.render.fps)==(2560,1600,25)
  audit={'movie':len(clips),'images':sum(q.type=='IMAGE'for q in strips),'audio':len(sounds),'strips':nmb,'missing':missing,'spots':files,'metadata':{'width':sc.render.resolution_x,'height':sc.render.resolution_y,'fps':sc.render.fps}}
  (P/'qa/checks/editor.json').write_text(json.dumps(audit,indent=2),encoding='utf8')
 sc.render.resolution_percentage=33
 sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=97
 for no in files:
  sc.frame_set(no+1)
  sc.render.filepath=str(P/'tmp'/f'vse_{no:04}.jpg')
  bpy.ops.render.render(write_still=True,scene=sc.name)
if 'verify'not in args:build('rough'in args)
if any(txt.isdigit() for txt in args) or 'verify'in args:check([int(x)for x in args if x.isdigit()])

