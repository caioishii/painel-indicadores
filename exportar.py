"""Roda as consultas e salva um CSV com uma linha por mês, para o Power BI."""

import sqlite3
from pathlib import Path

import pandas as pd

BANCO = "dados/indicadores.db"
CSV = "dados/indicadores_mensais.csv"

# O mês atual fica de fora porque ainda está incompleto
JUNTAR = """
SELECT mes, selic, ipca_mes, ipca_12m, dolar_medio, juro_real
FROM selic_mensal
LEFT JOIN ipca_mensal USING (mes)
LEFT JOIN dolar_mensal USING (mes)
LEFT JOIN juro_real_mensal USING (mes)
WHERE mes < date('now', 'localtime', 'start of month')
ORDER BY mes
"""


def main():
    conexao = sqlite3.connect(BANCO)
    conexao.executescript(Path("consultas.sql").read_text(encoding="utf-8"))
    tabela = pd.read_sql(JUNTAR, conexao)
    conexao.close()

    tabela.round(4).to_csv(CSV, index=False)
    print(f"{len(tabela)} meses salvos em {CSV}")


if __name__ == "__main__":
    main()
