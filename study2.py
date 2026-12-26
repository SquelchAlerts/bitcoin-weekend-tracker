import json,datetime as d,random,statistics as st
exec(open('study.py').read().split("n=['Mon'")[0])
m=D['BTC-USD']
def detail(wd,lo,hi,mn=0):
    o=[]
    for day,r,b in run('BTC-USD',wd,lo,hi,mn):
        t=int(d.datetime.fromisoformat(day).replace(tzinfo=U).timestamp()); s=m[t][3]; e=m[t+172800][3]
        worst=0;hrs=None
        for k in range(t+172800,t+172800+432000,3600):
            c=m.get(k)
            if not c: continue
            adv=(c[2]/e-1) if r>0 else (1-c[1]/e)
            worst=max(worst,adv)
            if (c[1]<=s if r>0 else c[2]>=s): hrs=(k-t-172800)//3600;break
        o.append((day,r,b,worst,hrs))
    return o
for lo,mn in((2026,0),(2018,0),(2026,.02),(2018,.02)):
    x=detail(5,lo,2026,mn);b=[i for i in x if i[2]]
    print(lo,mn,len(b),len(x),'median hrs',st.median(i[4] for i in b),'within24h',sum(i[4]<24 for i in b),'median further run before return %.2f'%(100*st.median(i[3] for i in b)),'>=2% further',sum(i[3]>=.02 for i in b),'not back median worst %.2f'%(100*st.median(i[3] for i in x if not i[2])))
print('2026 not back',[(i[0],round(100*i[1],2)) for i in detail(5,2026,2026) if not i[2]])
print('last 6',[(i[0],round(100*i[1],2),i[2],i[4]) for i in detail(5,2026,2026)][-6:])
# size+following-vol matched: rescale r by realised vol over next 5 days
def norm(wd,lo):
    o=[]
    for day,r,b in run('BTC-USD',wd,lo,2026):
        t=int(d.datetime.fromisoformat(day).replace(tzinfo=U).timestamp())
        c=[m[k][4] for k in range(t+172800,t+172800+432000,3600) if k in m]
        v=(sum((c[i]/c[i-1]-1)**2 for i in range(1,len(c))))**.5
        o.append((abs(r)/v,b))
    return o
for lo in(2018,2026):
  W=norm(5,lo);O=[x for w in range(4) for x in norm(w,lo)]
  exp=0
  for a,b in W:
      nn=sorted(O,key=lambda q:abs(q[0]-a))[:40]; exp+=sum(q[1] for q in nn)/len(nn)
  print(lo,'weekend back %.1f%%'%(100*sum(b for _,b in W)/len(W)),'expected for weekday moves of same size relative to next-5-day volatility %.1f%%'%(100*exp/len(W)))
