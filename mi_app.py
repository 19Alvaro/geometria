import math
import streamlit as st

st.title("Calculadora calcular cuadrado de un numero")
number = st.number_input("Ingrese un número entero no negativo:", min_value=0, step=1)

if st.button("Calcular el cuadrado"):
    result = math.pow(number, 2)
    st.write(f"El cuadrado de {number} es {result}")

    '''run con streamlit run main.py'''