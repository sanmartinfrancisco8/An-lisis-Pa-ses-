import pandas as pd

df = pd.read_excel("Paises.xlsx")

print("Primeras filas del archivo:")
print(df.head())

print("\nInformación del dataset:")
print(df.info())
