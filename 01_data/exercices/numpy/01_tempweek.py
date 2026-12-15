import numpy as np

serie = np.array([18.5, 21.0, 19.5, 23.0, 25.5, 17.0, 22.0])

mean_temp = np.round(np.mean(serie), 2)
print(mean_temp)

amplitude = np.max(serie) - np.min(serie)
print(amplitude)

# converir en Fahrenheit
temp_farenheit = serie * 9 / 5 + 32
print(temp_farenheit)

# temperatures strictly above 20
masque = serie > 20

temp_above20 = serie[masque]
temp_idx_above20 = np.where(masque)[0]

print(temp_above20)  # [21.  23.  25.5 22. ]
print(temp_idx_above20)  # [1 3 4 6]

resultat = {int(idx): float(temp) for idx, temp in zip(temp_idx_above20, temp_above20)}
print(resultat)

#essayer avec np.where