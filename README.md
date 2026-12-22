# Painel de indicadores econômicos

Fiz este projeto para acompanhar a Selic, a inflação (IPCA) e o dólar dos últimos 5 anos. Um script em Python baixa os dados do Banco Central e guarda em um banco SQLite. Depois, consultas em SQL montam uma tabela por mês, que eu uso em um painel no Power BI.

## Como rodar

Precisa de Python 3.11 ou mais novo. No Windows:

```
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python coletar.py
python exportar.py
```

O `coletar.py` cria o banco `dados/indicadores.db`. O `exportar.py` roda o `consultas.sql` e salva `dados/indicadores_mensais.csv`, que é o arquivo aberto no Power BI.

Para rodar os testes:

```
pytest
```

## Dados

Os dados vêm da API do SGS, o Sistema Gerenciador de Séries Temporais do Banco Central.

| Indicador | Série | Unidade |
| --- | --- | --- |
| Selic meta | [432](https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/5?formato=json) | % ao ano |
| IPCA | [433](https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados/ultimos/5?formato=json) | % no mês |
| Dólar (venda) | [1](https://api.bcb.gov.br/dados/serie/bcdata.sgs.1/dados/ultimos/5?formato=json) | R$ por US$ |

## Contas

- **IPCA em 12 meses:** multiplico a variação dos 12 meses em vez de somar, porque a inflação de um mês incide sobre preços que já subiram nos meses anteriores. Os primeiros 11 meses ficam em branco.
- **Juro real:** é a Selic do fim do mês descontada a inflação dos últimos 12 meses. É uma conta simples, que usa a inflação passada e não a esperada para o futuro.
- O mês atual fica fora do CSV porque ainda está incompleto.

## Painel

Painel completo, com os 5 anos:

![Painel com os cartões e os gráficos de Selic, IPCA, dólar e juro real](imagens/painel.jpg)

Com o filtro no ano de 2024:

![Painel filtrado no ano de 2024](imagens/filtro-2024.jpg)

Selic e IPCA em 12 meses:

![Gráfico de linhas da Selic e do IPCA em 12 meses](imagens/selic-ipca.jpg)

O arquivo `painel.pbix` abre no Power BI Desktop já com os dados. Para atualizar, é preciso trocar o caminho do CSV em Transformar dados > Configurações da fonte de dados e depois clicar em Atualizar.

## Conclusões

Os números vão de dezembro de 2021 a novembro de 2026.

1. A Selic teve dois ciclos de alta no período. Subiu de 9,25% para 13,75% em 2022, caiu até 10,50% em 2024 e voltou a subir até 15%, onde ficou de junho de 2025 a fevereiro de 2026. Em novembro de 2026 estava em 13,75%.
2. O juro real mudou bem mais que a inflação. Ele foi de 5,72% em outubro de 2024 para 10,78% em fevereiro de 2026, enquanto o IPCA em 12 meses ficou entre 3,8% e 5,5%. A maior parte da alta veio da Selic.
3. O maior dólar médio foi o de dezembro de 2024, R$ 6,10. Ele caiu até R$ 4,98 em maio de 2026, mas subiu de R$ 5,13 para R$ 5,66 entre outubro e novembro de 2026, a maior alta de um mês para o outro no período.

## O que aprendi

(escrever)
