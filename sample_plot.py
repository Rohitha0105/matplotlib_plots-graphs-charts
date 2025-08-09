import matplotlib.pyplot as plt
import numpy as np
x = [1,2,3,4,5]
y = [10,20,30,40,50]
plt.figure(figsize=(10,6),dpi=100)
plt.plot(x,y,color='red',ls="--",lw =4,marker='o',markerfacecolor='yellow',markersize=8,markeredgecolor='black')
plt.title("Lines by Rohitha",color = 'blue',fontsize=16,fontweight='bold',ha='left',va='top')
plt.xlabel("Years of working:",fontsize=12)
plt.ylabel("Profit in Millions",fontsize=12)
plt.gca().set_facecolor('green')
plt.gcf().set_facecolor('pink')
plt.grid(True,linestyle='--',lw=3,alpha=0.7)
plt.show()