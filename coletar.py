"""Baixa Selic, IPCA e dólar do Banco Central e grava no SQLite."""

import sqlite3
import sys
from datetime import date, datetime

import requests

BANCO = "dados/indicadores.db"
URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"
SERIES = {"selic": 432, "ipca": 433, "dolar": 1}


def converter_data(texto):
    # No formato aaaa-mm-dd o SQLite consegue ordenar e agrupar por mês
    return datetime.strptime(texto, "%d/%m/%Y").strftime("%Y-%m-%d")


def converter_valor(texto):
    return float(texto)


def baixar(codigo, inicio, fim):
    parametros = {
        "formato": "json",
        "dataInicial": inicio.strftime("%d/%m/%Y"),
        "dataFinal": fim.strftime("%d/%m/%Y"),
    }
    resposta = requests.get(URL.format(codigo=codigo), params=parametros, timeout=60)
    resposta.raise_for_status()
    return resposta.json()


def gravar(conexao, serie, dados):
    conexao.execute(
        "CREATE TABLE IF NOT EXISTS indicadores ("
        "serie TEXT, data TEXT, valor REAL, PRIMARY KEY (serie, data))"
    )
    linhas = [(serie, converter_data(d["data"]), converter_valor(d["valor"])) for d in dados]
    # A chave é (serie, data): se a linha já existe, ela é trocada em vez de duplicada
    conexao.executemany("INSERT OR REPLACE INTO indicadores VALUES (?, ?, ?)", linhas)
    conexao.commit()


def main():
    hoje = date.today()
    # Começa no dia 1 para o primeiro mês vir completo
    inicio = date(hoje.year - 5, hoje.month, 1)

    conexao = sqlite3.connect(BANCO)
    for serie, codigo in SERIES.items():
        try:
            dados = baixar(codigo, inicio, hoje)
        except requests.RequestException as erro:
            sys.exit(f"Não consegui baixar a série {serie} do Banco Central: {erro}")
        gravar(conexao, serie, dados)
        print(f"{serie}: {len(dados)} valores")
    conexao.close()


if __name__ == "__main__":
    main()
