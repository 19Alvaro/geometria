import streamlit as st
import math
st.title("Calculadora de área y perímetro")
#seleccionar figura
figure = st.selectbox("Seleccione una figura geométrica:", ("Cuadrado", "Círculo", "Rectángulo", "Triángulo"))

st.write("-----------------")
if figure == "Círculo":
    radius = st.number_input("Ingrese el radio del círculo:", min_value=0.0)
    if st.button("Calcular área y perímetro"):
        area = math.pi * radius ** 2
        perimeter = 2 * math.pi * radius
        st.write(f"El área del círculo es {area}")
        st.write(f"El perímetro del círculo es {perimeter}")

elif figure == "Cuadrado":
    side = st.number_input("Ingrese la longitud del lado del cuadrado:", min_value=0.0)
    if st.button("Calcular área y perímetro"):
        area = side ** 2
        perimeter = 4 * side
        st.write(f"El área del cuadrado es {area}")
        st.write(f"El perímetro del cuadrado es {perimeter}")

elif figure == "Rectángulo":
    base = st.number_input("Ingrese la base del rectángulo:", min_value=0.0)
    height = st.number_input("Ingrese la altura del rectángulo:", min_value=0.0)
    if st.button("Calcular área y perímetro"):
        area = base * height
        perimeter = 2 * (base + height)
        st.write(f"El área del rectángulo es {area}")
        st.write(f"El perímetro del rectángulo es {perimeter}")

elif figure == "Triángulo":
    base = st.number_input("Ingrese la base del triángulo:", min_value=0.0)
    lado = st.number_input("Ingrese la altura del triángulo:", min_value=0.0)
    if st.button("Calcular área"):
        area = (base * lado )/2
        perimetro = lado + lado  + lado 
        st.write(f"El área del triángulo es {area}")
        st.write(f"El perímetro del triángulo es {perimetro}")


