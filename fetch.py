import urllib.request,json,time,datetime as d,sys
from concurrent.futures import ThreadPoolExecutor
def get(p):
    prod,s=p;e=s+300*3600
    f=lambda t:d.datetime.utcfromtimestamp(t).strftime('%Y-%m-%dT%H:%M:%SZ')
    u=f"https://api.exchange.coinbase.com/products/{prod}/candles?granularity=3600&start={f(s)}&end={f(e-3600)}"
    for i in range(6):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research'}),timeout=20))
        except Exception as x: time.sleep(1+i)
    print('FAIL',p); return []
for prod,y in(('BTC-USD',2018),('ETH-USD',2018),('SOL-USD',2022)):
    s=int(d.datetime(y,1,1,tzinfo=d.timezone.utc).timestamp());now=int(time.time())
    with ThreadPoolExecutor(6) as ex: r=list(ex.map(get,[(prod,t) for t in range(s,now,300*3600)]))
    m={c[0]:c for b in r for c in b}
    json.dump([m[k] for k in sorted(m)],open(prod+'.json','w')); print(prod,len(m),'expected',(now-s)//3600)
