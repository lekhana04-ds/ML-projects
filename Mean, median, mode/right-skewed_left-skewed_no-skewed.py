import numpy as np 
import matplotlib.pyplot as plt
from scipy.stats import skew # i have kept each code seperate code seperate for understanding

# generate right-skewed data
right_skewed = np.random.exponential(10, 1000)

# compute skewness
skew_value = skew(right_skewed, bias=False) # sample skeness

# plot histogram 
plt.figure(figsize=(8, 5))
plt.hist(right_skewed, bins=30, edgecolor='black', alpha=0.7, color='royalblue')

# title and labels
plt.title(f'right_skewed distribution (skewness: {skew_value:.2f})', fontsize=14)
plt.xlabel('value', fontsize=12)
plt.ylabel('frequency', fontsize=12)

# show plot
plt.show()

