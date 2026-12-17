import os
import sqlite3
import pandas as pd
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SCHEMA = """
Tabelas do banco SQLite 'vendas_ecommerce.db':
- clientes (id, nome, cidade, estado, data_cadastro)
- produtos (id, nome, categoria, preco, estoque)
- vendas (id, produto_id, cliente_id, quantidade, data_venda, forma_pagamento, status)
  - status possíveis: 'Concluída', 'Em processamento', 'Cancelada'
  - forma_pagamento possíveis: 'Pix', 'Cartão de Crédito', 'Cartão de Débito', 'Boleto'
- avaliacoes (id, venda_id, nota, comentario)
  - nota varia de 1 a 5

Relacionamentos:
- vendas.produto_id = produtos.id
- vendas.cliente_id = clientes.id
- avaliacoes.venda_id = vendas.id
"""

def pergunta_para_sql(pergunta_usuario: str) -> str:
    prompt = f"""
Você é um especialista em SQLite.
Com base apenas no schema abaixo, escreva uma consulta SQL de leitura (apenas SELECT) que responda à pergunta do usuário.
Retorne APENAS o código SQL puro, sem explicações, sem comentários e sem crases (```sql).

{SCHEMA}

Pergunta do usuário: {pergunta_usuario}
"""
    resposta = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    sql_limpo = resposta.text.strip().removeprefix("```sql").removeprefix("```").removesuffix("```").strip()
    return sql_limpo

# NOVO: Trava de segurança para aceitar apenas consultas de leitura
def validar_sql_seguro(sql: str) -> bool:
    sql_upper = sql.strip().upper()
    comandos_proibidos = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
    
    if not sql_upper.startswith("SELECT"):
        return False
    for cmd in comandos_proibidos:
        if cmd in sql_upper:
            return False
    return True

def executar_consulta(sql: str):
    conn = sqlite3.connect("vendas_ecommerce.db")
    try:
        return pd.read_sql_query(sql, conn)
    finally:
        conn.close()

# NOVO: Loop contínuo + tratamento de erros
if __name__ == "__main__":
    print("=== DataTalker SQL (digite 'sair' para encerrar) ===")
    
    while True:
        pergunta = input("\nFaça uma pergunta sobre as vendas: ").strip()
        
        if pergunta.lower() == "sair":
            print("Encerrando. Até mais!")
            break
        if not pergunta:
            continue
        
        try:
            print("\n1. Gerando SQL com o Gemini...")
            sql_gerado = pergunta_para_sql(pergunta)
            print(f"\nSQL gerado:\n{sql_gerado}\n")
            
            # Valida segurança antes de rodar no banco
            if not validar_sql_seguro(sql_gerado):
                print("[BLOQUEADO] Por segurança, apenas consultas SELECT são permitidas.")
                continue
            
            print("2. Executando no banco de dados...")
            resultado = executar_consulta(sql_gerado)
            print("\n=== Resultado ===")
            print(resultado)
            
        except Exception as erro:
            print(f"\n[ERRO] Não foi possível concluir a consulta: {erro}")
            print("Tente reformular a pergunta.")