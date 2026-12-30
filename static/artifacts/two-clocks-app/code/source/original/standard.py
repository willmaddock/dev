"""Algorithm A: flat Lambda-CDM, Planck 2018 settings."""
import numpy as np
from scipy.integrate import quad
H0, OM, OR = 67.4, 0.315, 9.2e-5
GYR = 977.79  # 1/(km/s/Mpc) in Gyr

def H(z, H0=H0, om=OM):
    return H0 * np.sqrt(om*(1+z)**3 + OR*(1+z)**4 + 1 - om - OR)

def age(z):
    """Age of the universe (Gyr) when the light we see at z left."""
    return GYR * quad(lambda a: 1/(a*H(1/a - 1)), 1e-12, 1/(1+z))[0]
