-- Cada consulta vira uma view, para o exportar.py poder juntar todas por mês.

-- 1. Selic no fim de cada mês
DROP VIEW IF EXISTS selic_mensal;
CREATE VIEW selic_mensal AS
SELECT strftime('%Y-%m-01', data) AS mes, valor AS selic
FROM indicadores
WHERE serie = 'selic'
  AND data IN (
    SELECT MAX(data) FROM indicadores
    WHERE serie = 'selic'
    GROUP BY strftime('%Y-%m', data)
  );

-- 2. Dólar médio de cada mês
DROP VIEW IF EXISTS dolar_mensal;
CREATE VIEW dolar_mensal AS
SELECT strftime('%Y-%m-01', data) AS mes, AVG(valor) AS dolar_medio
FROM indicadores
WHERE serie = 'dolar'
GROUP BY mes;

-- 3. IPCA do mês e acumulado em 12 meses
-- O SQLite não tem função de multiplicar linhas, mas somar os logaritmos
-- e aplicar EXP dá o mesmo resultado que multiplicar os 12 fatores.
DROP VIEW IF EXISTS ipca_mensal;
CREATE VIEW ipca_mensal AS
SELECT
  data AS mes,
  valor AS ipca_mes,
  CASE WHEN COUNT(*) OVER ultimos_12 = 12
    THEN (EXP(SUM(LN(1 + valor / 100)) OVER ultimos_12) - 1) * 100
  END AS ipca_12m
FROM indicadores
WHERE serie = 'ipca'
WINDOW ultimos_12 AS (ORDER BY data ROWS 11 PRECEDING);

-- 4. Juro real: Selic do fim do mês descontada a inflação dos últimos 12 meses
DROP VIEW IF EXISTS juro_real_mensal;
CREATE VIEW juro_real_mensal AS
SELECT mes, ((1 + selic / 100) / (1 + ipca_12m / 100) - 1) * 100 AS juro_real
FROM selic_mensal
JOIN ipca_mensal USING (mes);
