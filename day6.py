import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar

# Day 6 - Mamunur Rashid - Optimization: Minimum Dredging Cost
def cost(d):
    return (d-6)**2 + 2*np.sin(d) + 10

# 1. Brute force scan - see the shape
d = np.linspace(0, 10, 200)
c = cost(d)

# 2. SciPy optimization - Brent's method
res = minimize_scalar(cost, bounds=(0, 10), method='bounded')
print("Optimal depth d* =", res.x)
print("Minimum cost =", res.fun)
print("Success =", res.success)
print("Day 6 Done!")

plt.figure()
plt.plot(d, c, label='Cost(d) = (d-6)^2 + 2sin(d) + 10')
plt.scatter([res.x], [res.fun], color='red', s=100, zorder=5, label=f'Optimum: d={res.x:.3f}, Cost={res.fun:.3f}')
plt.axvline(res.x, color='red', linestyle='--', alpha=0.5)
plt.title('Day 6 - Optimization: Minimum Dredging Cost')
plt.xlabel('Depth d (m)'); plt.ylabel('Cost')
plt.legend(); plt.grid(True)
plt.show()