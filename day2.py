import numpy as np
from scipy.integrate import quad

# Day 2 - Mamunur Rashid - Dredging Volume
# depth(x) = 5 + 2*sin(x/10), x = 0 to 100 m

def depth(x):
    return 5 + 2*np.sin(x/10)

# 1. Trapezoidal Rule - manual
x = np.linspace(0, 100, 1001)
y = depth(x)
dx = x[1] - x[0]
trap = np.trapezoid(y, x)
print("Trapezoidal (1000 intervals) =", trap)

# 2. Simpson's Rule - using scipy / manual formula
# Simpson needs even number of intervals
from scipy.integrate import simpson
simp = simpson(y, x=x)
print("Simpson's Rule =", simp)

# 3. Exact with quad - this is the "ground truth" for Turing grading
exact, err = quad(depth, 0, 100)
print("Exact (scipy quad) =", exact)
print("Error estimate =", err)

print("Difference Trap vs Exact =", abs(trap - exact))
print("Difference Simpson vs Exact =", abs(simp - exact))
print("Day 2 Done - Volume in cubic meters (for 1m width) =", exact)