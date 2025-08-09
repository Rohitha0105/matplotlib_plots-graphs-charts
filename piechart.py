import matplotlib.pyplot as plt
labels = ['Apples','Kiwi','Banana','Mango']
prices = [30,25,35,10]
colors = ['red','green','yellow','orange']
explode = (0,0,0,0.2)
plt.pie(prices,labels=labels,colors=colors,startangle=90,explode=explode,shadow=True,autopct='%1.1f%%')
plt.title("Fruit Prizes")
plt.axis('equal')
plt.legend()
plt.show()