import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)

plt.subplot(2, 1, 1)  # 2 rows, 1 column, 1st subplot
plt.plot(x, np.sin(x))
plt.title('Sine Wave')

plt.subplot(2, 1, 2)  # 2 rows, 1 column, 2nd subplot
plt.plot(x, np.cos(x))
plt.title('Cosine Wave')
              

plt.tight_layout()  # Prevents overlapping
plt.show()