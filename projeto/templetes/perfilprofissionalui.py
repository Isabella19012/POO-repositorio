import streamlit as st
from Service import Service
import time
class PerfilProfissionalUI:
    def main():
        st.header("Meus Dados")

        op = Service.profissional_listar_id(st.session_state["usuario_id"])
        id = op.get_id()
        foto = st.file_uploader("Foto (opcional)", type=["jpg", "jpeg", "png"])
        st.markdown("<style>img {border-radius: 100%; object-fit: cover; aspect-ratio: 1/1; border: 2px solid black}</style>", unsafe_allow_html=True)
        if foto is not None:
            st.image(foto, width=250)
        else:
            st.image(Service.foto_obter("profissional", id), width=250)        
        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        especializacao = st.text_input("Informe a nova especialização", op.get_especializacao())
        senha = st.text_input("Informe a nova senha", op.get_senha(),type="password")
        if st.button("Atualizar"):
            try:
                Service.foto_salvar("profissional", id, foto)
                Service.profissional_atualizar(id, nome, email, especializacao, senha)
                st.success("Profissional atualizado com sucesso")
            except ValueError as erro:
                st.error(erro)
            time.sleep(2)