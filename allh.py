exec(open('sens.py').read().split("for h in(0")[0])
x={h:r([5] if h<12 else [4],h,2026) for h in range(24)};print(x);print(min(v[0] for v in x.values()),max(v[0] for v in x.values()))
w={h:r([0,1,2,3] if h<12 else [0,1,2],h,2026)[2] for h in range(24)};print(min(w.values()),max(w.values()))
