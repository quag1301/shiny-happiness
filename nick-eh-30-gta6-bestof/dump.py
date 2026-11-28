import json,sys
C=json.load(open('nick/clusters.json'))
for i in map(int,sys.argv[1:]):
    k=C[i]; r=json.load(open(f'nick/audio/c{i:03d}.json'))
    print(f"\n=== c{i} D{k['day']} ws={k['ws']} len={k['we']-k['ws']} views={k['views']} {k['titles'][:3]} clipstart={k.get('start')}")
    line=[];t0=None
    for w in r.get('words') or []:
        t=w['start']/1000
        if t0 is None: t0=t
        line.append(w['text'])
        if t-t0>7 or w['text'][-1:] in '.?!' and t-t0>3:
            print(f"{t0:6.1f} {' '.join(line)}"); line=[];t0=None
    if line: print(f"{t0:6.1f} {' '.join(line)}")
