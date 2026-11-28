import sys; sys.path.insert(0,'.')
from edl import D
from ph import find,C
def resolve():
    out=[]
    for s in D:
        if 'card' in s: out.append(s); continue
        cid=s['cid']; ws=C[cid]['ws']
        a=s['a'] if isinstance(s['a'],float) else find(cid,s['a'],s.get('occ_a',0))[1]-ws-0.25
        b=s['b'] if isinstance(s['b'],float) else find(cid,s['b'],s.get('occ_b',0))[2]-ws+0.45
        caps=[]
        for c in s['caps']:
            disp,_,m=c.partition('|'); caps.append((disp, find(cid,m or disp)))
        out.append({**s,'vod':C[cid]['vod'],'A':ws+max(a,0),'B':ws+b,'capr':caps})
    return out
if __name__=='__main__':
    t=0
    for i,s in enumerate(resolve()):
        if 'card' in s: print(i,'CARD',s['card'],s.get('day','')); continue
        d=s['B']-s['A']; t+=d; print(i,f"c{s['cid']}",round(d,1),s['caps'][:1])
    print('total',round(t,1))
