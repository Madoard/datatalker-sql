import sqlite3
import pandas as pd

# 1. Conecta ao banco criado na Etapa 1
conn = sqlite3.connect("vendas_ecommerce.db")

# 2. Define uma consulta SQL usando JOIN para juntar as duas tabelas
query = """
SELECT
    p.nome AS produto,
    p.categoria,
    SUM(v.quantidade) AS total_vendido,
    SUM(v.quantidade * p.preco) AS faturamento_total
FROM vendas v
INNER JOIN produtos p ON v.produto_id = p.id
GROUP BY p.id, p.nome, p.categoria
ORDER BY faturamento_total DESC;
"""

# 3. Executa a query e coloca o resultado direto em uma tabela (DataFrame)
df = pd.read_sql_query(query, conn)

# 4. Exibe o resultado no terminal
print("=== Resultado da Consulta ===")
print(df)

# 5. Fecha a conexão
conn.close()