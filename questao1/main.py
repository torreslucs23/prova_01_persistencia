import pandas as pd

df = pd.DataFrame({})
with open('dados_alunos.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        name, class_name, grade = line.strip().split("#")
        df = pd.concat([df, pd.DataFrame({'Name': [name], 'Class': [class_name], 'Grade': [grade]})], ignore_index=True)

print("Média da turma: ", df['Grade'].astype(float).mean().round(2))

print("Maior nota: ", df['Grade'].astype(float).max(), " (", df.loc[df['Grade'].astype(float).idxmax()]['Name'], ")")

print("Menor nota: ", df['Grade'].astype(float).min(), " (", df.loc[df['Grade'].astype(float).idxmin()]['Name'], ")")