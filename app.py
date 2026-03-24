import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Calculadora de Fletes", page_icon="🚚")

st.title("🚚 Calculadora de Fletes - NMR 3.5T")
st.write("Calcula el costo de diésel y la ganancia neta para tus viajes.")

# Entradas de datos
col1, col2 = st.columns(2)
with col1:
    distancia = st.number_input("Distancia de ida (km)", min_value=1.0, value=45.0, step=1.0)
with col2:
    peso = st.number_input("Peso de la carga (kg)", min_value=10.0, value=500.0, step=10.0)

# Botón para calcular
if st.button("Calcular Flete", type="primary"):
    
    # 1. Cálculos de Diésel (Ida y vuelta)
    distancia_total = distancia * 2
    galones_usados = distancia_total / 20  # Rendimiento de 20 km/gal
    costo_diesel = galones_usados * 2.82   # Precio del diésel a $2.82
    
    # 2. Lógica de precio por kilómetro según el peso
    if peso <= 1000:
        tarifa_min = 1.20
        tarifa_max = 1.50
    else:
        tarifa_min = 1.50
        tarifa_max = 2.00
        
    cobro_min = distancia * tarifa_min
    cobro_max = distancia * tarifa_max
    
    # 3. Cálculo de ganancias libres
    ganancia_min = cobro_min - costo_diesel
    ganancia_max = cobro_max - costo_diesel

    # 4. Mostrar resultados
    st.divider()
    st.subheader("⛽ Costos Operativos")
    st.info(f"**Gasto de Diésel ({distancia_total} km total):** ${costo_diesel:.2f}")
    
    st.subheader("💰 Tarifas y Ganancias")
    
    col3, col4 = st.columns(2)
    with col3:
        st.success(f"**Cobro Mínimo:** ${cobro_min:.2f}")
        st.write(f"Ganancia libre: ${ganancia_min:.2f}")
        
    with col4:
        st.success(f"**Cobro Ideal:** ${cobro_max:.2f}")
        st.write(f"Ganancia libre: ${ganancia_max:.2f}")