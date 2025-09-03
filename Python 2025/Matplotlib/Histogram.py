import matplotlib.pyplot as plt
import numpy as np

x = np.random.normal(170, 10, 250)

plt.hist(x, color='hotpink', edgecolor='black',
        bins=20, linewidth=.6, alpha=0.7, rwidth=.7)  #Rwidth gives the width of the bars
plt.show() 