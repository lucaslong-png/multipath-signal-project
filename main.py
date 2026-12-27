import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal
from functions.filters import * 
from functions.graphing import * 
from functions.noise_interference import * 
from functions.signal_operations import *
from functions.advanced_filters import * 
from functions.signal_generation_models import *

rng = np.random.default_rng()
size_value = 1000

domain = np.arange(0, size_value)
values = rng.uniform(low=-100, high=100, size=size_value)
max_freq = np.pi/np.arange(2, 20)
#band_limited_signal

for band in max_freq:
    x = apply(np.array([domain, values]), low_pass_filter_tf, [band])

    wc = 2 * band
    x1 = direct_modulation(x, wc)
    x2 = 2 * direct_modulation(x1, wc)
    lp_filter_params = [band]
    x3 = apply(x2, low_pass_filter_tf, lp_filter_params)
    print("max_freq: ", band, "error: ", ms_error(x, x3))