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

size_value = 10

domain = np.arange(0, size_value)
values = rng.uniform(low=-100, high=100, size=size_value)
x = np.array([domain, values])

x1 = direct_modulation(x, np.pi/5)
x2 = FT_modulation(x, np.pi/5)
print("x1: ", x1)
print("x2: ", x2)
print("X1: ", dft(x1))
print("X2: ", dft(x2))
print("MSE: ", ms_error(x1, x2))