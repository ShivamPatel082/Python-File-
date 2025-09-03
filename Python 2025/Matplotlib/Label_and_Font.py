import numpy as np
import matplotlib.pyplot as plt
x = np.array ([2, 5, 8, 10])
y = np.array([12, 14, 17, 20])

# --- Use formatdict to set font properties for labels and title ---
font1 = {'family':'serif','color':'blue','size':20}
font2 = {'family':'serif','color':'darkred','size':15}

plt.xlabel('X-axis Label', fontdict=font2) 
plt.ylabel('Y-axis Label', fontdict=font2)

# --- Location in title ---
# loc can be 'left', 'center', or 'right' and defaults to 'center'
plt.title("Sample Plot with Labels" , loc='left', fontdict=font1)
plt.plot(x, y)
# plt.plot(x, y, ls='dotted')
plt.show()