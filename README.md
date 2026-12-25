<div align="center">

  <p>─────────────────────── ✦ ───────────────────────</p>

  <h1>꒰ა DataTalker SQL ໒꒱</h1>

  <p>
    <i>Aplicação Text-to-SQL em Python com Google Gemini e Streamlit para consultar um banco de dados relacional de e-commerce em linguagem natural.</i>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-FFB7C5?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/SQLite-E6E6FA?style=for-the-badge&logo=sqlite&logoColor=555555" alt="SQLite" />
    <img src="https://img.shields.io/badge/Streamlit-FFD1DC?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
    <img src="https://img.shields.io/badge/Gemini%20API-E6E6FA?style=for-the-badge&logo=google&logoColor=555555" alt="Gemini API" />
  </p>
<p align="center"><b>✦ Acesse o app online clicando abaixo:</b></p>

<p align="center">
  <a href="https://datatalker-sql-ckzyyxm6fgrybubkwxh3my.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/Streamlit_App-FFB7C5?style=for-the-badge&logo=streamlit&logoColor=white" alt="Abrir no Streamlit" />
  </a>
</p>
</div>

<br/>

### ✦ Resumo

Converte perguntas feitas em português para consultas SQLite usando a API do Google Gemini (`google-genai`), valida o comando gerado para permitir apenas leituras seguras (`SELECT`), executa a consulta no banco `vendas_ecommerce.db` e exibe o SQL junto com o resultado em tabela via terminal ou interface web em Streamlit.

### ✦ Tecnologias

- **Python 3.x:** Linguagem principal para orquestração do pipeline Text-to-SQL, validação de segurança e scripts auxiliares.
- **SQLite3:** Banco de dados relacional local (`vendas_ecommerce.db`) com 4 tabelas conectadas por chaves estrangeiras (`clientes`, `produtos`, `vendas` e `avaliacoes`).
- **Google Gemini API (`google-genai`):** Modelo `gemini-3.5-flash-lite` responsável por interpretar o schema do banco e traduzir perguntas em linguagem natural para SQL.
- **Pandas:** Leitura e exibição estruturada dos resultados das consultas em tabelas.
- **Streamlit:** Interface web interativa (`app_web.py`) para enviar perguntas e visualizar o SQL gerado e os dados retornados.
- **python-dotenv:** Carregamento seguro da chave `GEMINI_API_KEY` a partir do arquivo `.env`.

### ✦ Arquitetura e Regras

O pipeline opera em quatro etapas sobre o banco de dados de e-commerce:

- **Modelagem e carga do banco:** O script `setup_db.py` cria e popula `vendas_ecommerce.db` com 4 tabelas (`clientes`, `produtos`, `vendas` e `avaliacoes`), 5 categorias, 15 produtos e 60 vendas distribuídas em 2026.
- **Geração Text-to-SQL:** Envia o `SCHEMA` completo (colunas, valores válidos de `status`/`forma_pagamento` e relacionamentos) junto com a pergunta do usuário para o Gemini gerar apenas a query SQLite.
- **Validação de segurança (`SELECT` only):** Inspeciona e limpa a resposta antes da execução, bloqueando comandos destrutivos como `DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER` e `TRUNCATE`.
- **Execução e exibição:** Roda a consulta validada no SQLite, converte o retorno com Pandas e apresenta a query e a tabela tanto no terminal (`app_ai.py`) quanto na interface web (`app_web.py`).

<p align="center">─────────────────────── · ───────────────────────</p>

### ✦ Como Executar

1. **Pré-requisitos:** Tenha o **Python 3.x** instalado e instale as dependências:
   ```bash
   pip install google-genai python-dotenv pandas streamlit
   ```
2. **Clone o repositório:**
   ```bash
   git clone [https://github.com/Madoard/datatalker-sql.git](https://github.com/Madoard/datatalker-sql.git)
   cd datatalker-sql
   ```
3. **Configure a chave da API:**
   Crie um arquivo `.env` na raiz do projeto com a sua chave do Google Gemini:
   ```env
   GEMINI_API_KEY=sua_chave_aqui
   ```
4. **Gere o banco de dados:**
   ```bash
   python setup_db.py
   ```
5. **Execute a aplicação:**
   - Via interface web (Streamlit):
     ```bash
     python -m streamlit run app_web.py
     ```
   - Via terminal:
     ```bash
     python app_ai.py
     ```

### ✦ Exemplos de Perguntas

```text
- Qual estado gerou o maior faturamento em vendas concluídas?
- Quais são os 3 clientes que mais gastaram e quantas compras cada um fez?
- Qual categoria tem a melhor nota média de avaliação?
- Qual a forma de pagamento mais usada em valor total?
```

<p align="center">─────────────────────── · ───────────────────────</p>

### ✦ Como Foi Construído

Os arquivos principais do projeto são [app_ai.py](app_ai.py), [app_web.py](app_web.py) e [setup_db.py](setup_db.py), operando sobre o banco [vendas_ecommerce.db](vendas_ecommerce.db):

- **Criação e população (`setup_db.py`):** Define as tabelas relacionais com `PRAGMA foreign_keys = ON;`, insere clientes, produtos, vendas e avaliações realistas e utiliza `random.seed(42)` para manter os dados reproduzíveis.
- **Lógica de IA e segurança (`app_ai.py`):** Inicializa o cliente `genai.Client()` com a chave do `.env`, envia o prompt com o `SCHEMA` ao Gemini, limpa eventuais marcações markdown da resposta e aplica a trava para aceitar somente comandos `SELECT`.
- **Interface web (`app_web.py`):** Reaproveita as funções de `app_ai.py` para oferecer uma interface limpa no navegador com Streamlit, exibindo o SQL gerado e o DataFrame com os resultados.

<br/>

<div align="center">
  <p>°•. ✦ .•° ────── ꒰ ✦ ꒱ ────── °•. ✦ .•°</p>
  <p><i>Feito por <b>Eduarda Gonçalves</b></i></p>
</div>
