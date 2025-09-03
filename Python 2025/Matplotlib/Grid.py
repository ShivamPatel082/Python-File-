# Grid function add grid lines to the plot  
import numpy as np
import matplotlib.pyplot as plt
x = np.array([2, 5, 8, 10])
y = np.array([12, 14, 17, 20])

plt.plot(x, y)
# plt.grid(True)  # Enable grid
# For specific grid lines, you can use:
# plt.grid(axis='x', linestyle='--')  # Customize x-axis grid
# plt.grid(axis='y', linestyle=':')  # Customize y-axis grid
plt.grid(axis='x', linestyle='--', linewidth=0.5, color='green')  # Customize
plt.grid(axis='y', linestyle='--', linewidth=0.5, color='blue')  # Customize

plt.show()
         