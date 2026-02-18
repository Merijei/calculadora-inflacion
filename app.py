
import streamlit as st
from datetime import datetime, timedelta
import calendar

# -----------------------------
# Funciones auxiliares
# -----------------------------

def siguiente_mes(fecha):
    anio = fecha.year
    mes = fecha.month
    if mes == 12:
        return datetime(anio + 1, 1, 1)
    else:
        return datetime(anio, mes + 1, 1)

def formato_argentino(numero):
    return f"{numero:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def actualizar_por_inflacion(monto, fecha_inicio, fecha_fin, indices):
    inicio = datetime.combine(fecha_inicio, datetime.min.time())
    fin = datetime.combine(fecha_fin, datetime.min.time())

    if inicio > fin:
        raise ValueError("La fecha de inicio no puede ser posterior a la fecha de fin.")

    factor_total = 1.0
    fecha_actual = inicio

    while fecha_actual <= fin:
        mes_inicio = datetime(fecha_actual.year, fecha_actual.month, 1)
        mes_siguiente = siguiente_mes(mes_inicio)
        ultimo_dia_mes = min(mes_siguiente - timedelta(days=1), fin)

        dias_periodo = (ultimo_dia_mes - fecha_actual).days + 1
        dias_mes = calendar.monthrange(fecha_actual.year, fecha_actual.month)[1]

        clave = f"{fecha_actual.year:04d}-{fecha_actual.month:02d}"

        if clave not in indices:
            raise ValueError(f"No hay índice para el mes {clave}")

        factor_mensual = indices[clave]
        factor_diario = factor_mensual ** (1 / dias_mes)
        factor_parcial = factor_diario ** dias_periodo

        factor_total *= factor_parcial
        fecha_actual = mes_siguiente

    return monto * factor_total


# -----------------------------
# Índices reales 
# -----------------------------
indices = {
     "2024-01": 1.217,
    "2024-02": 1.141,
    "2024-03": 1.132,
    "2024-04": 1.098,
    "2024-05": 1.044,
    "2024-06": 1.048,
    "2024-07": 1.051,
    "2024-08": 1.042,
    "2024-09": 1.04,
    "2024-10": 1.032,
    "2024-11": 1.032,
    "2024-12": 1.033,
    "2025-01": 1.031,
    "2025-02": 1.021,
    "2025-03": 1.032,
    "2025-04": 1.023,
    "2025-05": 1.016,
    "2025-06": 1.021,
    "2025-07": 1.025,
    "2025-08": 1.016,
    "2025-09": 1.022,
    "2025-10": 1.022,
    "2025-11": 1.024,
    "2025-12": 1.027,
    "2026-01": 1.031
}


# -----------------------------
# Interfaz Streamlit
# -----------------------------

st.set_page_config(page_title="Calculadora por IPCBA", page_icon="📈")
st.title("Calculadora de inflación según IPC BA")
st.write("Ingresá los datos y obtené el monto actualizado según los índices mensuales de CABA.")

monto = st.number_input("Monto en pesos", min_value=0.0, step=100.0)

inicio = st.date_input("Fecha de inicio")
fin = st.date_input("Fecha de fin o renovación")

if st.button("Calcular"):
    try:
        monto_final = actualizar_por_inflacion(monto, inicio, fin, indices)
        st.success(f"El monto actualizado es: ${formato_argentino(monto_final:,.2f)}")
    except ValueError as e:
        st.error(f"⚠️ {str(e)}")

st.write("Fuente: Instituto de Estadística y Censos de la Ciudad Autónoma de Buenos Aires")

