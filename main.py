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

# size_value = 1000
# domain = np.arange(0, size_value)
# values = rng.uniform(low=-100, high=100, size=size_value)

x = AR_node_gen([0, 1], 1000, [-0.5, 1, 0.2])
display(x)
display_fourier(x)
