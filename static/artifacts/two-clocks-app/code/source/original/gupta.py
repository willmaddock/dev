"""Algorithm B: CCC+TL (Gupta 2023; equations as in arXiv 2401.09483, 2606.27391).
Settings are the supernova (Pantheon+) fit. Matter-only solution."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
HC, GAMMA = 59.51, 0.7997      # alpha = -GAMMA*HC
GYR, C_KMS = 977.79, 299792.458

def _parts(hc, g):
    al = -g*hc
    C = 1.5*(hc+al)/al
    ht = (hc+al)/2*(3 + al/hc)  # tired-light rate
    return al, C, 1-C, ht

def x_of(zc, hc=HC, g=GAMMA):
    """x = f^-1/2 solves A x^3 + C x = (1+zc)^-3/2."""
    al, C, A, _ = _parts(hc, g)
    lo = np.sqrt(-C/A)
    return brentq(lambda x: A*x**3 + C*x - (1+zc)**-1.5, lo, 1.0000001, xtol=1e-15)

def H_exp(zc, hc=HC, g=GAMMA):
    al = -g*hc
    return (hc+al)*(1+zc)**1.5*x_of(zc, hc, g) - al

def split(z, hc=HC, g=GAMMA):
    """Split observed z into expansion (zc) and tired light (zt)."""
    ht = _parts(hc, g)[3]
    def miss(zc):
        d = quad(lambda s: 1/H_exp(s, hc, g), 0, zc, limit=200)[0]  # d_p / c
        return np.log1p(zc) + ht*d - np.log1p(z)
    zc = 0.0 if z == 0 else brentq(miss, 0, z, xtol=1e-12)
    return zc, (1+z)/(1+zc) - 1

def age(z, hc=HC, g=GAMMA):
    al, C, A, _ = _parts(hc, g)
    zc = split(z, hc, g)[0]
    return GYR * (2/abs(al)) * np.log(x_of(zc, hc, g)/np.sqrt(-C/A))

def H_obs(z, hc=HC, g=GAMMA, corrected=False):
    """-(1/(1+z)) dz/dt. corrected=True adds Gupta's (1+zt)^3 stellar-clock factor."""
    try:
        ht = _parts(hc, g)[3]
        zc, zt = split(z, hc, g)
        h = H_exp(zc, hc, g) + ht*(1+zc)
        return h*(1+zt)**3 if corrected else h
    except ValueError:  # trial settings with no solution: NaN makes the fitter step back
        return np.nan
