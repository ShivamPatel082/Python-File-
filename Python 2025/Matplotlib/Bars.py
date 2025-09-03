import matplotlib.pyplot as plt
import numpy as np  
x = np.array(["A", "B", "C", "D"])
y = np.array([12, 14, 17, 20])  
# Create a bar chart and a horizontal bar chart in one figure

plt.figure(figsize=(10, 5))  # Set the figure size
plt.subplot(1, 2, 1)  # Create a subplot for bar chart
plt.bar(x, y, color='g', width=0.4)  # Create a bar chart

plt.subplot(1, 2, 2)  # Create a subplot for horizontal bar chart
#barh() for horizontal bar chart
plt.barh(x, y, color='orange', height=0.4)  

plt.xlabel('Categories')  # X-axis label    
plt.ylabel('Values')  # Y-axis label
plt.title('Bar Chart Example')  # Title of the chart
plt.grid(axis='y', linestyle='--', linewidth=0.5, color='gray')
plt.show()  # Display the plot