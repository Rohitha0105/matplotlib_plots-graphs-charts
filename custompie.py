import matplotlib.pyplot as plt
labels = ['C', 'C++ ' ,'JAVA' ,'Python', 'DataScience'] 
prizes=[400, 450, 1100, 700,1350]
colors=['blue', 'grey', 'brown', 'magenta', 'green']
explode=[0,0,0,0,0.2]
def label_prizes (pct, all_vals):
    absolute= int(round(pct/100.*sum(all_vals)))
    return f'₹.{absolute}'
plt.figure(figsize=(8,8))
wedges, texts, autotexts= plt.pie(prizes, labels=labels, colors=colors,explode=explode, shadow=True,autopct=lambda pct: label_prizes (pct, prizes),pctdistance=0.6,startangle=90,textprops={'fontsize': 12, 'fontweight': 'bold','color': 'black'})
plt.title("Books Prizes", fontsize=16, fontweight='bold')
plt.axis('equal')
plt.show()