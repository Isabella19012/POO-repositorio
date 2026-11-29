import streamlit as st
from Service import Service
from pathlib import Path
import time
class PerfilClienteUI:
    def main():
        st.header("Meus Dados")
        op = Service.cliente_listar_id(st.session_state["usuario_id"])
        id = op.get_id()
        foto = st.file_uploader("Foto (opcional)", type=["jpg", "jpeg", "png"])
<<<<<<< HEAD
        st.markdown("<style>img {border-radius: 100%; object-fit: cover; aspect-ratio: 1/1; border: 2px solid black}</style>", unsafe_allow_html=True)
        if foto is not None:
            st.image(foto, width=150)
        else:
            st.image(Service.foto_obter("cliente", id), width=150)
=======
        Service.foto_salvar(type, op.get_id(), foto)
        st.markdown("<style>img {border-radius: 100%; object-fit: cover; aspect-ratio: 1/1; border: 2px solid black}</style>", unsafe_allow_html=True)

        st.image(foto, width=150)
        
>>>>>>> 617034a1a9f8b7b4e5a27a67a4b08556f75c3bd1
        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        fone = st.text_input("Informe o novo fone", op.get_fone())
        senha = st.text_input("Informe a nova senha", op.get_senha(),type="password")
        if st.button("Atualizar"):
            try:
                Service.foto_salvar("cliente", id, foto)
                Service.cliente_atualizar(id, nome, email, senha, fone,0)
                st.success("Cliente atualizado com sucesso")
                time.sleep(2)
            except ValueError as erro:
                st.error(erro)
