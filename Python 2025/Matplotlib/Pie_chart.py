import matplotlib.pyplot as plt
import numpy as np
x = np.array([1, 2, 3, 4, 5])
mylabels = ['A', 'B', 'C', 'D', 'E']
myexplode = [0.1, 0, 0, 0, 0]
plt.pie(x, labels=mylabels, explode=myexplode, autopct='%1.1f%%', startangle=140, shadow=True,
         radius=1, pctdistance=0.60, wedgeprops={'edgecolor': 'black'},
         textprops={'fontsize': 10, 'color': 'black'},
        colors=['gold', 'lightcoral', 'lightskyblue', 'lightgreen', 'lightpink'])
plt.legend(title="Categories", loc="upper right", fontsize='small', title_fontsize='medium')
plt.title('Pie Chart Example', fontsize=14, fontweight='bold', color='navy')
plt.axis('equal')  # Equal aspect ratio ensures that pie chart is circular. 
plt.show()

# pli.pie(x,labels = mylabels, explode = myexplode, )