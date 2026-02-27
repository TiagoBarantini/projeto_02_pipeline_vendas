import pandas as pd
import logging
import os

os.makedirs("data/silver", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    df = pd.read_csv("data/bronze/vendas_raw.csv")

    logging.info(f"Registros iniciais: {len(df)}")

    df.columns = df.columns.str.strip()
    df = df.drop_duplicates()

    df["data_venda"] = pd.to_datetime(df["data_venda"], errors="coerce")
    df = df[df["valor"] >= 0]
    df = df.dropna(subset=["valor", "data_venda", "cidade"])

    logging.info(f"Registros após limpeza: {len(df)}")

    df.to_csv("data/silver/vendas_tratadas.csv", index=False)

    logging.info("Camada Silver criada com sucesso.")

except Exception as e:
    logging.error(f"Erro: {e}")
