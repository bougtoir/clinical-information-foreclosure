"""Synthetic check (not clinical data): a 5-sample median is many-to-one, so a threshold query is not a function of it."""
import statistics,itertools,json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
x1=[60,60,70,90,90]; x2=[70]*5
assert statistics.median(x1)==statistics.median(x2)==70
q=lambda x:max(x)>85
assert q(x1)!=q(x2)
# exhaustive small check: on a grid, count fibres of the median on which q is non-constant
grid=range(60,100,10); fib={}
for x in itertools.product(grid,repeat=5): fib.setdefault(statistics.median(x),set()).add(q(x))
nonconst=[m for m,v in fib.items() if len(v)>1]
res=dict(example=dict(x1=x1,x2=x2,median=70,q='max>85',q_x1=q(x1),q_x2=q(x2)),grid=list(grid),n_vectors=len(grid)**5,
 n_fibres=len(fib),fibres_where_q_nonconstant=sorted(nonconst),note='synthetic illustration only; not a clinical result')
json.dump(res,open(os.path.join(ROOT,'qc','synthetic_median_test.json'),'w'),indent=1); print('synthetic ok',res['fibres_where_q_nonconstant'])
