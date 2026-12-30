import numpy as np, gupta as B
from scipy.integrate import quad
from scipy.optimize import least_squares
for hc,g in [(53.52,0.8125),(59.51,0.7997)]:
    n=977.79*quad(lambda a:1/(a*B.H_exp(1/a-1,hc,g)),1e-8,1)[0]
    print("numeric",round(n,2),"analytic",round(B.age(0,hc,g),2))
D=np.loadtxt("chronometers.csv",delimiter=",",skiprows=1)
ages=[]
for k in range(len(D)):
    z,H,s=np.delete(D,k,0).T
    r=least_squares(lambda p:(np.array([B.H_obs(v,*p,True) for v in z])-H)/s,[53.5,0.8125])
    ages.append(B.age(0,*r.x))
print("leave-one-out age range",round(min(ages),1),round(max(ages),1))
