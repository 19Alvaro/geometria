import math
import streamlit as st

st.title("Calculadora factorial")
number = st.number_input("Ingrese un número entero no negativo:", min_value=0, step=1)

if st.button("Calcular factorial"):
    result = math.factorial(number)
    st.write(f"El factorial de {number} es {result}")

    '''run con streamlit run main.py'''