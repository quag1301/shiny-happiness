import json,sys,re
C=json.load(open('nick/clusters.json'))
def norm(s): return re.sub(r'[^a-z0-9 ]','',s.lower())
def find(cid,phrase,occ=0):
    k=C[cid]; W=json.load(open(f'nick/audio/c{cid:03d}.json'))['words']
    toks=[norm(w['text']) for w in W]; p=norm(phrase).split()
    hits=[i for i in range(len(toks)-len(p)+1) if [t.strip() for t in toks[i:i+len(p)]]==p]
    if not hits: raise SystemExit(f'NOT FOUND c{cid}: {phrase}')
    i=hits[occ]; return k['vod'],k['ws']+W[i]['start']/1000,k['ws']+W[i+len(p)-1]['end']/1000
if __name__=='__main__':
    cid=int(sys.argv[1])
    for ph in sys.argv[2:]: print(ph,'->',find(cid,ph))
