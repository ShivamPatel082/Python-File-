# Scatter Plot Example
# The scatter() function plots one dot for each observation. It needs two arrays of the same length
# For multiple color not use color argument, use c argument with an array of colors
import matplotlib.pyplot as p
import numpy as np
x = np.array([2, 5, 8, 10, 12, 15, 18, 20])
y = np.array([12, 14, 17, 20, 22, 25, 28, 30]) 

# color bar for colormap 
# colors = np.array([1, 2, 3, 4, 5, 6, 7, 8])  # Example color values

p.scatter(x, y, color='g', marker='o', s=100)  # s is the size of the marker
p.title('Scatter Plot Example')

x = np.array([2,2,8,1,15,8,12,9])
y = np.array([12,14,17,20,22,25,28,30])
p.scatter(x, y, color='orange', marker='o', s=100 )# s is the size of the marker
p.title('Scatter Plot Example with Different Markers')

# For muultiple color in a map use thid argument c with cmap and colorbar  
# p.scatter(x,y , c=colors, cmap='viridis')
# p.colorbar()  # Show color bar for the scatter plot

p.show()