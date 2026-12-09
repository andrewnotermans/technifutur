import numpy as np


grid = np.arange(1, 5).reshape(2, 2)
print(grid)

# """ Imprimer grid sans les bords"""
subgrid = grid[1:-1, 1:-1]
print(subgrid)

# """ Imprimer subgrid inversé"""
print(subgrid[::-1, :])

# """Calcul de la somme des éléments de la bordure"""

print(grid.sum() - subgrid.sum())
