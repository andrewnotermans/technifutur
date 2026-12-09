import numpy as np


data = np.array([10.0, np.nan, 20.0, np.nan, 30.0])

# compter le nombre de valeur nan
print(f"Nombre de valeurs manquantes : {np.sum(np.isnan(data))}")

# moyenne des valeurs (exclus NaN)
moyenne = np.nanmean(data)
print(f"Moyenne des valeurs : {moyenne}")

# Remplacer les valeurs manquantes par la moyenne
data[(np.where(np.isnan(data), moyenne, data))]
# data = data[np.where(np.isnan(data))]
print(data)
