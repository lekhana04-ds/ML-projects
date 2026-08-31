import numpy as np
import statistics as stats

# sample dataset
data = [12,15,14,10,18,20,15,22,25,14,15,19]

# calculate mean(average)
mean_value = np.mean(data) # sum of all values divided by count
print(f"Mean: {mean_value}")


# calculate median (middle value when sorted)
median_value = np.median(data)
print(f"median: {median_value}")

# calculate mode (most frequent value)
mode_value = stats.mode(data)
print(f"mode: {mode_value}")


