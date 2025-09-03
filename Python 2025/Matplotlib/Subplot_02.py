import matplotlib.pyplot as plt
import numpy as np
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 3, 5, 7, 11])
spacing = 1
plt.subplot(2, 1, 1)  # 2 rows, 1 column, 1st subplot
plt.plot(x, y, marker='o', color='b', label='Data Points')
plt.title('Line Plot')

# Subplot 2
plt.subplot(2, 1, 2)  # 2 rows, 1 column, 2nd subplot
plt.bar(x, y, color='g', label='Bar Chart' ) 
plt.title('Bar Chart')

# Subplot 3
plt.subplot(2, 1, 2)  # 2 rows, 1 column, 3rd subplot
plt.scatter(x, y, color='r', label='Scatter Plot')
plt.title('Scatter Plot')

# Subplot 4
x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(2, 1, 2)
plt.plot(x,y , color= 'purple', marker='x' , label='Line Plot 2')
plt.title('Line Plot 2')
plt.suptitle('Subplots Example')
plt.tight_layout()  # Adjust layout to prevent overlap
plt.show()