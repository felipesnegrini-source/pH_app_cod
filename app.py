# Elaboração do site realizando o importe das bibliotecas
import pandas as pd
import streamlit as st
st.title("🧪  Seja bem vindo, vamos calcular o pH 🧪 !")
st.markdown("Estes programa realiza uma conversão de um valor dado em **milivolts (mV)** e apresneta seu valor de **pH** e seu carater **ácido, neutro ou básico**.")
# Criando o comando que receba os valores em mV e colocando os valores das constantes R (constante de gás), T(temperatura em Kelvin que é 25°C) e F (constante de Farday)
mV= st.number_input("informe o valor em milivolts (mV) requisitado:", value=0.0, step=0.1, format="%.2f")
R=8.314
T=298.15
F=96485.3329
# o lavor criado chamado fator realiza um calculo onde ele descobre quanto vale em milivolts uma variação de 1 unidade de pH dessa forma fazendo o programa calcular o pH usando a formula de Nernst em parte.
fator = (2.3026 * R * T / F) * 1000
pH = 7.0 - (mV / fator)
# Para o programa reconhecer qual o caráter foi colocado uma margem de 6.9 e 7.1 para neutro e uma pequena representção de cores
st.success(f"O valor do pH encontrado é: **{pH:.2f} pH**")
if pH >= 6.9 and pH <= 7.1:
    st.success ("O caráter do pH é: **Neutro**")
elif pH < 6.9:
    st.error("O caráter do pH é: **Ácido**")
elif pH > 7.1:
    st.info("O caráter do pH é: **Básico**")
# Nessa parte foi realizado a criação de uma tabela que apresente os resultados com cores correspondentes
dados = {
    "Medidas": ["Milivolts (mV)", "pH Calculado"],
    "Valor": [mV, pH]
}
df = pd.DataFrame(dados)
def colorir_ph(val):
    if isinstance(val, float) and val < 6.9:
        color = "red"
    elif isinstance(val, float) and val > 7.1:
        color = "blue"
    else:
        color = "black"
        
    return f"background-color: {color}; color: white;"
st.dataframe(df.style.map(colorir_ph, subset=["Valor"]))