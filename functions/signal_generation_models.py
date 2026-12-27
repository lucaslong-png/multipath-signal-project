import numpy as np
from .noise_interference import * 
from .signal_operations import *

rng = np.random.default_rng()

def AR_generation(init, length, coefficients, sd = None):
    if (sd == None):
        sd = 0.1 * abs(init[1])
    p = len(coefficients)
    x = zero_signal(length, init[0])
    x[1][0] = init[1]
    for i in range(1, length):
        x[1][i] = np.dot(coefficients[:min(i, p)][::-1], x[1][max(0, i - p):i]) + rng.normal(scale = sd)
    return x

