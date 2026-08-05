import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("pizzas.csv")


modelo = LinearRegression()
x = df[["diametro"]]     #df["diametro"] retorna coluna/ df[["diametro"]] retorna um dataframe
y = df[["preco"]]

modelo.fit(x,y)         #treina o modelo

#criando o site, garante que no terminal esta dentro do enviroment com py -m poetry shell
#depois voce roda py -m poetry run streamlit run app.py

st.title("Prevendo o valor de uma pizza")
st.divider()  #linha embaixo do nome
diametro = st.number_input("Digite o tamanho do diametro da pizza: ")  

if diametro:
    preço_previsto = modelo.predict([[diametro]])[0][0]
    st.write(f"O valor da pizza com diâmetro de {diametro:.2f} cm é de R${preço_previsto:.2f}.") #:.2f arredonda
    st.balloons()





