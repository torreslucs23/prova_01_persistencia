import pandas as pd
import numpy as np


data = np.array([12000, 17500, 14300, 16000, 19500])
associates = pd.Series(data, index=['Luca Brasi', 'Peter Clemenza', 'Sal Tessio',
                                    'Tom Hagen', 'Michael Corleone'])
print("Total arrecadado: ", associates.sum())
print()
print("Média das receitas: ", associates.mean().round(2))
print()
print("O associado que mais arrecadou foi: ", associates.idxmax())
print()
associates_above_mean = associates[associates > associates.mean()]
print("Associados que arrecadaram acima da média: ")
for associate in associates_above_mean.index.tolist():
    print(associate)