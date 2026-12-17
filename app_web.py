import streamlit as st
from app_ai import pergunta_para_sql, validar_sql_seguro, executar_consulta

# Configuração básica da página
st.set_page_config(page_title="DataTalker SQL", page_icon="📊", layout="centered")

st.title("📊 DataTalker SQL")
st.write("Faça perguntas em português sobre as vendas e a IA gera e executa o SQL no banco SQLite.")

# Campo de texto para a pergunta
pergunta = st.text_input(
    "Qual é a sua pergunta?",
    placeholder="Ex: Qual categoria teve o maior faturamento?"
)

# Botão para executar
if st.button("Consultar com IA", type="primary"):
    if not pergunta.strip():
        st.warning("Digite uma pergunta antes de consultar.")
    else:
        with st.spinner("Gerando SQL com o Gemini..."):
            try:
                sql_gerado = pergunta_para_sql(pergunta)
                
                # Mostra o SQL gerado em um bloco formatado
                st.subheader("SQL gerado")
                st.code(sql_gerado, language="sql")
                
                # Trava de segurança (apenas SELECT)
                if not validar_sql_seguro(sql_gerado):
                    st.error("Bloqueado por segurança: apenas consultas SELECT são permitidas.")
                else:
                    resultado = executar_consulta(sql_gerado)
                    st.subheader("Resultado")
                    st.dataframe(resultado, use_container_width=True)
                    
            except Exception as erro:
                st.error(f"Não foi possível concluir a consulta: {erro}")