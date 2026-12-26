import json,datetime as d
U=d.timezone.utc
def load(p): return {c[0]:c for c in json.load(open(p+'.json'))}
def run(p,wd,lo=None,hi=None,mn=0.0,look=5):
    m=D[p]; out=[]
    t=int(d.datetime(2018,1,1,tzinfo=U).timestamp()); end=max(m)
    while t+ (2+look)*86400<=end:
        dt=d.datetime.fromtimestamp(t,U)
        if dt.weekday()==wd and (lo is None or lo<=dt.year<=hi):
            a=m.get(t); b=m.get(t+48*3600)
            if a and b:
                s,e=a[3],b[3]; r=e/s-1
                if abs(r)>=mn:
                    w=[m[k] for k in range(t+48*3600,t+(48+24*look)*3600,3600) if k in m]
                    back=any((c[1]<=s if r>0 else c[2]>=s) for c in w)
                    out.append((dt.date().isoformat(),r,back))
        t+=86400
    return out
D={p:load(p) for p in('BTC-USD','ETH-USD','SOL-USD')}
n=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
for p in D:
  for lab,lo,hi in(('all',2018,2026),('2026',2026,2026)):
    for mn in(0,.02,.03,.05):
      r=[run(p,w,lo,hi,mn) for w in range(7)]
      f=lambda x:f"{sum(i[2] for i in x)}/{len(x)}={100*sum(i[2] for i in x)/max(1,len(x)):.0f}%"
      wk=r[5]; other=[i for w in(0,1,2,3) for i in r[w]] 
      print(p,lab,f'>={mn:.0%}','WEEKEND',f(wk),'weekday 2-day',f(other))
print('avg abs 2-day move 2026 / all')
for p in D:
  for lo in(2018,2026):
    g=lambda w:[abs(i[1]) for i in run(p,w,lo,2026)]
    a=g(5);b=[x for w in range(4) for x in g(w)]
    print(p,lo,f'weekend {100*sum(a)/len(a):.2f}% weekday2d {100*sum(b)/len(b):.2f}%')
w=run('BTC-USD',5,2026,2026); print('2026 BTC up',sum(i[1]>0 for i in w),'of',len(w)); print(sorted(w,key=lambda i:i[1])[:4],sorted(w,key=lambda i:i[1])[-4:])
for y in range(2018,2027):
    w=run('BTC-USD',5,y,y); print(y,len(w),sum(i[2] for i in w),f'{100*sum(i[2] for i in w)/len(w):.0f}%')
m=D['BTC-USD'];s=int(d.datetime(2026,12,26,tzinfo=U).timestamp());print('this wkend start',m[s][3],'last',m[max(m)][4])
