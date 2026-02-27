import pandas as pd
import psycopg2

# Conexão com banco
conn = psycopg2.connect(
    host="localhost",
    database="engdados",
    user="postgres",
    password="regp2569"
)

cur = conn.cursor()

# Criar tabela se não existir
cur.execute("""
CREATE TABLE IF NOT EXISTS vendas (
    id_cliente INT,
    nome VARCHAR(100),
    data_venda DATE,
    valor NUMERIC,
    cidade VARCHAR(100)
)
""")

conn.commit()

# Ler dados tratados
df = pd.read_csv("data/silver/vendas_tratadas.csv")

for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO vendas (id_cliente, nome, data_venda, valor, cidade)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        row["id_cliente"],
        row["nome"],
        row["data_venda"],
        row["valor"],
        row["cidade"]
    ))

conn.commit()
cur.close()
conn.close()

print("Dados inseridos no PostgreSQL com sucesso.")
