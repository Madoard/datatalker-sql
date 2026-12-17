import os
import random
import sqlite3
from datetime import datetime, timedelta

DB_NAME = "vendas_ecommerce.db"

def criar_banco():
    # Remove o banco antigo para evitar dados duplicados
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    # 1. Tabela de Clientes
    cursor.execute("""
        CREATE TABLE clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cidade TEXT NOT NULL,
            estado TEXT NOT NULL,
            data_cadastro TEXT NOT NULL
        );
    """)

    # 2. Tabela de Produtos
    cursor.execute("""
        CREATE TABLE produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL
        );
    """)

    # 3. Tabela de Vendas
    cursor.execute("""
        CREATE TABLE vendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id INTEGER NOT NULL,
            cliente_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            data_venda TEXT NOT NULL,
            forma_pagamento TEXT NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (produto_id) REFERENCES produtos (id),
            FOREIGN KEY (cliente_id) REFERENCES clientes (id)
        );
    """)

    # 4. Tabela de Avaliações
    cursor.execute("""
        CREATE TABLE avaliacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            venda_id INTEGER NOT NULL,
            nota INTEGER NOT NULL CHECK (nota BETWEEN 1 AND 5),
            comentario TEXT,
            FOREIGN KEY (venda_id) REFERENCES vendas (id)
        );
    """)

    # --- Inserindo Clientes ---
    clientes = [
        ("Ana Beatriz Silva", "Rio de Janeiro", "RJ", "2025-11-10"),
        ("Carlos Eduardo Souza", "São Paulo", "SP", "2025-12-03"),
        ("Mariana Oliveira", "Belo Horizonte", "MG", "2026-01-15"),
        ("Lucas Ferreira", "Blumenau", "SC", "2026-01-28"),
        ("Juliana Costa", "Curitiba", "PR", "2026-02-11"),
        ("Rafael Almeida", "Salvador", "BA", "2026-02-25"),
        ("Fernanda Rocha", "Recife", "PE", "2026-03-09"),
        ("Gabriel Martins", "Porto Alegre", "RS", "2026-03-21"),
        ("Camila Ribeiro", "Niterói", "RJ", "2026-04-04"),
        ("Bruno Carvalho", "Campinas", "SP", "2026-04-19"),
        ("Larissa Mendes", "Florianópolis", "SC", "2026-05-02"),
        ("Thiago Barbosa", "Fortaleza", "CE", "2026-05-18"),
        ("Beatriz Lima", "Brasília", "DF", "2026-06-07"),
        ("Mateus Araújo", "Goiânia", "GO", "2026-06-22"),
        ("Sofia Castro", "Rio de Janeiro", "RJ", "2026-07-05"),
    ]
    cursor.executemany(
        "INSERT INTO clientes (nome, cidade, estado, data_cadastro) VALUES (?, ?, ?, ?);",
        clientes,
    )

    # --- Inserindo Produtos ---
    produtos = [
        ("Smartphone Galaxy S24", "Eletrônicos", 4500.00, 18),
        ("Notebook Dell Inspiron 15", "Eletrônicos", 3800.00, 12),
        ("Fone Bluetooth Noise Cancelling", "Eletrônicos", 420.00, 35),
        ("Monitor Ultrawide 29\"", "Eletrônicos", 1350.00, 14),
        ("Teclado Mecânico Compacto", "Acessórios", 320.00, 28),
        ("Mouse Sem Fio Ergonômico", "Acessórios", 180.00, 40),
        ("Cadeira Ergonômica Escritório", "Casa e Escritório", 980.00, 10),
        ("Luminária de Mesa LED", "Casa e Escritório", 120.00, 50),
        ("Cafeteira Expresso Elétrica", "Casa e Escritório", 540.00, 16),
        ("Garrafa Térmica Inox 750ml", "Casa e Escritório", 95.00, 60),
        ("Mochila para Notebook Impermeável", "Moda", 210.00, 25),
        ("Jaqueta Corta-Vento", "Moda", 260.00, 22),
        ("Tênis Corrida Leve", "Moda", 390.00, 19),
        ("Livro: Entendendo Algoritmos", "Livros", 85.00, 45),
        ("Livro: Storytelling com Dados", "Livros", 110.00, 30),
    ]
    cursor.executemany(
        "INSERT INTO produtos (nome, categoria, preco, estoque) VALUES (?, ?, ?, ?);",
        produtos,
    )

    # --- Inserindo 60 Vendas ao longo de 2026 ---
    random.seed(42)
    formas_pagamento = ["Pix", "Cartão de Crédito", "Cartão de Débito", "Boleto"]
    pesos_pagamento = [0.40, 0.35, 0.15, 0.10]
    status_opcoes = ["Concluída", "Em processamento", "Cancelada"]
    pesos_status = [0.80, 0.12, 0.08]

    comentarios_bons = [
        "Chegou rápido e em perfeito estado!",
        "Ótimo custo-benefício, recomendo.",
        "Superou minhas expectativas.",
        "Produto excelente, embalagem bem feita.",
        "Muito bom para o dia a dia.",
    ]
    comentarios_medios = [
        "Bom produto, mas a entrega demorou um pouco.",
        "Cumpre o que promete pelo preço.",
    ]
    comentarios_ruins = [
        "Não era exatamente o que eu esperava.",
        "Veio com atraso e suporte lento.",
    ]

    data_inicio = datetime(2026, 1, 5)
    vendas_concluidas_ids = []

    for i in range(60):
        produto_id = random.randint(1, len(produtos))
        cliente_id = random.randint(1, len(clientes))
        quantidade = random.choices([1, 2, 3], weights=[0.70, 0.22, 0.08])[0]
        dias_offset = random.randint(0, 330)
        data_venda = (data_inicio + timedelta(days=dias_offset)).strftime("%Y-%m-%d")
        forma_pagamento = random.choices(formas_pagamento, weights=pesos_pagamento)[0]
        status = random.choices(status_opcoes, weights=pesos_status)[0]

        cursor.execute("""
            INSERT INTO vendas (produto_id, cliente_id, quantidade, data_venda, forma_pagamento, status)
            VALUES (?, ?, ?, ?, ?, ?);
        """, (produto_id, cliente_id, quantidade, data_venda, forma_pagamento, status))

        if status == "Concluída":
            vendas_concluidas_ids.append(cursor.lastrowid)

    # --- Inserindo Avaliações para ~65% das vendas concluídas ---
    for venda_id in vendas_concluidas_ids:
        if random.random() < 0.65:
            nota = random.choices([5, 4, 3, 2, 1], weights=[0.45, 0.30, 0.15, 0.06, 0.04])[0]
            if nota >= 4:
                comentario = random.choice(comentarios_bons)
            elif nota == 3:
                comentario = random.choice(comentarios_medios)
            else:
                comentario = random.choice(comentarios_ruins)

            cursor.execute(
                "INSERT INTO avaliacoes (venda_id, nota, comentario) VALUES (?, ?, ?);",
                (venda_id, nota, comentario),
            )

    conn.commit()
    conn.close()
    print(f"Banco '{DB_NAME}' criado e populado com sucesso!")

if __name__ == "__main__":
    criar_banco()