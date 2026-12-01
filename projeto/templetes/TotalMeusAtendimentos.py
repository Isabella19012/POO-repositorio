import streamlit as st
import pandas as pd
from datetime import date
from Service import Service

class TotalMeusAtendimentosUI:
    def main():
        st.header("Total de Atendimentos")

        data_inicial = st.date_input("Data inicial", value=date.today())
        data_final = st.date_input("Data final", value=date.today())

        if data_inicial > data_final:
            st.error("A data inicial deve ser menor ou igual à data final.")
        else:
            list_prof = Service.total_atendimentos(data_inicial, data_final)
            if len(list_prof) == 0:
                st.write("Nenhum profissional cadastrado.")
            else:
                for i in list_prof:
                    if i['id'] != id:
                        list_prof.pop(i['id'])
                
                df = pd.DataFrame(list_prof)
                st.subheader("Tabela")
                st.dataframe(df, hide_index=True)
                st.subheader("Gráfico")
                st.bar_chart(df, x="nome", y='id')