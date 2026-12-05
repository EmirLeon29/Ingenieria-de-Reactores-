import streamlit as st
import streamlit.components.v1 as components
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Configuración global de toda la aplicación
st.set_page_config(
    page_title="Ingenieria de Reactores",
    page_icon="🥼",
    layout="wide",
)

# =====================================================================
# PALETA (fondos hueso/platino · acentos azul marino)
# =====================================================================
HUESO, PLATINO, CAMPO, BORDE = "#F4F0E6", "#ECEAE3", "#FBFAF6", "#CFCABB"
NAVY, AZUL, ACERO, CLARO, GRIS_AZUL = "#0B2545", "#13315C", "#4F6D9A", "#8DA9C4", "#7F8FA6"

CSS = """
<style>
:root{--hueso:#F4F0E6;--platino:#ECEAE3;--platino2:#E2DFD6;--borde:#CFCABB;--campo:#FBFAF6;
      --navy:#0B2545;--azul:#13315C;--acero:#4F6D9A;--claro:#8DA9C4;}
.stApp, [data-testid="stAppViewContainer"]{background:var(--hueso);color:var(--navy);}
[data-testid="stHeader"]{background:transparent;}
.block-container{padding-top:1.4rem;max-width:1150px;}
h1,h2,h3,h4,h5,h6{color:var(--navy)!important;}
.stMarkdown, .stMarkdown p, .stMarkdown li, [data-testid="stWidgetLabel"] p{color:var(--navy);}
[data-testid="stWidgetLabel"] p{font-weight:600;}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p{color:#3E5275;}
hr{border-color:var(--borde)!important;}

/* Encabezado */
.hero{background:linear-gradient(135deg,#0B2545 0%,#13315C 60%,#1F4A85 100%);border-radius:18px;padding:24px 30px;margin-bottom:16px;}
.hero h1{color:#F4F0E6!important;margin:0;font-size:2rem;line-height:1.2;}
.hero p{color:#C9D6EA!important;margin:6px 0 0 0;font-size:1rem;}

/* Indicador de pasos */
.stepper{display:flex;align-items:center;flex-wrap:wrap;margin:4px 0 18px 0;}
.step{display:flex;align-items:center;gap:8px;color:#6B7A93;font-weight:600;font-size:.92rem;}
.step .dot{width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;
           background:var(--platino2);color:var(--azul);border:2px solid var(--borde);font-weight:700;}
.step.active{color:var(--navy);}
.step.active .dot{background:var(--navy);color:#F4F0E6;border-color:var(--navy);box-shadow:0 0 0 4px rgba(11,37,69,.15);}
.step.done{color:var(--azul);}
.step.done .dot{background:var(--acero);color:#fff;border-color:var(--acero);}
.step-line{flex:1 1 28px;min-width:22px;height:2px;background:var(--borde);margin:0 10px;}
.step-line.done{background:var(--acero);}

/* Tarjetas por paso */
[class*="st-key-card_"]{background:var(--platino);border:1px solid var(--borde);border-radius:16px;
                        padding:1.1rem 1.3rem;margin-bottom:.9rem;}
.paso-titulo{display:flex;align-items:center;gap:14px;margin-bottom:.7rem;}
.paso-titulo .badge{min-width:38px;height:38px;border-radius:50%;background:var(--navy);color:#F4F0E6;
                    display:flex;align-items:center;justify-content:center;font-weight:700;font-size:1.1rem;}
.paso-titulo .t{font-size:1.25rem;font-weight:700;color:var(--navy);line-height:1.2;}
.paso-titulo .s{font-size:.9rem;color:#3E5275;}
.sub{font-weight:700;color:var(--azul);margin:.4rem 0 .3rem 0;padding-bottom:3px;border-bottom:2px solid var(--claro);display:inline-block;}
.ancla{scroll-margin-top:70px;height:0;}

/* Campos */
div[data-baseweb="select"] > div{background-color:var(--campo)!important;border:1.5px solid var(--azul)!important;border-radius:10px!important;}
div[data-baseweb="select"] *{color:var(--navy)!important;}
div[data-baseweb="input"], div[data-baseweb="base-input"]{background-color:var(--campo)!important;border-radius:10px!important;}
div[data-baseweb="input"]{border:1.5px solid var(--azul)!important;}
div[data-baseweb="input"] input{color:var(--navy)!important;background-color:var(--campo)!important;}
[data-testid="stNumberInput"] button{background:var(--platino2)!important;color:var(--navy)!important;}
div[data-baseweb="popover"] ul{background:var(--campo)!important;}
li[role="option"]{color:var(--navy)!important;}
li[role="option"]:hover, li[role="option"][aria-selected="true"]{background:#D9E2F0!important;}
div[data-testid="stSlider"] div[role="slider"]{background-color:var(--navy)!important;}

/* Opciones tipo botón (radio) */
div[role="radiogroup"]{gap:.5rem;}
div[role="radiogroup"] label{background:var(--campo);border:1.5px solid var(--azul);border-radius:999px;padding:4px 14px;}
div[role="radiogroup"] label:has(input:checked){background:var(--navy)!important;}
div[role="radiogroup"] label:has(input:checked) *{color:#F4F0E6!important;}

/* Botones */
button[kind="primary"], button[data-testid="stBaseButton-primary"],
.stDownloadButton button{background:var(--navy)!important;color:#F4F0E6!important;border:none!important;border-radius:10px!important;font-weight:600;}
button[kind="primary"]:hover, button[data-testid="stBaseButton-primary"]:hover,
.stDownloadButton button:hover{background:var(--azul)!important;}
button[kind="primary"] *, button[data-testid="stBaseButton-primary"] *, .stDownloadButton button *{color:#F4F0E6!important;}
button[kind="secondary"], button[data-testid="stBaseButton-secondary"]{background:transparent!important;color:var(--navy)!important;
    border:1.5px solid var(--navy)!important;border-radius:10px!important;font-weight:600;}
button[kind="secondary"]:hover, button[data-testid="stBaseButton-secondary"]:hover{background:#DCE4F0!important;}

/* Resultados */
[data-testid="stMetric"]{background:var(--platino);border:1px solid var(--borde);border-left:5px solid var(--navy);
                         border-radius:12px;padding:12px 16px;}
[data-testid="stMetricValue"]{color:var(--navy);}
[data-testid="stMetricLabel"] p{color:#3E5275;}
[data-testid="stAlert"]{background:#E3E9F3!important;border:1px solid #B8C6DE;border-radius:12px;}
[data-testid="stAlert"] *{color:var(--navy)!important;}
[data-testid="stTable"] table{background:var(--campo);}
[data-testid="stTable"] th{background:var(--platino2);color:var(--navy);}
[data-testid="stTable"] td{color:var(--navy);}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# =====================================================================
# CONSTANTES Y CATÁLOGOS
# =====================================================================
R_ATM = 0.082057   # L·atm/(mol·K)
R_J = 8.314        # J/(mol·K)

ORDENES = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
ARREGLOS = ["Tanque Individual", "Tanques en Serie", "Tanques en Paralelo"]
TIPOS = ["RTCA (Mezcla Completa)", "RTFP (Flujo Pistón)"]
FASES = ["Líquida", "Gas ideal"]
OBJETIVOS = ["Conversión (X)", "Tiempo de permanencia total (τ)"]
DATOS_CONOCIDOS = ["τ total (min)", "Volumen total V (L)"]

# factores a unidades base: atm | L/min | mol/min | g/min
PRES = {"atm": 1.0, "bar": 1 / 1.01325, "kPa": 1 / 101.325, "psi": 1 / 14.696}
FLUJOS = {
    "Volumétrico": {"L/min": 1.0, "L/h": 1 / 60, "m³/h": 1000 / 60, "m³/min": 1000.0},
    "Molar (de A)": {"mol/min": 1.0, "mol/h": 1 / 60, "kmol/h": 1000 / 60, "kmol/min": 1000.0},
    "Másico (de A)": {"g/min": 1.0, "g/h": 1 / 60, "kg/h": 1000 / 60, "kg/min": 1000.0},
}
AYUDA_FLUJO = {
    "Volumétrico": "Caudal total Q de la corriente que entra al sistema.",
    "Molar (de A)": "Flujo molar del reactivo A en la alimentación (FA0).",
    "Másico (de A)": "Flujo másico del reactivo A; se convierte a molar con su masa molar.",
}

DEFAULTS = dict(
    arreglo="Tanque Individual", tipo=TIPOS[0], n_tanques=3,
    orden=1.0, k_ref=0.25, usar_arr=False, ea=50.0, t_ref=25.0,
    fase="Líquida", ca0=1.0, y_a0=1.0,
    temp=25.0, t_unit="°C", pres=1.0, p_unit="atm",
    flujo_tipo="Volumétrico", flujo_unit="L/min", flujo_val=10.0, mw=60.0,
    objetivo=OBJETIVOS[0], dato=DATOS_CONOCIDOS[0], tau=5.0, vol=50.0, x_pct=80.0,
)


def k_unidades(n):
    if n == 0:
        return "mol/(L·min)"
    if n == 1:
        return "1/min"
    if n == 2:
        return "L/(mol·min)"
    return f"(mol/L)^{1 - n:g} · 1/min"


def idx(opciones, valor):
    return opciones.index(valor) if valor in opciones else 0


# =====================================================================
# MOTOR DE CÁLCULO  (-rA = k·CA^n, densidad constante, isotérmico)
# =====================================================================
def ca_cstr(ca_in, tau, k, n):
    """Concentración de salida de un RTCA: CA_in - CA = k·τ·CA^n (bisección)."""
    ca_in, tau = np.broadcast_arrays(np.asarray(ca_in, float), np.asarray(tau, float))
    if n == 0:
        return np.maximum(ca_in - k * tau, 0.0)
    lo = np.zeros(ca_in.shape)
    hi = ca_in.copy()
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        f = ca_in - mid - k * tau * mid ** n   # decreciente en mid
        pos = f > 0
        lo = np.where(pos, mid, lo)
        hi = np.where(pos, hi, mid)
    return 0.5 * (lo + hi)


def ca_pfr(ca_in, tau, k, n):
    """Concentración de salida de un RTFP: solución analítica de dC/dτ = -k·C^n."""
    ca_in, tau = np.broadcast_arrays(np.asarray(ca_in, float), np.asarray(tau, float))
    if n == 1:
        return ca_in * np.exp(-k * tau)
    with np.errstate(all="ignore"):
        base = ca_in ** (1 - n) + (n - 1) * k * tau
        return np.where(base > 0, base ** (1 / (1 - n)), 0.0)


def conversion_desde_tau(es_rtca, paralelo, n_et, ca0, tau_total, k, n):
    tau_total = np.asarray(tau_total, float)
    etapas = 1 if paralelo else n_et
    tau_i = tau_total if paralelo else tau_total / n_et
    ca = np.full(tau_total.shape, float(ca0))
    for _ in range(etapas):
        ca = ca_cstr(ca, tau_i, k, n) if es_rtca else ca_pfr(ca, tau_i, k, n)
    return 1 - ca / ca0


def tau_requerida(es_rtca, paralelo, n_et, ca0, x, k, n):
    ca_t = ca0 * (1 - x)
    if not es_rtca:
        if n == 1:
            return np.log(ca0 / ca_t) / k
        return (ca0 ** (1 - n) - ca_t ** (1 - n)) / ((1 - n) * k)
    tau_unico = (ca0 - ca_t) / (k * ca_t ** n)
    if paralelo or n_et == 1:
        return float(tau_unico)
    lo, hi = 0.0, float(tau_unico)   # el total en serie nunca supera al de un solo tanque
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if float(conversion_desde_tau(True, False, n_et, ca0, mid, k, n)) < x:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def perfil(es_rtca, paralelo, n_et, ca0, tau_total, k, n):
    """Lista de (CA_entrada, CA_salida, τ_i) por reactor."""
    tau_i = tau_total if paralelo else tau_total / n_et
    paso = (lambda c: float(ca_cstr(c, tau_i, k, n))) if es_rtca else (lambda c: float(ca_pfr(c, tau_i, k, n)))
    filas, ca = [], ca0
    if paralelo:
        c_out = paso(ca0)
        return [(ca0, c_out, tau_i)] * n_et
    for _ in range(n_et):
        c_out = paso(ca)
        filas.append((ca, c_out, tau_i))
        ca = c_out
    return filas


def preparar(p):
    if p["t_unit"] == "°C":
        T, Tref = p["temp"] + 273.15, p["t_ref"] + 273.15
    else:
        T, Tref = p["temp"], p["t_ref"]
    P_atm = p["pres"] * PRES[p["p_unit"]]

    k = p["k_ref"]
    if p["usar_arr"]:
        k = k * np.exp(-p["ea"] * 1000 / R_J * (1 / T - 1 / Tref))

    ca0 = p["ca0"] if p["fase"] == "Líquida" else p["y_a0"] * P_atm / (R_ATM * T)

    val = p["flujo_val"] * FLUJOS[p["flujo_tipo"]][p["flujo_unit"]]
    if p["flujo_tipo"] == "Volumétrico":
        Q = val
        FA0 = ca0 * Q
    elif p["flujo_tipo"] == "Molar (de A)":
        FA0 = val
        Q = FA0 / ca0
    else:
        FA0 = val / p["mw"]
        Q = FA0 / ca0
    return dict(T=T, P_atm=P_atm, k=k, ca0=ca0, Q=Q, FA0=FA0)


def calcular(p):
    d = preparar(p)
    es_rtca = "RTCA" in p["tipo"]
    paralelo = p["arreglo"] == "Tanques en Paralelo"
    N = 1 if p["arreglo"] == "Tanque Individual" else p["n_tanques"]
    n, k, ca0 = p["orden"], d["k"], d["ca0"]

    if p["objetivo"] == OBJETIVOS[0]:
        tau = p["tau"] if p["dato"] == DATOS_CONOCIDOS[0] else p["vol"] / d["Q"]
    else:
        tau = tau_requerida(es_rtca, paralelo, N, ca0, p["x_pct"] / 100, k, n)

    filas = perfil(es_rtca, paralelo, N, ca0, tau, k, n)
    ca_final = filas[-1][1]
    x_final = 1 - ca_final / ca0
    V_total = tau * d["Q"]   # en paralelo: N ramas con Q/N y τ cada una → mismo V total
    d.update(es_rtca=es_rtca, paralelo=paralelo, N=N, n=n, tau=tau, filas=filas,
             ca_final=ca_final, x=x_final, V=V_total, V_i=V_total / N,
             FA_out=d["FA0"] * (1 - x_final), rA_out=k * ca_final ** n)
    return d


# =====================================================================
# COMPONENTES DE INTERFAZ
# =====================================================================
def tarjeta(nombre):
    """Contenedor con estilo de tarjeta (hueso/platino)."""
    try:
        return st.container(key=f"card_{nombre}")
    except TypeError:                      # versiones antiguas de Streamlit
        return st.container(border=True)


def encabezado(actual, subtitulo="Calculadora de reactores ideales · RTCA y RTFP · órdenes de reacción 0 a 3"):
    pasos = ["Sistema y cinética", "Caudales", "Condiciones y objetivo", "Resultados"]
    html = ""
    for i, t in enumerate(pasos, start=1):
        clase = "done" if i < actual else ("active" if i == actual else "")
        punto = "✓" if i < actual else str(i)
        if i > 1:
            html += f'<div class="step-line {"done" if i <= actual else ""}"></div>'
        html += f'<div class="step {clase}"><span class="dot">{punto}</span><span>{t}</span></div>'
    st.markdown(f'<div class="hero"><h1>🥼 Ingeniería de Reactores</h1><p>{subtitulo}</p></div>',
                unsafe_allow_html=True)
    st.markdown(f'<div class="stepper">{html}</div>', unsafe_allow_html=True)


def titulo_paso(n, titulo, sub):
    st.markdown(f'<div class="paso-titulo"><span class="badge">{n}</span>'
                f'<div><div class="t">{titulo}</div><div class="s">{sub}</div></div></div>',
                unsafe_allow_html=True)


def subtitulo(texto):
    st.markdown(f'<div class="sub">{texto}</div>', unsafe_allow_html=True)


def ancla(nombre):
    st.markdown(f'<div id="{nombre}" class="ancla"></div>', unsafe_allow_html=True)


def scroll_a(nombre):
    """Desliza suavemente la página hacia la sección recién desplegada."""
    try:
        components.html(
            "<script>setTimeout(function(){try{var e=window.parent.document.getElementById('" + nombre + "');"
            "if(e){e.scrollIntoView({behavior:'smooth',block:'start'});}}catch(err){}},250);</script>",
            height=0,
        )
    except Exception:
        pass


def avanzar(paso_nuevo):
    st.session_state["paso"] = paso_nuevo
    st.session_state["scroll"] = f"paso-{paso_nuevo}"
    st.rerun()


def estilo_grafica(fig, ax):
    fig.patch.set_facecolor(PLATINO)
    ax.set_facecolor(CAMPO)
    for s in ax.spines.values():
        s.set_color(NAVY)
    ax.tick_params(colors=NAVY)
    ax.xaxis.label.set_color(NAVY)
    ax.yaxis.label.set_color(NAVY)
    ax.title.set_color(NAVY)
    ax.grid(linestyle="--", alpha=0.6, color=BORDE)
    ax.set_axisbelow(True)


def leyenda(ax):
    lg = ax.legend(fontsize=8, facecolor=CAMPO, edgecolor=BORDE)
    for t in lg.get_texts():
        t.set_color(NAVY)


# =====================================================================
# PÁGINA 1: CAPTURA DE DATOS (se despliega por pasos hacia abajo)
# =====================================================================
def pagina_entrada():
    p = st.session_state.get("params", DEFAULTS)
    paso = st.session_state.get("paso", 1)
    encabezado(paso)

    # ------------------------------------------------ PASO 1
    with tarjeta("paso1"):
        titulo_paso(1, "Sistema de reactores y cinética",
                    "Define cómo están dispuestos los reactores y qué reacción ocurre.")
        c1, c2 = st.columns(2)
        with c1:
            subtitulo("Reactores")
            arreglo = st.selectbox("Arreglo de reactores", ARREGLOS, index=idx(ARREGLOS, p["arreglo"]))
            tipo = st.selectbox("Tipo de reactor", TIPOS, index=idx(TIPOS, p["tipo"]))
            if arreglo == "Tanque Individual":
                n_tanques = 1
            else:
                n_tanques = st.slider("Cantidad de reactores (N)", 2, 10, max(2, int(p["n_tanques"])))
                st.caption("Los N reactores son idénticos (mismo volumen).")
        with c2:
            subtitulo("Cinética")
            orden = st.selectbox("Orden de reacción (n)", ORDENES, index=idx(ORDENES, p["orden"]),
                                 format_func=lambda v: f"{v:g}")
            st.caption("Reacción A → productos, con  −rA = k·CA^n")
            k_ref = st.number_input("Constante cinética k", min_value=0.0001,
                                    value=float(p["k_ref"]), step=0.05, format="%.4f",
                                    help="Si activas Arrhenius en el paso 3, este valor se toma como k a la "
                                         "temperatura de referencia.")
            st.caption(f"Unidades de k: **{k_unidades(orden)}**")
        if paso == 1:
            if st.button("Continuar a caudales ⬇", key="ir_paso2", type="primary"):
                avanzar(2)

    # ------------------------------------------------ PASO 2
    if paso >= 2:
        ancla("paso-2")
        with tarjeta("paso2"):
            titulo_paso(2, "Caudales de alimentación",
                        "Indica cómo conoces el flujo que entra al sistema.")
            flujo_tipo = st.radio("Tipo de flujo", list(FLUJOS), index=idx(list(FLUJOS), p["flujo_tipo"]),
                                  horizontal=True)
            st.caption(AYUDA_FLUJO[flujo_tipo])
            unidades = list(FLUJOS[flujo_tipo])
            a, b = st.columns([2, 1])
            flujo_val = a.number_input("Flujo", min_value=0.0001, value=float(p["flujo_val"]), step=1.0)
            flujo_unit = b.selectbox("Unidad", unidades, index=idx(unidades, p["flujo_unit"]))
            mw = float(p["mw"])
            if flujo_tipo == "Másico (de A)":
                mw = st.number_input("Masa molar de A (g/mol)", min_value=0.01, value=mw, step=1.0)
            if paso == 2:
                if st.button("Continuar a condiciones ⬇", key="ir_paso3", type="primary"):
                    avanzar(3)

    # ------------------------------------------------ PASO 3
    if paso >= 3:
        ancla("paso-3")
        with tarjeta("paso3"):
            titulo_paso(3, "Condiciones de operación y objetivo",
                        "Temperatura, presión, fase de la alimentación y qué quieres calcular.")

            subtitulo("Temperatura y presión")
            a1, a2, a3, a4 = st.columns([2, 1, 2, 1])
            temp = a1.number_input("Temperatura", value=float(p["temp"]), step=5.0)
            t_unit = a2.selectbox("Unidad T", ["°C", "K"], index=idx(["°C", "K"], p["t_unit"]))
            pres = a3.number_input("Presión", min_value=0.001, value=float(p["pres"]), step=0.5)
            p_unit = a4.selectbox("Unidad P", list(PRES), index=idx(list(PRES), p["p_unit"]))

            usar_arr = st.checkbox("Corregir k con la temperatura (Arrhenius)", value=p["usar_arr"])
            ea, t_ref = float(p["ea"]), float(p["t_ref"])
            if usar_arr:
                e1, e2 = st.columns(2)
                ea = e1.number_input("Energía de activación Ea (kJ/mol)", min_value=0.0, value=ea, step=5.0)
                t_ref = e2.number_input(f"Temperatura a la que se midió k ({t_unit})", value=t_ref, step=5.0)

            subtitulo("Fase y composición de la alimentación")
            fase = st.radio("Fase de la alimentación", FASES, index=idx(FASES, p["fase"]), horizontal=True)
            ca0, y_a0 = float(p["ca0"]), float(p["y_a0"])
            T_K = temp + 273.15 if t_unit == "°C" else temp
            if fase == "Líquida":
                ca0 = st.number_input("Concentración inicial CA0 (mol/L)", min_value=0.0001, value=ca0, step=0.1)
                st.caption("En fase líquida la presión no entra al cálculo.")
            else:
                y_a0 = st.number_input("Fracción molar de A en la alimentación (yA0)",
                                       min_value=0.001, max_value=1.0, value=y_a0, step=0.05)
                if T_K > 0:
                    ca0_calc = y_a0 * pres * PRES[p_unit] / (R_ATM * T_K)
                    st.caption(f"CA0 = yA0·P/(R·T) = **{ca0_calc:.4f} mol/L**")

            subtitulo("¿Qué deseas calcular?")
            objetivo = st.radio("Objetivo", OBJETIVOS, index=idx(OBJETIVOS, p["objetivo"]), horizontal=True)
            dato, tau, vol, x_pct = p["dato"], float(p["tau"]), float(p["vol"]), float(p["x_pct"])
            if objetivo == OBJETIVOS[0]:
                dato = st.radio("Dato conocido", DATOS_CONOCIDOS, index=idx(DATOS_CONOCIDOS, p["dato"]),
                                horizontal=True)
                if dato == DATOS_CONOCIDOS[0]:
                    tau = st.number_input("Tiempo de permanencia total τ (min)", min_value=0.1, value=tau, step=0.5)
                else:
                    vol = st.number_input("Volumen total V (L)", min_value=0.1, value=vol, step=5.0)
            else:
                x_pct = st.slider("Conversión deseada (%)", 1.0, 99.0, x_pct)

            st.info("Supuestos: isotérmico, densidad constante (sin cambio de volumen por reacción) "
                    "y reactores ideales. En fase gas, CA0 se obtiene con gas ideal.")

            temp_invalida = T_K <= 0
            if temp_invalida:
                st.error("La temperatura debe ser mayor que el cero absoluto.")
            if st.button("Calcular ➜", type="primary", disabled=temp_invalida):
                st.session_state["params"] = dict(
                    arreglo=arreglo, tipo=tipo, n_tanques=n_tanques, orden=orden, k_ref=k_ref,
                    usar_arr=usar_arr, ea=ea, t_ref=t_ref, fase=fase, ca0=ca0, y_a0=y_a0,
                    temp=temp, t_unit=t_unit, pres=pres, p_unit=p_unit,
                    flujo_tipo=flujo_tipo, flujo_unit=flujo_unit, flujo_val=flujo_val, mw=mw,
                    objetivo=objetivo, dato=dato, tau=tau, vol=vol, x_pct=x_pct,
                )
                st.session_state["pagina"] = "resultados"
                st.session_state["paso"] = 3
                st.rerun()

    destino = st.session_state.pop("scroll", None)
    if destino:
        scroll_a(destino)


# =====================================================================
# PÁGINA 2: RESULTADOS
# =====================================================================
def pagina_resultados():
    p = st.session_state["params"]
    r = calcular(p)
    n, k, ca0 = r["n"], r["k"], r["ca0"]

    encabezado(4, f"{p['arreglo']} · {p['tipo']} · N = {r['N']} · orden n = {n:g}")
    if st.button("⬅ Modificar datos"):
        st.session_state["pagina"] = "entrada"
        st.session_state["paso"] = 3
        st.rerun()

    if n < 1 and r["x"] > 0.9999:
        st.info("Con orden < 1 la reacción puede consumir todo el reactivo en un tiempo finito: "
                "el τ o el volumen dados alcanzan o superan la conversión completa.")

    m1, m2, m3 = st.columns(3)
    m1.metric("Conversión global (X)", f"{r['x'] * 100:.2f} %")
    m2.metric("Tiempo de permanencia total (τ)", f"{r['tau']:.3f} min")
    m3.metric("Volumen total (V)", f"{r['V']:.2f} L", f"{r['V'] / 1000:.4f} m³", delta_color="off")

    m4, m5, m6 = st.columns(3)
    m4.metric("Volumen por reactor", f"{r['V_i']:.2f} L")
    m5.metric("CA a la salida", f"{r['ca_final']:.4f} mol/L")
    m6.metric("Velocidad final (−rA)", f"{r['rA_out']:.4g} mol/(L·min)")

    with tarjeta("balance"):
        titulo_paso("Σ", "Balance y condiciones de alimentación", "Valores calculados a partir de tus datos.")
        resumen = {
            "k a la temperatura de operación": f"{k:.4g} {k_unidades(n)}",
            "T de operación": f"{r['T']:.2f} K ({r['T'] - 273.15:.2f} °C)",
            "P de operación": f"{r['P_atm']:.3f} atm",
            "CA0": f"{ca0:.4f} mol/L",
            "Flujo volumétrico Q": f"{r['Q']:.4g} L/min",
            "Flujo molar de A a la entrada (FA0)": f"{r['FA0']:.4g} mol/min",
            "Flujo molar de A a la salida (FA)": f"{r['FA_out']:.4g} mol/min",
            "A convertido": f"{r['FA0'] - r['FA_out']:.4g} mol/min",
        }
        if p["flujo_tipo"] == "Másico (de A)":
            resumen["Flujo másico de A sin reaccionar"] = f"{r['FA_out'] * p['mw']:.4g} g/min"
        st.table(pd.DataFrame({"Valor": resumen}))

    with tarjeta("detalle"):
        titulo_paso("R", "Detalle por reactor", "Concentraciones, volumen y conversión en cada etapa.")
        filas = []
        for i, (c_in, c_out, tau_i) in enumerate(r["filas"], start=1):
            filas.append({
                "Reactor": f"R-{i}",
                "τ (min)": round(tau_i, 4),
                "V (L)": round(tau_i * (r["Q"] / (r["N"] if r["paralelo"] else 1)), 3),
                "CA entrada (mol/L)": round(c_in, 5),
                "CA salida (mol/L)": round(c_out, 5),
                "X acumulada (%)": round(100 * (1 - c_out / ca0), 2),
                "X por etapa (%)": round(100 * (1 - c_out / c_in), 2) if c_in > 0 else 0.0,
            })
        df = pd.DataFrame(filas)
        st.dataframe(df, hide_index=True)
        st.download_button("Descargar tabla (CSV)", df.to_csv(index=False).encode("utf-8"),
                           "detalle_reactores.csv", "text/csv")

    with tarjeta("graficas"):
        if r["paralelo"]:
            titulo_paso("G", "Conversión de cada rama en paralelo",
                        "Las ramas son iguales y operan de forma independiente, por lo que no se acumulan.")
        else:
            titulo_paso("G", "Perfil de conversión por reactor", "Conversión acumulada y aportada por cada etapa.")
        xa = [100 * (1 - f[1] / ca0) for f in r["filas"]]
        xe = [100 * (1 - f[1] / f[0]) if f[0] > 0 else 0 for f in r["filas"]]
        etiquetas = [f"R-{i + 1}" for i in range(r["N"])]
        fig, ax = plt.subplots(figsize=(8, 3.5))
        if r["paralelo"]:
            ax.bar(etiquetas, xa, color=AZUL)
            ax.set_ylabel("Conversión de la rama (%)")
        else:
            ii, w = np.arange(r["N"]), 0.38
            ax.bar(ii - w / 2, xa, w, color=AZUL, label="Acumulada")
            ax.bar(ii + w / 2, xe, w, color=CLARO, label="Por etapa")
            ax.set_xticks(ii)
            ax.set_xticklabels(etiquetas)
            ax.set_ylabel("Conversión (%)")
        ax.set_ylim(0, 105)
        estilo_grafica(fig, ax)
        if not r["paralelo"]:
            leyenda(ax)
        st.pyplot(fig)
        plt.close(fig)

    with tarjeta("comparativas"):
        titulo_paso("C", "Comparativas", "Cómo cambian los resultados con τ y con el número de tanques.")
        g1, g2 = st.columns(2)
        N = r["N"]

        with g1:
            taus = np.linspace(0.001, 2 * r["tau"], 200)
            fig2, ax2 = plt.subplots(figsize=(5, 3.5))
            ax2.plot(taus, 100 * conversion_desde_tau(False, False, 1, ca0, taus, k, n),
                     label="RTFP", color=NAVY, linewidth=2)
            ax2.plot(taus, 100 * conversion_desde_tau(True, False, 1, ca0, taus, k, n),
                     label="RTCA (N=1)", color=GRIS_AZUL, linestyle="--", linewidth=2)
            if N > 1 and not r["paralelo"]:
                ax2.plot(taus, 100 * conversion_desde_tau(True, False, N, ca0, taus, k, n),
                         label=f"RTCA en serie (N={N})", color=ACERO, linewidth=2)
            ax2.scatter([r["tau"]], [100 * r["x"]], color=NAVY, marker="D", s=70,
                        edgecolor=HUESO, linewidth=1.5, zorder=5, label="Punto actual")
            ax2.set_xlabel("τ total (min)")
            ax2.set_ylabel("Conversión (%)")
            ax2.set_ylim(0, 105)
            ax2.set_title(f"X vs. τ (n = {n:g})")
            estilo_grafica(fig2, ax2)
            leyenda(ax2)
            st.pyplot(fig2)
            plt.close(fig2)

        with g2:
            ns = np.arange(1, 11)
            x_ns = [100 * float(conversion_desde_tau(True, False, int(i), ca0, r["tau"], k, n)) for i in ns]
            x_pfr = 100 * float(conversion_desde_tau(False, False, 1, ca0, r["tau"], k, n))
            fig3, ax3 = plt.subplots(figsize=(5, 3.5))
            ax3.plot(ns, x_ns, "o-", color=ACERO, linewidth=2, label="RTCA en serie")
            ax3.axhline(x_pfr, color=NAVY, linestyle="--", linewidth=2, label="RTFP (límite N→∞)")
            ax3.set_xlabel("Número de tanques (N)")
            ax3.set_ylabel("Conversión (%)")
            ax3.set_title(f"X vs. N (τ total = {r['tau']:.2f} min)")
            ax3.set_xticks(ns)
            estilo_grafica(fig3, ax3)
            leyenda(ax3)
            st.pyplot(fig3)
            plt.close(fig3)


# =====================================================================
# NAVEGACIÓN
# =====================================================================
if "pagina" not in st.session_state:
    st.session_state["pagina"] = "entrada"

if st.session_state["pagina"] == "entrada":
    pagina_entrada()
else:
    pagina_resultados()

st.markdown("---")
with tarjeta("pie"):
    st.markdown(
        """
        Integrantes.
        - Andrés Hernandez Juan Pablo juanpah80@gmail.com 5535553163 @cl_ancyjp
        - Escalante Perez Sundhury Sarahi sundhuryescalante14@gmail.com 5618498668 @tentoumushi_sun
        - Hernandez Perez Oscar Daniel  oscardanielhp21@gmail.com 5611269476 @danielhp
        - León Salinas Emir Armando emirarmandoleonsalinas@gmail.com 5618152683 @emir__armando
        - Manzano Bermúdez Armando Eduardo armandomanzano2004@gmail.com 5528475075 @man_mo0n

        """
    )
