import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patheffects import withStroke, Normal
from matplotlib.font_manager import FontProperties

# Set up figure with dark background
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(14, 10))

# XKCD-style sketch effect
plt.xkcd()

# Generate data
x = np.linspace(0, 10, 100)
y = np.sin(x) * np.exp(-x/10)

# Main plot with fun styling
ax.plot(x, y, 
        color='cyan', 
        linewidth=4, 
        linestyle='--', 
        marker='o',
        markersize=10,
        markerfacecolor='magenta',
        markeredgecolor='yellow',
        markeredgewidth=2,
        alpha=0.8,
        path_effects=[withStroke(linewidth=8, foreground='purple')])

# Fancy title with multiple effects
title = ax.set_title('MATPLOTLIB FUNHOUSE', 
                    fontsize=40, 
                    fontweight='bold',
                    fontfamily='fantasy',
                    color='yellow',
                    pad=20)
title.set_path_effects([withStroke(linewidth=5, foreground='red'),
                       Normal(offset=(4, -4)), 
                       withStroke(linewidth=1, foreground='white')])

# Custom axis labels
ax.set_xlabel('TIME →', 
             fontsize=20, 
             fontfamily='monospace',
             color='lime',
             rotation=15)
ax.set_ylabel('AWESOMENESS ↑', 
             fontsize=20, 
             fontfamily='cursive',
             color='orange',
             rotation=-15)

# Annotated point with comic-style arrow
ax.annotate('PEAK FUN!', 
           xy=(5, 0.8), 
           xytext=(3, 1.5),
           arrowprops=dict(arrowstyle='->', 
                          color='white',
                          connectionstyle="angle3,angleA=0,angleB=90"),
           fontsize=16,
           bbox=dict(boxstyle='round,pad=0.5', 
                    fc='red', 
                    ec='yellow',
                    lw=2,
                    alpha=0.6))

# Fun text elements
ax.text(1, -0.8, "WOW!", 
       fontsize=60, 
       rotation=30, 
       color='pink',
       alpha=0.5,
       fontfamily='serif')

ax.text(8, -0.5, "SO\nFANCY!", 
       fontsize=30, 
       color='white',
       ha='center',
       va='center',
       bbox=dict(facecolor='none', 
                edgecolor='cyan',
                boxstyle='round,pad=1',
                linestyle='dotted'))

# Custom spines (axes lines)
ax.spines['left'].set_color('yellow')
ax.spines['bottom'].set_color('yellow')
ax.spines['left'].set_linewidth(4)
ax.spines['bottom'].set_linewidth(4)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

# Custom grid
ax.grid(True, 
       color='white', 
       alpha=0.2, 
       linestyle=':')

# Colorful tick labels
ax.tick_params(axis='x', colors='cyan')
ax.tick_params(axis='y', colors='magenta')

# Add a fun watermark
fig.text(0.5, 0.01, 
        'Created with Matplotlib Magic ✨', 
        ha='center', 
        fontsize=12,
        color='white',
        alpha=0.7)

plt.tight_layout()
plt.show()