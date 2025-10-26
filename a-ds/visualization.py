import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

def complex_function(x):
    """Calculate sin(x)e^(ix)"""
    return np.sin(x) * np.exp(1j * x)

# Create data points
x = np.linspace(-2*np.pi, 2*np.pi, 1000)
y = complex_function(x)

# Create figure with multiple subplots
fig = plt.figure(figsize=(15, 10))
plt.suptitle('Visualization of sin(x)e^(ix)', fontsize=16)

# 3D plot
ax1 = fig.add_subplot(121, projection='3d')
ax1.plot(x, y.real, y.imag, lw=2)
ax1.set_xlabel('x')
ax1.set_ylabel('Real Part')
ax1.set_zlabel('Imaginary Part')
ax1.set_title('3D Visualization')

# Add some points with colors to show progression
t_points = np.linspace(-2*np.pi, 2*np.pi, 20)
colors = cm.rainbow(np.linspace(0, 1, len(t_points)))
for t, c in zip(t_points, colors):
    y_point = complex_function(t)
    ax1.scatter([t], [y_point.real], [y_point.imag], color=c, s=50)

# Complex plane plot
ax2 = fig.add_subplot(122)
ax2.plot(y.real, y.imag, lw=2)
ax2.set_xlabel('Real Part')
ax2.set_ylabel('Imaginary Part')
ax2.set_title('Complex Plane')
ax2.grid(True)
ax2.axis('equal')

# Add points in complex plane
for t, c in zip(t_points, colors):
    y_point = complex_function(t)
    ax2.scatter(y_point.real, y_point.imag, color=c, s=50)

# Add arrows to show direction
arrow_points = np.linspace(-2*np.pi, 2*np.pi, 8)
for t in arrow_points:
    y_point = complex_function(t)
    dx = np.real(1j * y_point) * 0.1
    dy = np.imag(1j * y_point) * 0.1
    ax2.arrow(y_point.real, y_point.imag, dx, dy, 
              head_width=0.05, head_length=0.1, fc='k', ec='k')

# Add annotations
ax2.annotate('0', (0, 0), xytext=(10, 10), 
            textcoords='offset points')

# Draw axes through origin
ax2.axhline(y=0, color='k', linestyle='-', alpha=0.3)
ax2.axvline(x=0, color='k', linestyle='-', alpha=0.3)

plt.tight_layout()
plt.show()

# Additional analysis
print("\nFunction Properties:")
print("Period: 2π")
print("Maximum magnitude:", np.max(np.abs(y)))
print("Minimum magnitude:", np.min(np.abs(y)))

# Calculate and display some specific values
test_points = [0, np.pi/2, np.pi, 3*np.pi/2]
print("\nValues at specific points:")
for t in test_points:
    val = complex_function(t)
    print(f"f({t:.2f}) = {val:.3f}")