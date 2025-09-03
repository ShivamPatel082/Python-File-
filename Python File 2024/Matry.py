import matplotlib.pyplot as plt
import numpy as np 
x = np.array([1,2,4,5,6,16,7,8])
y = np.array([11,12,13,14,15,17,18,19])
plt.plot(x, marker='o', color= 'green', ls='--', markersize=8, linewidth=1)
plt.plot(y, marker='o', color= 'blue', ls='--', markersize=8, linewidth=1)
plt.title('Matplotlib Example')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.grid(color='green', linewidth='1', ls='--')

plt.show()
