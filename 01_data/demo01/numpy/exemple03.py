import numpy as np

sales = np.array(
    [
        [120, 150, 90],
        [200, 180, 210],
    ]
)

# total par magasin
total_by_store = np.sum(sales, axis=1)
print(total_by_store)  # [360 590]
# moyenne par jour avec 1 chiffre après la virgule
average_by_day = np.round(np.mean(sales, axis=0), 1)
print(average_by_day)  # [160. 165. 150.]
# meilleure vente
best_sale = np.max(sales)
print(best_sale)  # 210
