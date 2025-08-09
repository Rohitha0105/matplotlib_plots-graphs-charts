import numpy as np
import matplotlib.pyplot as plt
np.random.seed(10)
x = np.random.rand(50) * 100
y = np.random.rand(50) * 100
colors = np.random.rand(50)
sizes = np.random.randint(50,500,50)
scatter = plt.scatter(x,y,c = colors,s = sizes,cmap='hot',edgecolors='black',alpha=0.6)
plt.colorbar(scatter,label='Color Scale')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.title("Random Scatter Plot")
plt.grid()
plt.show()