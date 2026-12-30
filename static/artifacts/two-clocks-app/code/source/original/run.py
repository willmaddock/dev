import csv, numpy as np
from scipy.optimize import least_squares
import breath, standard as A, gupta as B

z,H,s = np.loadtxt("chronometers.csv", delimiter=",", skiprows=1, unpack=True)
print(f"points={len(z)}  age today: A={A.age(0):.2f}  B={B.age(0):.2f} Gyr")
print(f"z=10 age: A={A.age(10):.3f}  B={B.age(10):.3f} Gyr, B split zc,zt={B.split(10)}")
print("CMB z=1089 age:", A.age(1089), B.age(1089), B.split(1089))
for zz,zc_pub,d in [(0.11,0.088,439),(0.65,0.490,2339)]:
    print("check split", zz, round(B.split(zz)[0],3), "published", zc_pub)

chi = lambda m: float(np.sum(((np.array([m(v) for v in z])-H)/s)**2))
print("\nchi^2 on 32 points (lower is better)")
print(" A, Planck settings           ", round(chi(A.H),2))
print(" B, supernova settings, as is ", round(chi(B.H_obs),2))
print(" B, with (1+zt)^3 factor      ", round(chi(lambda v:B.H_obs(v,corrected=True)),2))

def fit(model, start):
    r = least_squares(lambda p:(np.array([model(v,*p) for v in z])-H)/s, start)
    return r.x.round(4), round(float(np.sum(r.fun**2)),2)
print("refit A (H0, Om):", fit(lambda v,h,o: A.H(v,h,o), [70,0.3]), "published 67.66, 0.328, 14.75")
print("refit B corrected (Hc, gamma):", fit(lambda v,h,g: B.H_obs(v,h,g,True), [55,0.8]), "published 52.68, 0.803, 15.86")
print("refit B uncorrected (Hc, gamma):", fit(lambda v,h,g: B.H_obs(v,h,g), [55,0.8]))

with open("breath_table.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["level","label","redshift","standard_age_Gyr","gupta_age_Gyr"])
    for (n,l),zz in zip(breath.levels(), breath.checkpoints()):
        w.writerow([n,l,f"{zz:.4g}",f"{A.age(zz):.5g}",f"{B.age(zz):.5g}"])
