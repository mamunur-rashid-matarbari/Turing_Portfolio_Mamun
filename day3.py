import numpy as np

# Day 3 - Mamunur Rashid - Newton-Raphson
# f(x) = x^3 - 2x - 5, f'(x) = 3x^2 - 2

def f(x):
    return x**3 - 2*x - 5

def df(x):
    return 3*x**2 - 2

# Start from x0 = 2.0
x = 2.0
print("Newton-Raphson for x^3 - 2x - 5 = 0")
for i in range(1, 7):
    x_new = x - f(x) / df(x)
    print(f"Step {i}: x = {x_new:.10f}, f(x) = {f(x_new):.2e}")
    x = x_new

print("Final root =", x)
print("Check f(root) =", f(x))
print("Day 3 Done!")