import numpy as np
import matplotlib.pyplot as plt

# Day 1: Plot y = sin(x) and y = x^2 / 10
x = np.linspace(-2, 2, 200)
y1 = np.sin(x)
y2 = x**2 / 10

plt.figure()
plt.plot(x, y1, label='y = sin(x)')
plt.plot(x, y2, label='y = x^2 / 10')
plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)
plt.title('Day 1 - Mamunur Rashid - Applied Math in Python')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()

diff = np.abs(y1 - y2)
idx = np.argmin(diff)
print("Approximate intersection at x =", x[idx])
print("sin(x) =", y1[idx], " x^2/10 =", y2[idx])
print("Day 1 Done - Python is working!")