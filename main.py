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

for iteration in range(1, 11):
    dslist = np.copy(dslist_og).tolist()
    min_zpl_list = []
    dslist = [[d * 10 * iteration, s] for d, s in dslist_og]
  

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
    zero_pad_lengths = np.arange(0, 2 * length + 10, 1)
    offset_list = []    
    for i in range(len(sd_values)):
        sd = sd_values[i]
        min_error = -1
        noise_params = [sd_values[i]]
        min_zpl = 0
        zpl_length_error = -1
        y1 = apply_with_noise(x1, system, system_params, noise_type, noise_params, 14)
        #wf_params = [x1, noise_type, noise_params, multipath_channel, system_params]
        for zpl in zero_pad_lengths:
            #reconstruction = truncate(apply(y1, wiener_filter_tf, wf_params, zpl), length)
            reconstruction = truncate(apply(y1, inverse_filter_tf, system_params, zpl), length)
            error = ms_error(x1, reconstruction)
            if (min_error < 0 or min_error > error):
                min_error = error
                min_zpl = zpl
            if zpl == length:
                zpl_length_error = error

        min_zpl_list.append([sd_values[i], min_zpl])
        offset_list.append(100 * (zpl_length_error - min_error) / min_error)
        #print(i)
    #print(iteration)
    print("iteration: ", iteration)
    print("minzpllist: ", min_zpl_list)
    print("offsetlist mean (percent): ", np.mean(offset_list), "offsetlist max (percent): ", np.max(offset_list))
#print("dslist og: ", dslist_og)
    
        


                                                            

