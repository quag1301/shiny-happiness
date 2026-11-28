# usage: cut.py VOD QUALITY START DUR OUT [extra ffmpeg out args...]
import sys,os,urllib.request,subprocess,tempfile,concurrent.futures as cf
D=os.path.dirname(os.path.abspath(__file__))+'/nick'
vod,q,start,dur,out=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
extra=sys.argv[6:]
pls=[l.strip() for l in open(f'{D}/pl_{vod}.txt') if l.strip()]
pl=[p for p in pls if f'/{q}/' in p][0]
cache=f'{D}/m3u8cache_{vod}_{q}.m3u8'
if not os.path.exists(cache):
    tmpc=cache+'.%d'%os.getpid(); open(tmpc,'wb').write(urllib.request.urlopen(pl).read()); os.replace(tmpc,cache)
base=pl.rsplit('/',1)[0]
segs=[];t=0;d=None;init=None
for l in open(cache).read().splitlines():
    if l.startswith('#EXT-X-MAP:'): init=l.split('URI="')[1].split('"')[0]
    elif l.startswith('#EXTINF:'): d=float(l[8:].split(',')[0])
    elif l and not l.startswith('#'):
        segs.append((t,d,l,init)); t+=d
sel=[s for s in segs if s[0]+s[1]>start and s[0]<start+dur]
tmp=tempfile.mkdtemp(dir=D)
def get(i_s):
    i,s=i_s
    for name in [s[2], s[2].replace('-unmuted','-muted')]:
        for a in range(4):
            try:
                b=urllib.request.urlopen(base+'/'+name,timeout=30).read(); return i,b
            except Exception as e: err=e
    raise err
with cf.ThreadPoolExecutor(8) as ex:
    res=dict(ex.map(get,enumerate(sel)))
inits=sorted(set(x[3] for x in sel if x[3]))
initb={n:urllib.request.urlopen(base+'/'+n,timeout=30).read() for n in inits}
ts=f'{tmp}/all.mp4'
with open(ts,'wb') as f:
    last=None
    for i in range(len(sel)):
        if sel[i][3] and sel[i][3]!=last:
            f.write(initb[sel[i][3]]); last=sel[i][3]
        f.write(res[i])
off=start-sel[0][0]
cmd=['ffmpeg','-loglevel','error','-y','-ss',str(off),'-i',ts,'-t',str(dur)]+(extra or ['-c','copy'])+[out]
subprocess.run(cmd,check=True)
subprocess.run(['rm','-rf',tmp])
