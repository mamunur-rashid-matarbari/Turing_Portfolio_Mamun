import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad, simpson
from scipy.optimize import minimize_scalar

# Day 7 - FINAL - Mamunur Rashid - Matarbari Channel Report
print("="*50)
print("MATARBARI CHANNEL - FINAL REPORT")
print("Mamunur Rashid - Applied Mathematics Portfolio")
print("="*50)

# 1. Survey Fit (Day 5)
np.random.seed(42)
x_survey = np.linspace(0, 10, 10)
d_measured = 2 + 0.5*x_survey + np.random.normal(0, 0.3, size=10)
A = np.column_stack([np.ones_like(x_survey), x_survey])
a, b = np.linalg.lstsq(A, d_measured, rcond=None)[0]
print(f"1. Survey Fit: d = {a:.3f} + {b:.3f}x")

# 2. Volume (Day 2)
def depth(x): return 5 + 2*np.sin(x/10)
vol, _ = quad(depth, 0, 100)
print(f"2. Dredging Volume (0-100m): {vol:.2f} m3")

# 3. Root (Day 3) - where depth = 5.5m?
# Solve 5 + 2*sin(x/10) = 5.5 -> sin(x/10)=0.25
from scipy.optimize import brentq
root = brentq(lambda x: depth(x)-5.5, 0, 10)
print(f"3. Depth = 5.5m at x = {root:.3f} m")

# 4. Optimization (Day 6)
def cost(d): return (d-6)**2 + 2*np.sin(d) + 10
res = minimize_scalar(cost, bounds=(0,10), method='bounded')
print(f"4. Optimal Dredging Depth: {res.x:.3f} m, Min Cost: {res.fun:.3f}")

# 5. Plot everything
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle('Matarbari Channel - Final Report - Mamunur Rashid')

axs[0,0].scatter(x_survey, d_measured, color='red'); axs[0,0].plot(x_survey, a+b*x_survey); axs[0,0].set_title('Survey Fit'); axs[0,0].grid(True)
x = np.linspace(0,100,500); axs[0,1].plot(x, depth(x)); axs[0,1].fill_between(x, depth(x), alpha=0.3); axs[0,1].set_title(f'Volume = {vol:.1f} m3'); axs[0,1].grid(True)
d = np.linspace(0,10,200); axs[1,0].plot(d, cost(d)); axs[1,0].scatter([res.x],[res.fun], color='red', s=80); axs[1,0].set_title(f'Optimum d={res.x:.2f}'); axs[1,0].grid(True)
axs[1,1].text(0.1,0.85,'SUMMARY', fontsize=14, fontweight='bold')
axs[1,1].text(0.1,0.55,f'Fit: d={a:.2f}+{b:.2f}x\nVolume: {vol:.1f} m3\nRoot: x={root:.2f}m\nOptimum: {res.x:.2f}m', fontsize=11)
plt.tight_layout()
plt.show()
print("Day 7 Done! Portfolio Complete!")