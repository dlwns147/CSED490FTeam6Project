import json,numpy as np
O='results/raw/p2/out/p2repro/'; L={}
for n in ('rep_A1','rep_A2','rep_Breset','rep_Cseed'):
    j=json.load(open(O+n+'.json')); r=j['rows'][0]; L[n]=(np.load(O+n+'.act.npy'),r['ok'],r['t'])
def c(a,b):
    A,B=L[a][0],L[b][0]; m=min(len(A),len(B)); return f"{a} vs {b}: identical full action sequences {A.shape==B.shape and bool(np.array_equal(A,B))}; chunk0 equal {bool(np.array_equal(A[0],B[0]))}; max|diff| over common chunks {np.abs(A[:m]-B[:m]).max():.3g}; ok {L[a][1]}/{L[b][1]}; steps {L[a][2]}/{L[b][2]}"
print('\n'.join(c(a,b) for a,b in [('rep_A1','rep_A2'),('rep_A1','rep_Breset'),('rep_A1','rep_Cseed')]))
