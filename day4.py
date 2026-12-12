import numpy as np
import matplotlib.pyplot as plt

# Day 4 - Mamunur Rashid - ODE: dy/dx = -y + sin(x), y(0)=1
def f(x, y):
    return -y + np.sin(x)

x0, y0 = 0, 1.0
x_end = 10
h = 0.1
n = int((x_end - x0)/h)

x = np.linspace(x0, x_end, n+1)
y_euler = np.zeros(n+1); y_euler[0] = y0
y_rk4 = np.zeros(n+1); y_rk4[0] = y0

for i in range(n):
    # Euler
    y_euler[i+1] = y_euler[i] + h * f(x[i], y_euler[i])
    # RK4
    k1 = f(x[i], y_rk4[i])
    k2 = f(x[i]+h/2, y_rk4[i]+h*k1/2)
    k3 = f(x[i]+h/2, y_rk4[i]+h*k2/2)
    k4 = f(x[i]+h, y_rk4[i]+h*k3)
    y_rk4[i+1] = y_rk4[i] + h*(k1+2*k2+2*k3+k4)/6

# Exact solution: y = 0.5*(sin(x) - cos(x)) + 1.5*exp(-x)
y_exact = 0.5*(np.sin(x) - np.cos(x)) + 1.5*np.exp(-x)

print("At x=10:")
print("Euler =", y_euler[-1])
print("RK4   =", y_rk4[-1])
print("Exact =", y_exact[-1])
print("Euler error =", abs(y_euler[-1]-y_exact[-1]))
print("RK4 error   =", abs(y_rk4[-1]-y_exact[-1]))
print("Day 4 Done!")

plt.figure()
plt.plot(x, y_euler, label='Euler (h=0.1)')
plt.plot(x, y_rk4, label='RK4 (h=0.1)')
plt.plot(x, y_exact, '--', label='Exact')
plt.title('Day 4 - ODE: dy/dx = -y + sin(x)')
plt.xlabel('x'); plt.ylabel('y'); plt.legend(); plt.grid(True)
plt.show()