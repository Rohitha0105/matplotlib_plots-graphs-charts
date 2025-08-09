import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
np.random.seed(10)
x = np.random.rand(50) * 100
y = np.random.rand(50) * 100
z = np.random.rand(50) * 100
colors = np.random.rand(50)
sizes = np.random.randint(50,500,50)
fig = plt.figure()
ax = fig.add_subplot(111,projection='3d')
scatter = ax.scatter(x,y,c = colors,s = sizes,cmap='coolwarm',edgecolors='black',alpha=0.7)
fig.colorbar(scatter,ax=ax,label='Color Scale')
ax.set_xlabel('x-axis')
ax.set_ylabel('y-axis')
ax.set_zlabel('z-axis')
plt.title("Random Scatter Plot")
plt.grid()
plt.show()