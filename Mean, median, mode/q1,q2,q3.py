import numpy as np

data = [10,11,12,25,27,31,33,34,35,36,43,50,59]

# find minimum and maximum values
min_value = min(data)
max_value = max(data)
print(f"minimum: {min_value}")
print(f"maximum: {max_value}")


# calculate quartile
q1 = np.percentile(data, 25)  # first quartile (25th percentile)
q2 = np.percentile(data, 50)  # second quartile (50th percentile,same as median)
q3 = np.percentile(data, 75)  # third quartile (75th percentile)


print(f"first quartile (Q1): {q1}")
print(f"first quartile (Q2,median): {q2}")
print(f"first quartile (Q3): {q3}")

iqr = q3-q1
print("interquartile range(IQR):", iqr)
