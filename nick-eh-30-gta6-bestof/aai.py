import sys,os,json,time,urllib.request,concurrent.futures as cf
K=os.environ['ASSEMBLYAI_API_KEY']
H={"authorization":K}
def req(url,data=None,ct="application/json"):
    r=urllib.request.Request(url,data=data,headers={**H,"content-type":ct})
    return json.load(urllib.request.urlopen(r,timeout=120))
def run(path):
    out=path.rsplit('.',1)[0]+'.json'
    if os.path.exists(out): return path,'cached'
    up=req("https://api.assemblyai.com/v2/upload",open(path,'rb').read(),"application/octet-stream")["upload_url"]
    t=req("https://api.assemblyai.com/v2/transcript",json.dumps({"audio_url":up,"language_code":"en","disfluencies":True}).encode())
    while True:
        time.sleep(5)
        r=req(f"https://api.assemblyai.com/v2/transcript/{t['id']}")
        if r['status'] in('completed','error'): break
    json.dump(r,open(out,'w'))
    return path,r['status']+' '+str(r.get('error',''))
with cf.ThreadPoolExecutor(12) as ex:
    for p,s in ex.map(run,sys.argv[1:]): print(os.path.basename(p),s,flush=True)
