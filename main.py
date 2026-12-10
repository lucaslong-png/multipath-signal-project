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
dslist_og = [[int(delay), float(scale)] for delay, scale in zip(delays, scales)]


min_zpl_list = []
dslist = dslist_og
# for index in range(len(dslist)): 
#     dslist[index][0] *= 7 * iteration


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
sd_values = np.arange(0, 110, 10)

#filter
system_params = [dslist]


#testing zero pad lengths
#zero_pad_lengths = np.arange(0, 2 * length + 10, 1)
iterations = [1000, 10000, 100000]

for iteration in iterations:
    for i in range(len(sd_values)):
        sd = sd_values[i]
        noise_params = [sd]
        y1 = apply_with_noise(x1, system, system_params, noise_type, noise_params)
        y0 = apply(x1, multipath_channel, system_params)
        rec1 = LMS_equalization(multipath_channel(dslist), y1, length, iteration)
        rec2 = truncate(apply(y1, inverse_filter_tf, system_params), length)
        print("sd: ", sd, "iterations: ", iteration)
        print("MSE (no noise vs noise): ", ms_error(y1, y0))
        print("MSE (original, inverse): ", ms_error(x1, rec2))
        print("MSE (original, BGD): ", ms_error(x1, rec1))
        print("MSE (BGD, inverse): ", ms_error(rec1, rec2))
        #print(total_error(rec1, rec2) / ms_error(rec1, rec2))     
    print("\n")


                                                                


