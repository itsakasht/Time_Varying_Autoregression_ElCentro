import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set seed for reproducibility
np.random.seed(42)

# Parameters for the AR(2) model
phi_1 = 0.7  # Positive first AR coefficient
phi_2 = -0.5  # Negative second AR coefficient
n = 1000  # Number of time steps

# Generate white noise (epsilon_t)
epsilon = np.random.normal(0, 1, n)

# Initialize the time series
y = np.zeros(n)
time = np.zeros(n)
# Generate the AR(2) time series
for t in range(2, n):
    time[t] = t
    y[t] = phi_1 * y[t-1] + phi_2 * y[t-2] + epsilon[t]

# Plot the generated time series
plt.figure(figsize=(10, 6))
plt.plot(y, label='Generated AR(2) Process', color='b')
plt.title('Synthetic Time Series with Positive First AR Coefficient and Negative Second AR Coefficient')
plt.xlabel('Time')
plt.ylabel('Value')
plt.grid(True)
plt.legend()
plt.show()

data = pd.DataFrame({'Time': time, 'Acceleration': y})
data.set_index('Time', inplace= True)
data.head()
data.to_csv('TVAR\AR2_signal.csv')

