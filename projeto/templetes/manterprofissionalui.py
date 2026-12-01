import streamlit as st
import pandas as pd
import time
from Service import Service

class ManterProfissionalUI:
    def main():
        st.header("Cadastro de Profissionais")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterProfissionalUI.listar()
        with tab2: ManterProfissionalUI.inserir()
        with tab3: ManterProfissionalUI.atualizar()
        with tab4: ManterProfissionalUI.excluir()
    def listar():
        profissional = Service.profissional_listar()
        if len(profissional) == 0: st.write("Nenhum profissional cadastrado")
        else:
            list_dic = []
            for obj in profissional: list_dic.append(obj.to_json())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
    def inserir():
        foto = st.file_uploader("Foto (opcional)", type=["jpg", "jpeg", "png"], key="foto_inserir_prof")
        if foto is not None:
            st.image(foto, width=250)
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        senha = st.text_input("Informe a senha: ")
        especialidade = st.text_input("Informe a especialidade")
        if st.button("Inserir"):
            try:
                Service.profissional_inserir(nome, email, especialidade, senha)
                profissionais=Service.profissional_listar()
                ultimo_id = profissionais[-1].get_id()
                Service.foto_salvar("profissional", ultimo_id, foto)
                st.success("Profissional inserido com sucesso")
            except ValueError as erro:
                st.error(erro)
            time.sleep(2)
            st.rerun()
    def atualizar():
        profissional = Service.profissional_listar()
        if len(profissional) == 0: st.write("Nenhum profissional cadastrado")
        else:
            op = st.selectbox("Atualização de profissional", profissional)
            foto = st.file_uploader("Foto (opcional)", type=["jpg", "jpeg", "png"])
            st.markdown("<style>img {border-radius: 100%; object-fit: cover; aspect-ratio: 1/1; border: 2px solid black}</style>", unsafe_allow_html=True)
            if foto is not None:
                st.image(foto, width=150)
            else:
                st.image(Service.foto_obter("profissional", op.get_id()), width=150)

            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            senha = st.text_input("Nova senha", op.get_senha())
            especialidade = st.text_input("Nova especialidade", op.get_especializacao())
            if st.button("Atualizar"):
                id = op.get_id()
                try:
                    Service.foto_salvar("profissional", id, foto)
                    Service.profissional_atualizar(int(id), nome, email, especialidade, senha)
                    st.success("Profissional atualizado com sucesso")
                except ValueError as erro:
                    st.error(erro)
                time.sleep(2)
                st.rerun()
    def excluir():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            op = st.selectbox("Exclusão de profissional", profissionais)
            if st.button("Excluir"):
                id = op.get_id()
                try:
                    Service.profissional_excluir(id)
                    st.success("Profissional excluído com sucesso")
                except ValueError as erro:
                    st.error(erro)
                time.sleep(2)
                st.rerun()
