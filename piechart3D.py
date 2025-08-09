import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np

labels = ['C', 'C++', 'JAVA', 'Python', 'DataScience']
prizes = [400, 450, 1100, 700, 1350]
colors = ['blue', 'grey', 'brown', 'magenta', 'green']

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

total = sum(prizes)
angles = np.cumsum([0] + [p / total * 360 for p in prizes])
r = 1.5
height = 0.4

for i in range(len(prizes)):
    theta1 = np.deg2rad(angles[i])
    theta2 = np.deg2rad(angles[i + 1])
    theta = np.linspace(theta1, theta2, 30)
    x = r * np.cos(theta)
    y = r * np.sin(theta)

    # Top face
    verts_top = [(0, 0, height)] + [(x[j], y[j], height) for j in range(len(x))]
    ax.add_collection3d(Poly3DCollection([verts_top], facecolors=colors[i], edgecolors='black', linewidths=1))

    # Side face
    for j in range(len(x) - 1):
        verts_side = [
            (x[j], y[j], 0),
            (x[j + 1], y[j + 1], 0),
            (x[j + 1], y[j + 1], height),
            (x[j], y[j], height)
        ]
        ax.add_collection3d(Poly3DCollection([verts_side], facecolors=colors[i], edgecolors='black', alpha=0.6))

    # Label
    mid_angle = (theta1 + theta2) / 2
    label_x = 1.8 * np.cos(mid_angle)
    label_y = 1.8 * np.sin(mid_angle)
    ax.text(label_x, label_y, height + 0.1, f'{labels[i]}\n₹.{prizes[i]}',
            ha='center', va='center', fontsize=10, weight='bold')

# View settings
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(0, 1)
ax.view_init(elev=30, azim=120)
ax.axis('off')
plt.title("Books Prizes (Simulated 3D Pie)", fontsize=16, fontweight='bold')
plt.show()