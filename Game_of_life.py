import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


N = 50
old_grid = np.zeros((N, N), dtype=int)

# Coordonnées du canon de Gosper
canon = [
    (5,1),(5,2),(6,1),(6,2),
    (5,11),(6,11),(7,11),
    (4,12),(8,12),(3,13),(9,13),(3,14),(9,14),(6,15),
    (4,16),(8,16),(5,17),(6,17),(7,17),(6,18),
    (3,21),(4,21),(5,21),(3,22),(4,22),(5,22),
    (2,23),(6,23),(1,25),(2,25),(6,25),(7,25),
    (3,35),(4,35),(3,36),(4,36)
]
for x, y in canon:
    old_grid[x, y] = 1



"""""
N = 50
old_grid = np.zeros((N, N), dtype=int)
# Coordonnées du planeur
planeur = [(1, 2), (2, 3), (3, 1), (3, 2), (3, 3)]
for x, y in planeur:
    old_grid[x, y] = 1


N = 50
old_grid = np.zeros((N, N), dtype=int)

# Coordonnées du clignotant
clignotant = [(4, 3), (4, 4), (4, 5)]
for x, y in clignotant:
    old_grid[x, y] = 1
"""



def count_life(grid,i,j):
    li,col=np.shape(grid)
    sum=0
    for x in range(i-1,i+2):
        for y in range(j-1,j+2):
            if x==i and y==j:
                continue
            else:
                if 0<=x<li and 0<=y<col:
                    if grid[x][y]==1:
                        sum+=1
                    else:
                        sum+=0

    return sum
def game(frame,img,old_grid):
    li,col=np.shape(old_grid)
    new_grid=np.zeros((li,col),dtype=int)
    for i in range (li):
        for j in range (col):
            x=count_life(old_grid,i,j)
            if 2<=x<=3 and old_grid[i][j]==1:
                new_grid[i][j]=1
            if x<2 and old_grid[i][j]==1 :
                new_grid[i][j]=0
            if x>3 and old_grid[i][j]==1:
                new_grid[i][j]=0
            if old_grid[i][j]==0 and x==3:
                new_grid[i][j]=1
    old_grid[:] = new_grid.astype(int)
    img.set_data(new_grid)
    return img
fig, ax = plt.subplots()
img = ax.imshow(old_grid, interpolation='nearest', cmap='binary')
ax.set_title("Jeu de la vie de Conway")
ax.axis('off')
ax.set_xticks(np.arange(-0.5, N, 1))
ax.set_yticks(np.arange(-0.5, N, 1))
ax.grid(color='gray', linestyle='-', linewidth=0.5)

# Enlève les labels d’axes
ax.set_xticklabels([])
ax.set_yticklabels([])
ax.tick_params(axis='both', length=0)
plt.subplots_adjust(left=0, right=1, top=1, bottom=0)

# Force le quadrillage à s’afficher par-dessus l’image
ax.set_axisbelow(False)
ani = animation.FuncAnimation(fig, game, fargs=(img, old_grid), frames=100, interval=75, save_count=75)

plt.show()

            
    

      
