import numpy as np

notes = np.array(
    [
        [12, 18, 13, 11],
        [11, 3, 6, 4],
        [18, 17, 15, 14],
        [19, 8, 5, 10],
        [9, 17, 14, 13],
    ]
)

print(notes)

"""moyenne de chaque étudiants"""
moyenne_notes = notes.mean(axis=1)
print(f"Moyenne de chaque étudiant : \n {moyenne_notes}")

"""moyenne de chaque matièe"""
moyenne_matiere = notes.mean(axis=0)
print(f"Moyenne de chaque matière : \n {moyenne_matiere}")

"""calcul taux de réussites global"""
reussite = notes >= 10
taux_ressite = reussite.mean() * 100
print(taux_ressite)
