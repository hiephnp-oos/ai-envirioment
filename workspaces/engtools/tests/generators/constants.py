from serialize_reference import reference_json
# Moments of range from joint density of normal order statistics (min,max)
import numpy as np,json
from scipy.special import ndtr,gammaln
from scipy.integrate import simpson
x=np.linspace(-9,9,1201)
r=x[None,:]-x[:,None]
f=np.exp(-x*x/2)/np.sqrt(2*np.pi)
d=np.maximum(0,ndtr(x)[None,:]-ndtr(x)[:,None])
table={}
for n in range(2,11):
    w=n*(n-1)*np.outer(f,f)*d**(n-2)*(r>0)
    m,s=[simpson(simpson(w*r**i,x=x),x=x) for i in [1,2]]
    table[n]=[m,np.sqrt(s-m*m),np.sqrt(2/(n-1))*np.exp(gammaln(n/2)-gammaln((n-1)/2))]
open('tests/reference/constants.json','w').write(reference_json(table))
