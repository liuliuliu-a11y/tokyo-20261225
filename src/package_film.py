"""Package the local viewing files and write an evidence-based technical report. Nothing is uploaded."""
from deliver import *
from qc import Q
from verify_release import sections
from PIL import Image
def write_new(file,text):
 if file.exists() and file.read_text('utf-8-sig')==text:return
 if file.exists() and '--replace'not in sys.argv:raise FileExistsError(file)
 file.write_text(text,encoding='utf-8-sig')
def stamp(ms):return f'{ms//60000:02d}:{ms//1000%60:02d}.{ms//10%100:02d}'
def info():
 ch=sections(E/'chapters.ffmeta',176)
 if len(ch)!=14:raise ValueError('chapters')
 rows=['东京 · 灯火正盛时','昭和末年 × 今日东京','',
 '建议先看「电影版_2560x1600」。时长 2 分 56 秒，每秒 25 帧，16∶10 满屏。普通宽屏可选「满屏横版_1080p」。',
 '开场展示从地图到东京街景的建模过程。00:35.60 从东京湾日出开始，接下来沿隅田川、浅草、银座和新宿走入住宅街。',
 '影片把昭和末期繁华的想象放进今天的城市天际线。街景、人物、交通与室内均有艺术化处理。','',
 '怎样选择声音','电影版使用松原美纪原唱、七句中文旁白和城市声响。主片与普通横版的旁白字幕已压入画面。','',
 '「可选版本」里有四个可直接播放的 1080p 版本。',
 '  原唱无旁白            只听原唱和城市。',
 '  完整旁白与伴奏        十九句中文讲述，配器乐伴奏和城市声。',
 '  旁白与城市声          十九句中文讲述，保留城市声，没有音乐。',
 '  纯城市声              只听街道、电车、人群、唱针、风和水声。','',
 '另有多音轨版，2560 × 1600，HEVC 10 位。可在支持的播放器中选择以上五条音轨。',
 '字幕 1 对应电影版，字幕 2 对应十九句中文讲述。只听原唱或环境时可关闭对白字幕。',
 '地点印章和片名在各版均保留。如果播放器无法解码 HEVC，直接使用电影版即可。','',
 '章节']
 rows.extend(f'  {stamp(a)}    {t}'for a,b,t in ch)
 rows+=['','图册中的数字表示每个镜头在影片中的开始时间，单位为分、秒。','',
 '声音和资料',
 '音乐为松原みき《真夜中のドア〜Stay With Me》。本片剪自本机已有音轨，配乐版与伴奏版的公开使用许可尚未确认。影片仅作本地交付，未对外发布。',
 '中文合成旁白使用本机 Qwen3-TTS 男声 A。环境声包含効果音ラボ录音、AnyAudio 拟音与程序合成音效。',
 '国土交通省 Project PLATEAU「3D都市モデル 東京都・各区（2025年度）」、PLATEAU-Ortho 2023，经裁切、建模、重新着色和照明。https://www.mlit.go.jp/plateau/    https://creativecommons.org/licenses/by/4.0/',
 'OpenFreeMap © OpenMapTiles · Data from OpenStreetMap © OpenStreetMap contributors    https://www.openstreetmap.org/copyright',
 '地形使用 Mapzen / USGS / NOAA。天空使用 Poly Haven CC0 环境光。',
 '详细来源请看图册内的「素材与署名.md」。',
 '','本地工程位置',str(P/'edit'/'灯火正盛时_剪辑.blend'),str(P/'README.md')]
 write_new(O/'影片说明.txt','\n'.join(rows)+'\n')
 dest=O/'图册';dest.mkdir(exist_ok=True,parents=True)
 notes=(E/'资料来源.md').read_text('utf-8-sig')
 for short in ('参考片与东京版.md','录音来源.tsv','声音事件.tsv'):
  notes=notes.replace(']('+short+')','](../../../projects/'+P.name+'/edit/'+short+')')
 write_new(dest/'素材与署名.md',notes)
 badges=P/'qa/东京二十四景_分镜索引.png'
 out=dest/badges.name
 if not out.exists():shutil.copy2(badges,out)
def read(f):return json.loads(f.read_text(encoding='utf-8-sig'))
def report():
 src=read(Q/'render-source.json')
 assert len(src)==37 and not any(r['missing']or r['invalid']for r in src)
 assets=read(Q/'blender-sources.json')
 assert len(assets)==38 and not any(d['missing']for d in assets.values())
 master=[master_path(s) for s in SHOTS]
 assert all(p.is_file()for p in master)
 mframes=sum(read(Q/(p.stem+'.json'))['decode_count']for p in master)
 assert mframes==4400
 vse=read(Q/'editor.json')
 assert vse['strips']==92 and not vse['missing']
 vmix=read(Q/'editor-audio.json')
 stills=read(Q/'editor-stills.json')
 assert len(stills)==len(vse['spots'])and min(vmix['stereo_correlation'])>.9999
 chapter=sections(E/'chapters.ffmeta',176)
 report=['# 东京 · 灯火正盛时　成片检查','','## 时间线及素材','',
  f"- 拍摄清单含 {len(src)} 组底片、{sum(r['frames']for r in src):,} 张有效 OpenEXR。另有一份初版晴空塔工程留作比较。",
  f"- 使用 Blender 后台复开了 {len(assets)} 个场景，检查摄影机、画面速率、链接素材与图像序列。未发现缺失。",
  f"- 调色母版 {len(master)} 段，总计 {mframes:,} 帧，含取景器合成、日夜曝光与黑场。主片按 25 帧每秒播放，时长 176 秒。",
  f"- 主剪辑工程复开后有 {vse['strips']} 条素材，画面、透明图层、电影版分轨与备选混音均可定位。",
  f"- 另从剪辑工程渲出 {len(stills)} 个时间点的画面与主片对照。将剪辑工程全长混音导出，在 12 kHz 比较左右声道，与电影版混音的最低相关系数超过 0.9999。",
  f"- 每版含 {len(chapter)} 个具名章节。34 段画面的起点都有关键帧。已逐包核对显示时码，帧间隔为 40 毫秒。",'',
  '## 文件、音轨与图像','','| 文件 | 大小 | 格式 | 完整解码 | 音轨 | 响度（LUFS） | 真峰值（dBTP） |','| --- | ---: | --- | ---: | ---: | --- | --- |']
 warnings=[];points={}
 reviewed=read(Q/'reviewed-transitions.json')
 hashes=[];mincorr=1
 for key,f in VERSIONS.items():
  val=read(Q/(f.stem+'-mux.json'));q=read(Q/(f.stem+'.json'))
  assert f.stat().st_size==val['bytes'] and q['decode_count']==4400
  assert all(f.stat().st_mtime<=t.stat().st_mtime for t in [Q/(f.stem+'-mux.json'),Q/(f.stem+'.json')])
  assert len(q['shot_checks'])==34 and val['chapter_count']==14
  if key=='cinema':assert val['captions']==[7,19]
  meters=q['sound_checks'];m=len(meters);loud=' / '.join(str(v['integrated_LUFS'])for v in meters);peaks=' / '.join(str(v['true_peak_dBTP'])for v in meters)
  fmt='HEVC Main 10' if val['codec']=='hevc' else 'H.264'
  report.append(f"| {f.stem} | {f.stat().st_size/1024**2:.1f} MiB | {val['width']} × {val['height']} {fmt} | {q['decode_count']} | {m} | {loud} | {peaks} |")
  for z in val['mix']:mincorr=min(mincorr,*z['stereo_correlation'])
  for flag in ('unexpected_dark','changes_to_review','green_areas'):
   if q[flag]:
    for v in q[flag]:
     frame_no=v[0] if isinstance(v,list)else v
     reason=next((r['note']for r in reviewed if flag==r['category'] and r['lo']<=frame_no<=r['hi']),None)
     if reason:points.setdefault(reason,set()).add(int(frame_no))
     else:warnings.append(f'- {key} {flag} {v}')
  hashes.append(val['sha256']+'  '+str(f.relative_to(O)))
 report+=['',f'所有音轨均为 48 kHz 双声道 AAC。将各轨源混音与解码后的音频对齐并重采样至 12 kHz，左右声道最低相关系数为 {mincorr:.5f}。多音轨版两组可选字幕回读后分别为 7、19 句，逐句文字和起止时码均与源字幕一致。','','## 图像巡检','',
 '完整解码每个文件。以缩小采样帧检查意外黑场、大面积绿幕残留及镜头内部的异常变化。正常黑场位于开篇与正片衔接处，片尾向黑色淡出。已保留每段的首尾和中段样帧。']
 if points:report.extend(['','下列时刻曾触发检测阈值，已与实际镜头逐项核对。帧号从零开始。','']+[(f'- 第 {min(frames)} 帧　{why}' if len(frames)==1 else f'- 第 {min(frames)} 至 {max(frames)} 帧　{why}')for why,frames in sorted(points.items(),key=lambda z:min(z[1]))])
 if warnings:raise ValueError(('Unreviewed flags',warnings[:10]))
 report+=['','检查中没有发现意外黑帧、异常跳变或残留绿幕。']
 report+=['','## 复核记录','','切点、亮度、抽帧与响度见 checks 内各版同名的 JSON 文件和检查图。含有 mux 的记录保存音轨对齐、字幕数量、包时码与文件摘要。']
 write_new(P/'qa'/'成片检查.md','\n'.join(report)+'\n')
 write_new(P/'qa'/'校验值.sha256','\n'.join(hashes)+'\n')
 print('Packets verified, lowest audio corr',mincorr,'flags',warnings[:3])
if __name__=='__main__':
 if 'info' in sys.argv:info()
 else:report();info()
