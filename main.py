import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal
from functions.filters import * 
from functions.graphing import * 
from functions.noise_interference import * 
from functions.signal_operations import *
from functions.advanced_filters import * 

rng = np.random.default_rng()
delays = rng.integers(1, 10, size=5)
scales = rng.uniform(0, 1, size=5) / delays
dslist = [[int(delay), float(scale)] for delay, scale in zip(delays, scales)]

# dslist = np.copy(dslist_og).tolist()
# min_zpl_list = []
# dslist = [[d * 10 * iteration, s] for d, s in dslist_og]


#signal generation
start = 1
end = 1000
length = end + 1 - start
time1 = np.arange(start, end + 1)
values1 = rng.uniform(low=0, high=100, size=length)
x1 = np.array([time1, values1])

#channel
system = multipath_channel

#noise
noise_type = WGN
sd_values = np.arange(10, 110, 10)

#filter
system_params = [dslist]

#testing zero pad lengths
error_list = []
iterations_list = [1, 10, 100, 1000, 10000, 100000]
for i in range(len(sd_values)):
    sd = sd_values[i]
    noise_params = [sd]
    y1 = apply_with_noise(x1, system, system_params, noise_type, noise_params)
    error_list.append([])
    for iterations in iterations_list:    
        current_error = -1
        reconstruction = LMS_equalization(multipath_channel(dslist), y1, length, iterations)
        current_error = ms_error(x1, reconstruction)
        error_list[i].append(current_error)
print(error_list)

for i in range(len(error_list)):
    print("sd: ", sd_values[i])
    for j in range(len(iterations_list)):
        print("iterations: ", iterations_list[j], "error: ", error_list[i][j])

    
    


                                                        

