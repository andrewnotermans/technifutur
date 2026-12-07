import numpy as np

rng = np.random.default_rng(42)  # Générateur de nombres aléatoires

# 5 entiers aléatoires entre 0 et 100 (exclu)
notes = rng.integers(0, 100, size=5)
print(notes)

# 5 flottants aléatoires entre 0 et 1
probs = rng.random((2, 2))  # 2x2 matrice de flottants aléatoires entre 0 et 1
print(probs)
