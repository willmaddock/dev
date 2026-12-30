"""Real executable presentation walkthrough; original modules are unchanged."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "original"))
import breath, standard as A, gupta as B

z,H,s = np.loadtxt(ROOT/"original"/"chronometers.csv",
                   delimiter=",", skiprows=1, unpack=True)
assert len(z) == 32
print("51 symbol checkpoints:", len(breath.levels()))
for (name,label), zz in zip(breath.levels(), breath.checkpoints()):
    print(name, label, f"z={zz:.4g}", f"A={A.age(zz):.5g}", f"B={B.age(zz):.5g}")

def chi(model):
    pred = np.array([model(v) for v in z])
    return np.sum(((pred-H)/s)**2)

def fit(model, start):
    return least_squares(lambda p:
        (np.array([model(v,*p) for v in z])-H)/s, start)

corrected = lambda v,h,g: B.H_obs(v,h,g,True)
ra = fit(A.H, [70, .3])
rb = fit(corrected, [55, .8])
ru = fit(B.H_obs, [55, .8])
print("fixed:", chi(A.H), chi(B.H_obs), chi(lambda v: B.H_obs(v,corrected=True)))
print("refits (standard, corrected Gupta, uncorrected Gupta):", np.sum(ra.fun**2), np.sum(rb.fun**2), np.sum(ru.fun**2))
print("Ages z=0:", A.age(0), B.age(0))
print("Ages z=10:", A.age(10), B.age(10))
print("parameters:", ra.x, rb.x, "refit age:", B.age(0,*rb.x))
preds = [A.H(1.43), B.H_obs(1.43), B.H_obs(1.43,*rb.x,True)]
print("Example z=1.43:", preds, "chi-square:", [((p-177)/18)**2 for p in preds])
names = [n for n,_ in breath.levels()]
level = np.rint(50-50*np.log1p(z)/np.log(1090)).astype(int)
scores = []
for i in sorted(set(level)):
    mask = level == i
    a = np.sum(((np.array([A.H(v) for v in z[mask]])-H[mask])/s[mask])**2)
    b = np.sum(((np.array([B.H_obs(v) for v in z[mask]])-H[mask])/s[mask])**2)
    scores.append((names[i], int(mask.sum()),float(a),float(b)))
print("Unrounded bin scores:", scores)
print("Unrounded lower:", sum(a<b for _,_,a,b in scores), "of", len(scores))
