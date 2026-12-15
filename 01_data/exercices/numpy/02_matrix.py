import numpy as np

# matrice_0 = np.zeros((3, 4), dtype=int)
# # Matrice de 0 en 3x4
# matrice_1 = np.ones((2, 3), dtype=float)
# # Matrice de 1.0 en 2x3
# Vecteur = np.arange(10, 35, 5)
# # Vecteur de 10 à 30 avec un pas de 5
# Vecteur_2 = np.linspace(0, 1, 5)
# # Vecteur de 0 à 1 avec 5 valeurs également espacées

list_of_tables: list[np.ndarray] = [
    np.zeros((3, 4), dtype=int),
    np.ones((2, 3), dtype=float),
    np.arange(10, 35, 5),
    np.linspace(0, 1, 5),
]

# print("Matrice de 0 en 3x4 :\n", matrice)
# print("Matrice de 1.0 en 2x3 :\n", matrice_2)
# print("Vecteur de 10 à 30 avec un pas de 5 :\n", Vecteur)
# print("Vecteur de 0 à 1 avec 5 valeurs également espacées :\n", Vecteur_2)

for idx, array in enumerate(list_of_tables):
    print(
        f"Tableau {idx + 1}:\nShape: {array.shape}\nNdim: {array.ndim}\nSize: {array.size}\nDtype: {array.dtype}\n"
    )
    print("-" * 20)
