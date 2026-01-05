import math
import streamlit as st

st.title("Calculadora raiz cuadrada")
number = st.number_input("Ingrese un número entero no negativo:", min_value=0, step=1)

if st.button("Calcular raíz cuadrada"):
    result = math.sqrt(number)
    st.write(f"La raíz cuadrada de {number} es {result}")

    '''run con streamlit run main.py'''