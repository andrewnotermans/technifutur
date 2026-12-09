import numpy as np

raw = np.array([-5.0, 12.0, 0.0, 45.0, -1.5, 30.0, 18.0])

"""Remove negative values to None"""
raw_cleaned = np.clip(raw, 0, None)

""" Calculating z-score"""
z_score = [(raw_cleaned - np.mean(raw_cleaned)) / np.std(raw_cleaned)]
np.set_printoptions(precision=4)
print(z_score)

sorted_raw = np.argsort(raw, descending=True)
print(sorted_raw[:3])
