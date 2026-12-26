import json,datetime as d,statistics as st
U=d.timezone.utc; m={c[0]:c for c in json.load(open('BTC-USD.json'))}
def r(wd,h,lo,touch_open=True):
    n=b=0;t=int(d.datetime(lo,1,1,h,tzinfo=U).timestamp())
    while t+7*86400<=max(m):
        if d.datetime.fromtimestamp(t,U).weekday() in wd and t in m and t+172800 in m:
            s,e=m[t][3],m[t+172800][3];up=e>s
            n+=1;b+=any((m[k][1]<=s if up else m[k][2]>=s) for k in range(t+172800,t+604800,3600) if k in m)
        t+=86400
    return b,n,round(100*b/n)
for h in(0,6,12,18,21): print('hour',h,'2026 weekend',r([5] if h<12 else [4],h,2026),'weekday Mon-Thu start',r([0,1,2,3] if h<12 else [0,1,2],h,2026),'| 2018+',r([5] if h<12 else [4],h,2018),r([0,1,2,3] if h<12 else [0,1,2],h,2018))
print('by start day 2026 h0',{i:r([i],0,2026) for i in range(7)});print('2018+',{i:r([i],0,2018) for i in range(7)})
