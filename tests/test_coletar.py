import sqlite3

from coletar import converter_data, converter_valor, gravar


def test_converter_data():
    assert converter_data("05/11/2026") == "2026-11-05"


def test_converter_valor():
    assert converter_valor("-0.32") == -0.32


def test_gravar_duas_vezes_nao_duplica():
    conexao = sqlite3.connect(":memory:")
    gravar(conexao, "ipca", [{"data": "01/10/2026", "valor": "0.10"}])
    gravar(conexao, "ipca", [{"data": "01/10/2026", "valor": "0.20"}])

    linhas = conexao.execute("SELECT * FROM indicadores").fetchall()
    assert linhas == [("ipca", "2026-10-01", 0.20)]
