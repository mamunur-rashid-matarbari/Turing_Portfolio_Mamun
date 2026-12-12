import numpy as np
import matplotlib.pyplot as plt

# Day 5 - Mamunur Rashid - Least Squares for Survey Data
np.random.seed(42)
x = np.linspace(0, 10, 10)
true_d = 2 + 0.5*x
# Add survey noise like real field data
noise = np.random.normal(0, 0.3, size=x.shape)
d_measured = true_d + noise

# Build matrix A = [1, x] and solve A^T A * p = A^T d
A = np.column_stack([np.ones_like(x), x])
# Least squares solution
p, residuals, rank, s = np.linalg.lstsq(A, d_measured, rcond=None)
a, b = p
print("Fitted line: d =", a, "+", b, "* x")
print("True line:   d = 2.0 + 0.5 * x")
print("Residuals (sum squared error) =", residuals)

# Predict
d_fit = a + b*x

plt.figure()
plt.scatter(x, d_measured, color='red', label='Measured Survey Data', s=60)
plt.plot(x, true_d, '--', label='True: 2 + 0.5x')
plt.plot(x, d_fit, label=f'Fitted: {a:.3f} + {b:.3f}x')
plt.title('Day 5 - Least Squares Fit - Dredging Survey')
plt.xlabel('Distance x (m)'); plt.ylabel('Depth d (m)')
plt.legend(); plt.grid(True)
plt.show()
print("Day 5 Done!")