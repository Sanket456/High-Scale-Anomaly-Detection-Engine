# -*- coding: utf-8 -*-

#High-Scale Anomaly Detection Engine.
import time
import random as ran
import math
import logging

##Production grade logging
logging.basicConfig(filename ='pipelin_execution.log',filemode = 'w',level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

logger.info("Starting Step 1.1: Generate 5 million mock latency records....")

raw_data = [ran.normalvariate(150,20) for _ in range(5000000)]

logger.info(f"Data generaton complete. Total Record created: {len(raw_data)}")

#1. Start Benchmark Timer
logger.info("Starting Step 1.2: Pure Python Benchmark")
start_time = time.time()

#2. Calculate the Mean (Average)
total_sum = sum(raw_data)
pure_python_mean = total_sum / len(raw_data)

#3. Calculate Standard Deviation
variance_sum = sum((x-pure_python_mean)**2 for x in raw_data)
pure_python_std = math.sqrt(variance_sum/len(raw_data))

#4. Filter the Anomalies (Z-score > 3)
python_anomalies = []
for x in raw_data:
  z_score = (x-pure_python_mean) / pure_python_std
  if(abs(z_score)>3):
    python_anomalies.append(x)

#5. Stop the python and log the result
python_duration = time.time() - start_time

logger.info(f"[Python Loop] Processed in {python_duration:.4f} seconds.")
logger.info(f"[Python Loop] Found {len(python_anomalies)} statistical anomalies.")


#Approach 2 Using Numpy
import numpy as np
import time

logger.info("Numpy Vectorised Engine")

np_array  = np.array(raw_data)

start_time = time.time()

# Aggregation (No loops!)
np_mean = np.mean(np_array)
np_std  = np.std(np_array)

# 1. Broadcasting: Subtracting and dividing all 5 million rows at the exact same time
z_score = (np_array - np_mean) / np_std

# 2. Boolean Masking: Filtering the array instantly without 'if' statements
numpy_anomalies = np_array[ np.abs(z_score) > 3]

# Step 2.3: Stop timer and calculate speedup
numpy_duration  = time.time() - start_time

# Using the python_duration variable from your previous cell to calculate the multiplier
speedup = python_duration / numpy_duration

logger.info(f"[NumPy Engine] Processed in {numpy_duration:.4f} seconds.")
logger.info(f"[NumPy Engine] Found {len(numpy_anomalies)} statistical anomalies.")
logger.info(f"🚀 Speedup: NumPy was {speedup:.1f}x faster than standard Python loops!")

