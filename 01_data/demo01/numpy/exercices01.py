import numpy as np

temps = np.array([14.5, 18.0, 21.5, 12.0, 25.0])

# moyenne des températures
average_temp = np.mean(temps)
print(average_temp)  # 18.4

# convertir en Fahrenheit
temps_f = temps * 9 / 5 + 32
print(temps_f)  # [58.1 64.4 70.7 53.6 77. ]

# extraire uniquement les températures supérieures à 20°C
temps_sup_20 = temps[temps > 20]
print(temps_sup_20)  # [21.5 25. ]
