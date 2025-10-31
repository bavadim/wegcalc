#!/usr/bin/env python3

import numpy as np
import pandas as pd
from scipy.optimize import lsq_linear


salts = pd.read_csv("salts.tsv", sep="\t", index_col=0)
salt_names = salts.columns.to_list()
elements = salts.index.to_list()

salts = salts.to_numpy(dtype=float)

target = np.array([0.16, 0.56, 0.72, 0.32, 1.12, 0, 0, 0, 0.24, 1.44, 0])
res = lsq_linear(salts, target, bounds=(0, np.inf))

for name, value in zip(salt_names, res.x):
    print(f"{name}: {round(value, 4)}")

print("Остаток ошибки:", res.cost)