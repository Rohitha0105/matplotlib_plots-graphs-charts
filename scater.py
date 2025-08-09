import matplotlib.pyplot as plt
x = [5,7,8,7,6,9,5,3,4,8]
y = [99,86,87,88,100,86,103,87,94,78]
plt.scatter(x,y)
plt.xlabel('X-Axis')
plt.ylabel('Y-axis')
plt.title("Scatter Plot")
plt.grid()
plt.show()