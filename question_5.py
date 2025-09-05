import numpy as np
import matplotlib.pyplot as plt

# Generate 1000 random numbers from a normal distribution
data = np.random.normal(loc=0, scale=1, size=1000)  
# loc = mean (μ), scale = std deviation (σ), size = number of samples

# Scatter plot
plt.scatter(range(1000), data, alpha=0.6, s=20)
plt.title("Scatter Plot of 1000 Random Numbers from Normal Distribution")
plt.xlabel("Index")
plt.ylabel("Value")
plt.show()
