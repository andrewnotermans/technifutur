import pandas as pd

etudiants = pd.DataFrame(
    {
        "nom": ["Alice", "Bob", "Chloé", "Dan"],
        "note": [14.5, 16.0, 11.5, 8.0],
        "réussi": [True, True, True, False],
    }
)
print(etudiants)  # methode Dunder implémente dans pandas pour l'affichage propre des DB
