"""Matplotlib"""
import matplotlib.pyplot as plt
import numpy as np
"""xpoints = np.array([0, 6])
ypoints = np.array([0, 250])
plt.plot(xpoints, ypoints)
plt.show"""
"""plotting without line"""

xpoints = np.array([1, 8])
ypoints = np.array([3, 10])

plt.plot(xpoints, ypoints, '0')
plt.show()

x = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
y = np.array([240, 250, 260, 270, 280, 290, 300, 310, 320, 330])
plt.plot(x, y)
plt.xlabel("Average pusle")
plt.ylabel("Calorie Burnage")
plt.show()

sns.distplot(weather['humidity'], rug=True)
