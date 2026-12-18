import numpy as np,sys
a,b=np.load(sys.argv[1]),np.load(sys.argv[2])
for k in a.files:
    d=np.abs(a[k].astype(int)-b[k].astype(int)); print(k,a[k].shape,'max abs diff',int(d.max()),'mean abs diff',round(float(d.mean()),4),'frac px differing',round(float((d>0).mean()),4))
