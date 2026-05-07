import numpy as np
import matplotlib.pyplot as plt

# Data
x = np.array([0, 1, 2, 3, 4])
y = np.array([1, 2, 5, 10, 17])

# Fit polynomial of degree 2
coeffs = np.polyfit(x, y, 2)

# Round small numbers to zero for clean display
coeffs[np.abs(coeffs) < 1e-10] = 0

# Print Results
print("=" * 40)
print("Polynomial Regression Results")
print("=" * 40)
print(f"a2 (coefficient of x²) = {coeffs[0]}")
print(f"a1 (coefficient of x)  = {coeffs[1]}")
print(f"a0 (intercept)         = {coeffs[2]}")
print(f"\nEquation: y = {coeffs[0]} x² + {coeffs[1]} x + {coeffs[2]}")
print("=" * 40)

# Generate smooth curve for plotting
x_smooth = np.linspace(0, 4, 100)
y_smooth = np.polyval(coeffs, x_smooth)

# Plot
plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='red', s=100, label='Data points')
plt.plot(x_smooth, y_smooth, color='blue', linewidth=2, label='Polynomial fit: y = 1 + x²')
plt.xlabel('x', fontsize=12)
plt.ylabel('y', fontsize=12)
plt.title('Polynomial Regression (Degree 2) - Perfect Fit', fontsize=14)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.show()