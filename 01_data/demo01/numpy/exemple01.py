import numpy as np

grades = np.array(
    [
        [12, 15, 18, 10],
        [14, 16, 19, 11],
        [13, 17, 20, 12],
    ]
)

exam1 = grades[:, 0]  # toutes les lignes, colonne 0

print(grades[1])
print(grades[:, 0])  # toutes les lignes, colonne 0

print(grades[grades > 15])  # renvoie les indices des éléments > 15
