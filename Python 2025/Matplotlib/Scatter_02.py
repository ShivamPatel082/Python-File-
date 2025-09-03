import matplotlib.pyplot as plt
import numpy as np
x = np.array([2, 5, 8, 10])
y = np.array([12, 14, 17, 20])
colors = np.array([1, 2, 3, 4])  # Example color values 
plt.subplot(1, 2, 1)  # Create a subplot for the first plot
plt.scatter(x,y, c=colors, cmap='viridis', s=100)  # s is the size of the marker
plt.colorbar()  # Show color bar for the scatter plot   
plt.title('Scatter Plot Example with Color Map')
plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')  
plt.grid(True)  # Enable grid

# ------------------------------------------------------

x1= np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y2= np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
sizes = np.array([20,50,100,200,500,1000,60,90,10,300,600,800,75])
# First add size array to change the size of the dots
# You can change the size of the dots by adjusting the 's' parameter
#scatter subplot use as (1,2,3) 3 is dimantion for rows in 3 line 
plt.subplot(1, 2, 2)  # Create a subplot for the second plot
plt.scatter(x1, y2,  s=sizes , alpha=.5)  # Different sizes for markers
plt.show()