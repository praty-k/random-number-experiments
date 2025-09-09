# -*- coding: utf-8 -*-
"""
Created on Mon Sep  8 10:40:48 2025

@author: Pratyush
"""

import numpy as np
import time
import matplotlib.pyplot as plt
def Bernoulli_trials(Arr, hazard_max, hazards):
    N = len(Arr)
    
    ps = np.random.uniform(0, 1, N)
    sample_id = Arr[ps < hazards]
    #Arr[ps < hazards] = 1

def Binomial_np_choice(Arr, hazard_max, hazards):
    N = len(Arr)
    
    sample_size = np.random.binomial(N, hazard_max, 1)
    sample_id = np.random.choice(Arr, size = sample_size, replace = False)
    sample_id = sample_id[np.random.uniform(0, 1, sample_size) < hazards[sample_id]/hazard_max]
    #Arr[sample_id] = 1
        

pop_size = 10000
hazard_max = 0.01
Arr = np.arange(0, pop_size)
hazards = np.random.uniform(0, hazard_max, pop_size)

## Bec's method
## 1. Generative large vector of random numbers; 
#2. set counter to 1; 
#3. each time use part of list counter:counter+popsize; 
#4. Update counter; 
#5. Check haven’t got to close to end of list to rns; 
#6. If end of list then regenerate vector of rns

#%% Compare speed of random number generation on demand vs pre-generation

def on_demand(pop_size = 10000, batches = 10):
    for _ in range(batches):
        np.random.uniform(0, 1, int(pop_size))
        
def pre_generation(pop_size = 10000, batches = 10):
    np.random.uniform(0, 1, pop_size*batches)
    
pop_size = 100
batchess = [2, 25, 50, 75, 100, 125, 150, 175, 200]

on_demand_times = []
pre_gen_times = []
for batches in batchess:
    times = []
    for _ in range(10):
        s = time.time()
        on_demand(pop_size, batches)
        e = time.time()
        times.append(e-s)
    on_demand_times.append(np.mean(times))
    
    times = []
    for _ in range(10):
        s = time.time()
        pre_generation(pop_size, batches)
        e = time.time()
        times.append(e-s)
    pre_gen_times.append(np.mean(times))
    
plt.plot(batchess, on_demand_times, label = "on demand")
plt.plot(batchess, pre_gen_times, label = "pre gen")
plt.legend()
plt.xlabel("number of batches")
plt.ylabel("time (s)")
plt.title(f"Batch size = {pop_size}")