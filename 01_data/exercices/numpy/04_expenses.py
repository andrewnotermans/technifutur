import numpy as np

"""Générer 30 jours de dépenses quotidiennes aléatoires (entre 10 et 150 €) avec np.random.default_rng(42) ."""

rng = np.random.default_rng(42)

"""tableau des dépenses"""
expenses = rng.integers(10, 151, size=30)
print(expenses)

"""28 jours de dépenses en 4 semaines"""
expenses_4weeks = expenses[:28].reshape(4, 7)
print(f"Tableau des dépenses sur 28 jours :\n {expenses_4weeks}")

"""2 derniers jours"""
expenses_2lastdays = expenses[28:]

weekly_total = expenses_4weeks.sum(axis=1)
print(f"Dépenses totales par semaine : {weekly_total}")
""" nouveau tableau où toute dépense 
> 120 est plafonnée à 120"""

limit_expenses = np.where(expenses > 120)
print(limit_expenses)
