import numpy as np 

# sample dataset 
data = [10, 12, 14, 8, 16]

# calculate standard deviation 
std_dev_population = np.std(data) # population standard deviation 
std_dev_sample = np.std(data, ddof=1) # sample standard deviation

print(f"population standard Deviation: {std_dev_population}")
print(f"sample standard deviation: {std_dev_sample}")

# calculate variance
variance_population = np.var(data) # population variance
variance_sample = np.var(data, ddof=1) # sample variance

print(f"population variance: {variance_population}")
print(f"sample variance: {variance_sample}")


