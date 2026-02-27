import pandas as pd
import random
from datetime import datetime, timedelta
import os

os.makedirs("data/bronze", exist_ok=True)

nomes = ["Ana", "Bruno", "Carla", "Daniel", "Eduardo", "Fernanda", "Gabriel", "Helena"]
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Salvador", None]

dados = []

for i in range(1, 5001):
    nome = random.choice(nomes)
    cidade = random.choice(cidades)

    data_base = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 365))
    formatos = [
        data_base.strftime("%Y-%m-%d"),
        data_base.strftime("%d/%m/%Y"),
        data_base.strftime("%Y/%m/%d"),
        ""
    ]
    data_venda = random.choice(formatos)

    valor = random.choice([
        round(random.uniform(10, 1000), 2),
        -round(random.uniform(10, 500), 2),
        None
    ])

    dados.append([i, nome, data_venda, valor, cidade])

df = pd.DataFrame(dados, columns=["id_cliente", "nome", "data_venda", "valor", "cidade"])

df.to_csv("data/bronze/vendas_raw.csv", index=False)

print("Dataset Bronze criado com 5000 registros.")
