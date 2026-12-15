import numpy as np


""" Convertisseur  de devises vectorisé"""

taux_usd = 1.08
prices_eur = np.array([10.0, 24.5, 99.99])
prices_usd = prices_eur * taux_usd

print(np.round(prices_usd, 2))

""" Afficher Total"""
total = np.round(np.sum(prices_usd), 2)
print(f"Prix total : {total} USD")
