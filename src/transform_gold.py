import pandas as pd
import os

os.makedirs("data/gold", exist_ok=True)

df = pd.read_csv("data/silver/vendas_tratadas.csv")

df_gold = df.groupby("cidade")["valor"].sum().reset_index()

df_gold.to_csv("data/gold/receita_por_cidade.csv", index=False)

print("Camada Gold criada com sucesso.")
