import numpy as np

prices = np.array([10.0, 25.0, 40.0])
qty = np.array([2, 3, 5])

# "tva 21%"

print(prices * qty * 1.21)  # multiplication élément par élément
total = np.sum(prices * qty)  # somme de tous les éléments
