import numpy as np, breath, standard as A, gupta as B
z,H,s = np.loadtxt("chronometers.csv", delimiter=",", skiprows=1, unpack=True)
names = [n for n,_ in breath.levels()]
level = np.rint(50 - 50*np.log1p(z)/np.log(1090)).astype(int)
models = {"Standard": A.H,
          "Gupta published": B.H_obs,
          "Gupta fixed": lambda v: B.H_obs(v, 53.52, 0.8125, corrected=True)}
rows = []
for i in sorted(set(level)):
    m = level == i
    sc = [float(sum(((f(v)-h)/e)**2 for v,h,e in zip(z[m],H[m],s[m]))) for f in models.values()]
    rows.append((names[i], int(m.sum()), *[round(x,1) for x in sc]))
if __name__ == "__main__":
    for r in rows: print(*r)
    print("totals", [round(sum(r[k] for r in rows),1) for k in (2,3,4)])
    print("standard closer than published Gupta on", sum(r[2]<r[3] for r in rows), "of", len(rows))
