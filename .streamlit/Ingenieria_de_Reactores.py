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
OBJETIVOS = ["Conversión de A (X)", "Tiempo de permanencia total (τ)"]
DATOS_CONOCIDOS = ["τ total (min)", "Volumen total V (L)"]
REACCIONES = ["Un reactivo (A → productos)", "Dos reactivos (A + ν B → productos)"]

# factores a unidades base: atm | L/min | mol/min | g/min
PRES = {"atm": 1.0, "bar": 1 / 1.01325, "kPa": 1 / 101.325, "psi": 1 / 14.696}
FLUJOS = {
    "Volumétrico": {"L/min": 1.0, "L/h": 1 / 60, "m³/h": 1000 / 60, "m³/min": 1000.0},
    "Molar (de A)": {"mol/min": 1.0, "mol/h": 1 / 60, "kmol/h": 1000 / 60, "kmol/min": 1000.0},
    "Másico (de A)": {"g/min": 1.0, "g/h": 1 / 60, "kg/h": 1000 / 60, "kg/min": 1000.0},
}
AYUDA_FLUJO = {
    "Volumétrico": "Caudal total Q de la corriente que entra al sistema (el flujo de A y de B sale de Q y de la composición).",
    "Molar (de A)": "Flujo molar del reactivo A en la alimentación (FA0); B se obtiene con la composición.",
    "Másico (de A)": "Flujo másico del reactivo A; se convierte a molar con su masa molar.",
}

DEFAULTS = dict(
    reaccion=REACCIONES[1],
    arreglo="Tanque Individual", tipo=TIPOS[0], n_tanques=3,
    orden_a=1.0, orden_b=1.0, nu=1.0, k_ref=0.25, usar_arr=False, ea=50.0, t_ref=25.0,
    fase="Líquida", ca0=1.0, cb0=1.0, y_a0=0.5, y_b0=0.5,
    temp=25.0, t_unit="°C", pres=1.0, p_unit="atm",
    flujo_tipo="Volumétrico", flujo_unit="L/min", flujo_val=10.0, mw=60.0, mw_b=40.0,
    objetivo=OBJETIVOS[0], dato=DATOS_CONOCIDOS[0], tau=5.0, vol=50.0, x_pct=50.0,
)


def k_unidades(q):
    """Unidades de k según el orden global q = m + n (base mol/L y min)."""
    if q == 0:
        return "mol/(L·min)"
    if q == 1:
        return "1/min"
    if q == 2:
        return "L/(mol·min)"
    if q == 3:
        return "L²/(mol²·min)"
    return f"(mol/L)^{1 - q:g} · 1/min"


def idx(opciones, valor):
    return opciones.index(valor) if valor in opciones else 0


# =====================================================================
# MOTOR DE CÁLCULO
#   A + ν·B → productos      −rA = k·CA^m·CB^n
#   densidad constante, isotérmico, reactores ideales
#   CB = CB_in − ν·(CA_in − CA)      (δ = CA_in − CA = A consumido)
# =====================================================================
_XG, _WG = np.polynomial.legendre.leggauss(64)


def pot(c, e, ref):
    """c**e con la convención 0**e = 0 (también si e = 0) cuando el reactivo se agotó."""
    c = np.asarray(c, float)
    with np.errstate(all="ignore"):
        return np.where(c > 1e-12 * ref, c ** e, 0.0)


def _dmax(ca_in, cb_in, nu):
    """Máximo A que puede consumirse (lo limita A o B, el que se agote primero)."""
    return np.minimum(ca_in, cb_in / nu)


def _diverge(ca_in, cb_in, nu, m, n):
    """True si el tiempo para agotar el reactivo limitante es infinito."""
    eq = np.abs(ca_in - cb_in / nu) <= 1e-9 * ca_in
    return np.where(eq, (m + n) >= 1, np.where(ca_in < cb_in / nu, m >= 1, n >= 1))


def _integral_pfr(ca_in, cb_in, nu, m, n, delta):
    """I(δ) = ∫0^δ dδ' / (CA^m·CB^n)  →  τ = I/k  (RTFP). Cuadratura de Gauss-Legendre."""
    ca_in, cb_in, delta = (np.asarray(v, float) for v in np.broadcast_arrays(ca_in, cb_in, delta))
    dmax = _dmax(ca_in, cb_in, nu)
    frac = np.clip(delta / np.where(dmax > 0, dmax, 1.0), 0.0, 1.0)   # dmax = 0: ya no queda reactivo
    eps = 1e-300
    ci, bi, dm = ca_in[..., None], cb_in[..., None], dmax[..., None]

    def f(d, jac):
        a = np.maximum(ci - d, eps)
        b = np.maximum(bi - nu * d, eps)
        return jac / (a ** m * b ** n)

    with np.errstate(all="ignore"):
        # sustitución potencia (singularidades integrables: órdenes < 1)
        u_up = 1 - (1 - frac) ** 0.25
        u = u_up[..., None] * (_XG + 1) / 2
        i1 = u_up / 2 * np.sum(_WG * f(dm * (1 - (1 - u) ** 4), dm * 4 * (1 - u) ** 3), axis=-1)
        # sustitución logarítmica (cuando la integral diverge al agotarse el reactivo)
        s_up = -np.log(np.maximum(1 - frac, eps))
        s = s_up[..., None] * (_XG + 1) / 2
        i2 = s_up / 2 * np.sum(_WG * f(dm * (1 - np.exp(-s)), dm * np.exp(-s)), axis=-1)
        return np.where(dmax > 0, np.where(_diverge(ca_in, cb_in, nu, m, n), i2, i1), 0.0)


def ca_cstr(ca_in, cb_in, tau, k, nu, m, n):
    """RTCA: δ = k·τ·CA^m·CB^n  (bisección, función monótona)."""
    ca_in, cb_in, tau = (np.asarray(v, float) for v in np.broadcast_arrays(ca_in, cb_in, tau))
    lo = np.zeros(ca_in.shape)
    hi = _dmax(ca_in, cb_in, nu).copy()
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        r = pot(ca_in - mid, m, ca_in) * pot(cb_in - nu * mid, n, cb_in)
        neg = mid - k * tau * r < 0          # creciente en mid
        lo = np.where(neg, mid, lo)
        hi = np.where(neg, hi, mid)
    delta = 0.5 * (lo + hi)
    return ca_in - delta, np.maximum(cb_in - nu * delta, 0.0)


def ca_pfr(ca_in, cb_in, tau, k, nu, m, n):
    """RTFP: τ = (1/k)·∫ dδ/(CA^m·CB^n)  (se invierte por bisección)."""
    ca_in, cb_in, tau = (np.asarray(v, float) for v in np.broadcast_arrays(ca_in, cb_in, tau))
    dmax = _dmax(ca_in, cb_in, nu)
    lo = np.zeros(ca_in.shape)
    hi = dmax.copy()
    for _ in range(55):
        mid = 0.5 * (lo + hi)
        neg = _integral_pfr(ca_in, cb_in, nu, m, n, mid) / k - tau < 0
        lo = np.where(neg, mid, lo)
        hi = np.where(neg, hi, mid)
    delta = 0.5 * (lo + hi)
    t_max = _integral_pfr(ca_in, cb_in, nu, m, n, dmax) / k
    agotado = (~_diverge(ca_in, cb_in, nu, m, n)) & (tau >= t_max)   # se consume todo en tiempo finito
    delta = np.where(agotado, dmax, delta)
    return ca_in - delta, np.maximum(cb_in - nu * delta, 0.0)


def etapa(es_rtca, ca_in, cb_in, tau, k, nu, m, n):
    return (ca_cstr if es_rtca else ca_pfr)(ca_in, cb_in, tau, k, nu, m, n)


def conversion_desde_tau(es_rtca, paralelo, n_et, ca0, cb0, tau_total, k, nu, m, n):
    """Conversión global de A. En RTFP, N reactores en serie equivalen a uno con el τ total."""
    tau_total = np.asarray(tau_total, float)
    if paralelo or (not es_rtca):
        etapas, tau_i = 1, tau_total
    else:
        etapas, tau_i = n_et, tau_total / n_et
    ca = np.full(tau_total.shape, float(ca0))
    cb = np.full(tau_total.shape, float(cb0))
    for _ in range(etapas):
        ca, cb = etapa(es_rtca, ca, cb, tau_i, k, nu, m, n)
    return 1 - ca / ca0


def x_maxima(ca0, cb0, nu):
    return float(min(1.0, cb0 / (nu * ca0)))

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
OBJETIVOS = ["Conversión de A (X)", "Tiempo de permanencia total (τ)"]
DATOS_CONOCIDOS = ["τ total (min)", "Volumen total V (L)"]
REACCIONES = ["Un reactivo (A → productos)", "Dos reactivos (A + ν B → productos)"]

# factores a unidades base: atm | L/min | mol/min | g/min
PRES = {"atm": 1.0, "bar": 1 / 1.01325, "kPa": 1 / 101.325, "psi": 1 / 14.696}
FLUJOS = {
    "Volumétrico": {"L/min": 1.0, "L/h": 1 / 60, "m³/h": 1000 / 60, "m³/min": 1000.0},
    "Molar (de A)": {"mol/min": 1.0, "mol/h": 1 / 60, "kmol/h": 1000 / 60, "kmol/min": 1000.0},
    "Másico (de A)": {"g/min": 1.0, "g/h": 1 / 60, "kg/h": 1000 / 60, "kg/min": 1000.0},
}
AYUDA_FLUJO = {
    "Volumétrico": "Caudal total Q de la corriente que entra al sistema (el flujo de A y de B sale de Q y de la composición).",
    "Molar (de A)": "Flujo molar del reactivo A en la alimentación (FA0); B se obtiene con la composición.",
    "Másico (de A)": "Flujo másico del reactivo A; se convierte a molar con su masa molar.",
}

DEFAULTS = dict(
    reaccion=REACCIONES[1],
    arreglo="Tanque Individual", tipo=TIPOS[0], n_tanques=3,
    orden_a=1.0, orden_b=1.0, nu=1.0, k_ref=0.25, usar_arr=False, ea=50.0, t_ref=25.0,
    fase="Líquida", ca0=1.0, cb0=1.0, y_a0=0.5, y_b0=0.5,
    temp=25.0, t_unit="°C", pres=1.0, p_unit="atm",
    flujo_tipo="Volumétrico", flujo_unit="L/min", flujo_val=10.0, mw=60.0, mw_b=40.0,
    objetivo=OBJETIVOS[0], dato=DATOS_CONOCIDOS[0], tau=5.0, vol=50.0, x_pct=50.0,
)


def k_unidades(q):
    """Unidades de k según el orden global q = m + n (base mol/L y min)."""
    if q == 0:
        return "mol/(L·min)"
    if q == 1:
        return "1/min"
    if q == 2:
        return "L/(mol·min)"
    if q == 3:
        return "L²/(mol²·min)"
    return f"(mol/L)^{1 - q:g} · 1/min"


def idx(opciones, valor):
    return opciones.index(valor) if valor in opciones else 0


# =====================================================================
# MOTOR DE CÁLCULO
#   A + ν·B → productos      −rA = k·CA^m·CB^n
#   densidad constante, isotérmico, reactores ideales
#   CB = CB_in − ν·(CA_in − CA)      (δ = CA_in − CA = A consumido)
# =====================================================================
_XG, _WG = np.polynomial.legendre.leggauss(64)


def pot(c, e, ref):
    """c**e con la convención 0**e = 0 (también si e = 0) cuando el reactivo se agotó."""
    c = np.asarray(c, float)
    with np.errstate(all="ignore"):
        return np.where(c > 1e-12 * ref, c ** e, 0.0)


def _dmax(ca_in, cb_in, nu):
    """Máximo A que puede consumirse (lo limita A o B, el que se agote primero)."""
    return np.minimum(ca_in, cb_in / nu)


def _diverge(ca_in, cb_in, nu, m, n):
    """True si el tiempo para agotar el reactivo limitante es infinito."""
    eq = np.abs(ca_in - cb_in / nu) <= 1e-9 * ca_in
    return np.where(eq, (m + n) >= 1, np.where(ca_in < cb_in / nu, m >= 1, n >= 1))


def _integral_pfr(ca_in, cb_in, nu, m, n, delta):
    """I(δ) = ∫0^δ dδ' / (CA^m·CB^n)  →  τ = I/k  (RTFP). Cuadratura de Gauss-Legendre."""
    ca_in, cb_in, delta = (np.asarray(v, float) for v in np.broadcast_arrays(ca_in, cb_in, delta))
    dmax = _dmax(ca_in, cb_in, nu)
    frac = np.clip(delta / np.where(dmax > 0, dmax, 1.0), 0.0, 1.0)   # dmax = 0: ya no queda reactivo
    eps = 1e-300
    ci, bi, dm = ca_in[..., None], cb_in[..., None], dmax[..., None]

    def f(d, jac):
        a = np.maximum(ci - d, eps)
        b = np.maximum(bi - nu * d, eps)
        return jac / (a ** m * b ** n)

    with np.errstate(all="ignore"):
        # sustitución potencia (singularidades integrables: órdenes < 1)
        u_up = 1 - (1 - frac) ** 0.25
        u = u_up[..., None] * (_XG + 1) / 2
        i1 = u_up / 2 * np.sum(_WG * f(dm * (1 - (1 - u) ** 4), dm * 4 * (1 - u) ** 3), axis=-1)
        # sustitución logarítmica (cuando la integral diverge al agotarse el reactivo)
        s_up = -np.log(np.maximum(1 - frac, eps))
        s = s_up[..., None] * (_XG + 1) / 2
        i2 = s_up / 2 * np.sum(_WG * f(dm * (1 - np.exp(-s)), dm * np.exp(-s)), axis=-1)
        return np.where(dmax > 0, np.where(_diverge(ca_in, cb_in, nu, m, n), i2, i1), 0.0)


def ca_cstr(ca_in, cb_in, tau, k, nu, m, n):
    """RTCA: δ = k·τ·CA^m·CB^n  (bisección, función monótona)."""
    ca_in, cb_in, tau = (np.asarray(v, float) for v in np.broadcast_arrays(ca_in, cb_in, tau))
    lo = np.zeros(ca_in.shape)
    hi = _dmax(ca_in, cb_in, nu).copy()
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        r = pot(ca_in - mid, m, ca_in) * pot(cb_in - nu * mid, n, cb_in)
        neg = mid - k * tau * r < 0          # creciente en mid
        lo = np.where(neg, mid, lo)
        hi = np.where(neg, hi, mid)
    delta = 0.5 * (lo + hi)
    return ca_in - delta, np.maximum(cb_in - nu * delta, 0.0)


def ca_pfr(ca_in, cb_in, tau, k, nu, m, n):
    """RTFP: τ = (1/k)·∫ dδ/(CA^m·CB^n)  (se invierte por bisección)."""
    ca_in, cb_in, tau = (np.asarray(v, float) for v in np.broadcast_arrays(ca_in, cb_in, tau))
    dmax = _dmax(ca_in, cb_in, nu)
    lo = np.zeros(ca_in.shape)
    hi = dmax.copy()
    for _ in range(55):
        mid = 0.5 * (lo + hi)
        neg = _integral_pfr(ca_in, cb_in, nu, m, n, mid) / k - tau < 0
        lo = np.where(neg, mid, lo)
        hi = np.where(neg, hi, mid)
    delta = 0.5 * (lo + hi)
    t_max = _integral_pfr(ca_in, cb_in, nu, m, n, dmax) / k
    agotado = (~_diverge(ca_in, cb_in, nu, m, n)) & (tau >= t_max)   # se consume todo en tiempo finito
    delta = np.where(agotado, dmax, delta)
    return ca_in - delta, np.maximum(cb_in - nu * delta, 0.0)


def etapa(es_rtca, ca_in, cb_in, tau, k, nu, m, n):
    return (ca_cstr if es_rtca else ca_pfr)(ca_in, cb_in, tau, k, nu, m, n)


def conversion_desde_tau(es_rtca, paralelo, n_et, ca0, cb0, tau_total, k, nu, m, n):
    """Conversión global de A. En RTFP, N reactores en serie equivalen a uno con el τ total."""
    tau_total = np.asarray(tau_total, float)
    if paralelo or (not es_rtca):
        etapas, tau_i = 1, tau_total
    else:
        etapas, tau_i = n_et, tau_total / n_et
    ca = np.full(tau_total.shape, float(ca0))
    cb = np.full(tau_total.shape, float(cb0))
    for _ in range(etapas):
        ca, cb = etapa(es_rtca, ca, cb, tau_i, k, nu, m, n)
    return 1 - ca / ca0


def x_maxima(ca0, cb0, nu):
    return float(min(1.0, cb0 / (nu * ca0)))


def tau_requerida(es_rtca, paralelo, n_et, ca0, cb0, x, k, nu, m, n):
    delta = x * ca0
    if not es_rtca:
        return float(_integral_pfr(ca0, cb0, nu, m, n, delta)) / k
    r = float(pot(ca0 - delta, m, ca0) * pot(cb0 - nu * delta, n, cb0))
    tau_unico = delta / (k * r)
    if paralelo or n_et == 1:
        return float(tau_unico)
    lo, hi = 0.0, float(tau_unico)   # en serie el τ total nunca supera al de un solo tanque
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if float(conversion_desde_tau(True, False, n_et, ca0, cb0, mid, k, nu, m, n)) < x:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def perfil(es_rtca, paralelo, n_et, ca0, cb0, tau_total, k, nu, m, n):
    """Lista de (CA_entrada, CA_salida, CB_entrada, CB_salida, τ_i) por reactor."""
    tau_i = tau_total if paralelo else tau_total / n_et

    def paso(ca, cb):
        a, b = etapa(es_rtca, ca, cb, tau_i, k, nu, m, n)
        return float(a), float(b)

    if paralelo:
        a, b = paso(ca0, cb0)
        return [(ca0, a, cb0, b, tau_i)] * n_et
    filas, ca, cb = [], ca0, cb0
    for _ in range(n_et):
        a, b = paso(ca, cb)
        filas.append((ca, a, cb, b, tau_i))
        ca, cb = a, b
    return filas


def limitante(ca0, cb0, nu):
    ratio = cb0 / (nu * ca0)
    if abs(ratio - 1) < 1e-9:
        return "alimentación estequiométrica (A y B se agotan a la vez)", 1.0
    if ratio > 1:
        return "A es el reactivo limitante (B en exceso)", 1.0
    return f"B es el reactivo limitante: la conversión máxima de A es {ratio * 100:.1f} %", ratio


def preparar(p):
    dos = p.get("reaccion", REACCIONES[1]) == REACCIONES[1]
    if p["t_unit"] == "°C":
        T, Tref = p["temp"] + 273.15, p["t_ref"] + 273.15
    else:
        T, Tref = p["temp"], p["t_ref"]
    P_atm = p["pres"] * PRES[p["p_unit"]]

    k = p["k_ref"]
    if p["usar_arr"]:
        k = k * np.exp(-p["ea"] * 1000 / R_J * (1 / T - 1 / Tref))

    if p["fase"] == "Líquida":
        ca0 = p["ca0"]
        cb0 = p["cb0"] if dos else None
    else:
        ca0 = p["y_a0"] * P_atm / (R_ATM * T)
        cb0 = p["y_b0"] * P_atm / (R_ATM * T) if dos else None
    if not dos:
        cb0 = 1e9 * ca0      # un solo reactivo: B "inexistente" (orden 0 y siempre en exceso)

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
    return dict(T=T, P_atm=P_atm, k=k, ca0=ca0, cb0=cb0, Q=Q, FA0=FA0,
                FB0=(cb0 * Q if dos else 0.0), dos=dos)


def calcular(p):
    d = preparar(p)
    dos = d["dos"]
    es_rtca = "RTCA" in p["tipo"]
    paralelo = p["arreglo"] == "Tanques en Paralelo"
    N = 1 if p["arreglo"] == "Tanque Individual" else p["n_tanques"]
    m = p["orden_a"]
    n = p["orden_b"] if dos else 0.0
    nu = p["nu"] if dos else 1.0
    k, ca0, cb0 = d["k"], d["ca0"], d["cb0"]

    if p["objetivo"] == OBJETIVOS[0]:
        tau = p["tau"] if p["dato"] == DATOS_CONOCIDOS[0] else p["vol"] / d["Q"]
    else:
        tau = tau_requerida(es_rtca, paralelo, N, ca0, cb0, p["x_pct"] / 100, k, nu, m, n)

    filas = perfil(es_rtca, paralelo, N, ca0, cb0, tau, k, nu, m, n)
    ca_final, cb_final = filas[-1][1], filas[-1][3]
    x_final = 1 - ca_final / ca0
    V_total = tau * d["Q"]   # en paralelo: N ramas con Q/N y τ cada una → mismo V total
    lim_txt, x_max = limitante(ca0, cb0, nu) if dos else ("", 1.0)
    d.update(es_rtca=es_rtca, paralelo=paralelo, N=N, m=m, n=n, nu=nu, tau=tau, filas=filas,
             ca_final=ca_final, cb_final=cb_final, x=x_final,
             xb=(1 - cb_final / cb0) if dos else 0.0,
             V=V_total, V_i=V_total / N, x_max=x_max, lim_txt=lim_txt,
             FA_out=d["FA0"] * (1 - x_final),
             FB_out=(d["FB0"] * (cb_final / cb0)) if dos else 0.0,
             rA_out=float(k * pot(ca_final, m, ca0) * pot(cb_final, n, cb0)))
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


def encabezado(actual, subtitulo="Reactores ideales RTCA y RTFP · reacción A + B con composición ajustable"):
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
def ayuda_flujo(tipo, dos):
    if dos:
        return AYUDA_FLUJO[tipo]
    return {
        "Volumétrico": "Caudal total Q de la corriente que entra al sistema.",
        "Molar (de A)": "Flujo molar del reactivo A en la alimentación (FA0).",
        "Másico (de A)": "Flujo másico del reactivo A; se convierte a molar con su masa molar.",
    }[tipo]


def pagina_entrada():
    p = st.session_state.get("params", DEFAULTS)
    paso = st.session_state.get("paso", 1)
    encabezado(paso)

    # ------------------------------------------------ PASO 1
    with tarjeta("paso1"):
        titulo_paso(1, "Sistema de reactores y cinética",
                    "Define cómo están dispuestos los reactores y cuál es la reacción.")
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
            reaccion = st.radio("Número de reactivos", REACCIONES, index=idx(REACCIONES, p["reaccion"]))
            dos = reaccion == REACCIONES[1]
            orden_b, nu = float(p["orden_b"]), float(p["nu"])
            if dos:
                st.caption("Reacción  A + ν B → productos,  con  −rA = k · CA^m · CB^n")
                o1, o2 = st.columns(2)
                orden_a = o1.selectbox("Orden respecto a A (m)", ORDENES, index=idx(ORDENES, p["orden_a"]),
                                       format_func=lambda v: f"{v:g}")
                orden_b = o2.selectbox("Orden respecto a B (n)", ORDENES, index=idx(ORDENES, p["orden_b"]),
                                       format_func=lambda v: f"{v:g}")
                nu = st.number_input("Coeficiente estequiométrico de B (ν)", min_value=0.01,
                                     value=nu, step=0.5,
                                     help="Moles de B que se consumen por cada mol de A que reacciona.")
            else:
                st.caption("Reacción  A → productos,  con  −rA = k · CA^m")
                orden_a = st.selectbox("Orden respecto a A (m)", ORDENES, index=idx(ORDENES, p["orden_a"]),
                                       format_func=lambda v: f"{v:g}")
            k_ref = st.number_input("Constante cinética k", min_value=0.0001,
                                    value=float(p["k_ref"]), step=0.05, format="%.4f",
                                    help="Si activas Arrhenius en el paso 3, este valor se toma como k a la "
                                         "temperatura de referencia.")
            q_glob = orden_a + (orden_b if dos else 0.0)
            st.caption(f"Orden global = {q_glob:g} · Unidades de k: **{k_unidades(q_glob)}**")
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
            st.caption(ayuda_flujo(flujo_tipo, dos))
            unidades = list(FLUJOS[flujo_tipo])
            a, b = st.columns([2, 1])
            flujo_val = a.number_input("Flujo", min_value=0.0001, value=float(p["flujo_val"]), step=1.0)
            flujo_unit = b.selectbox("Unidad", unidades, index=idx(unidades, p["flujo_unit"]))
            mw, mw_b = float(p["mw"]), float(p["mw_b"])
            if flujo_tipo == "Másico (de A)":
                if dos:
                    w1, w2 = st.columns(2)
                    mw = w1.number_input("Masa molar de A (g/mol)", min_value=0.01, value=mw, step=1.0)
                    mw_b = w2.number_input("Masa molar de B (g/mol)", min_value=0.01, value=mw_b, step=1.0,
                                           help="Solo se usa para mostrar el flujo másico de B en los resultados.")
                else:
                    mw = st.number_input("Masa molar de A (g/mol)", min_value=0.01, value=mw, step=1.0)
            if paso == 2:
                if st.button("Continuar a condiciones ⬇", key="ir_paso3", type="primary"):
                    avanzar(3)

    # ------------------------------------------------ PASO 3
    if paso >= 3:
        ancla("paso-3")
        with tarjeta("paso3"):
            titulo_paso(3, "Condiciones de operación y objetivo",
                        "Temperatura, presión, composición de la alimentación y qué quieres calcular.")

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

            subtitulo("Reactivos A y B: fase y composición de la alimentación" if dos
                      else "Reactivo A: fase y composición de la alimentación")
            fase = st.radio("Fase de la alimentación", FASES, index=idx(FASES, p["fase"]), horizontal=True)
            ca0, cb0 = float(p["ca0"]), float(p["cb0"])
            y_a0, y_b0 = float(p["y_a0"]), float(p["y_b0"])
            T_K = temp + 273.15 if t_unit == "°C" else temp
            comp_invalida = False
            if fase == "Líquida":
                if dos:
                    q1, q2 = st.columns(2)
                    ca0 = q1.number_input("Concentración inicial de A, CA0 (mol/L)", min_value=0.0001, value=ca0, step=0.1)
                    cb0 = q2.number_input("Concentración inicial de B, CB0 (mol/L)", min_value=0.0001, value=cb0, step=0.1)
                else:
                    ca0 = st.number_input("Concentración inicial de A, CA0 (mol/L)", min_value=0.0001, value=ca0, step=0.1)
                st.caption("En fase líquida la presión no entra al cálculo.")
            else:
                if dos:
                    q1, q2 = st.columns(2)
                    y_a0 = q1.number_input("Fracción molar de A, yA0", min_value=0.001, max_value=1.0, value=y_a0, step=0.05)
                    y_b0 = q2.number_input("Fracción molar de B, yB0", min_value=0.001, max_value=1.0, value=y_b0, step=0.05)
                    suma = y_a0 + y_b0
                else:
                    y_a0 = st.number_input("Fracción molar de A, yA0", min_value=0.001, max_value=1.0, value=y_a0, step=0.05)
                    suma = y_a0
                if suma > 1 + 1e-9:
                    comp_invalida = True
                    st.error(f"yA0 + yB0 = {suma:.3f} no puede ser mayor que 1.")
                else:
                    st.caption(f"Fracción de inertes = {1 - suma:.3f}")
                if T_K > 0:
                    ca0 = y_a0 * pres * PRES[p_unit] / (R_ATM * T_K)
                    if dos:
                        cb0 = y_b0 * pres * PRES[p_unit] / (R_ATM * T_K)
                        st.caption(f"CA0 = yA0·P/(R·T) = **{ca0:.4f} mol/L**   ·   CB0 = yB0·P/(R·T) = **{cb0:.4f} mol/L**")
                    else:
                        st.caption(f"CA0 = yA0·P/(R·T) = **{ca0:.4f} mol/L**")

            x_max = 1.0
            if dos:
                lim_txt, x_max = limitante(ca0, cb0, nu)
                st.caption(f"Relación CB0/CA0 = **{cb0 / ca0:.3f}**  ·  ν = **{nu:g}**  ·  {lim_txt}.")

            subtitulo("¿Qué deseas calcular?")
            objetivo = st.radio("Objetivo", OBJETIVOS, index=idx(OBJETIVOS, p["objetivo"]), horizontal=True)
            dato, tau, vol, x_pct = p["dato"], float(p["tau"]), float(p["vol"]), float(p["x_pct"])
            x_invalida = False
            if objetivo == OBJETIVOS[0]:
                dato = st.radio("Dato conocido", DATOS_CONOCIDOS, index=idx(DATOS_CONOCIDOS, p["dato"]),
                                horizontal=True)
                if dato == DATOS_CONOCIDOS[0]:
                    tau = st.number_input("Tiempo de permanencia total τ (min)", min_value=0.1, value=tau, step=0.5)
                else:
                    vol = st.number_input("Volumen total V (L)", min_value=0.1, value=vol, step=5.0)
            else:
                x_pct = st.slider("Conversión deseada de A (%)", 1.0, 99.0, x_pct)
                if x_pct / 100 >= x_max * 0.9999:
                    x_invalida = True
                    st.error(f"Con esta composición B limita la reacción: la conversión máxima de A es "
                             f"{x_max * 100:.1f} %. Elige un valor menor o aumenta CB0.")

            st.info("Supuestos: isotérmico, densidad constante (sin cambio de volumen por reacción) "
                    "y reactores ideales. En fase gas, las concentraciones se obtienen con gas ideal.")

            temp_invalida = T_K <= 0
            if temp_invalida:
                st.error("La temperatura debe ser mayor que el cero absoluto.")
            if st.button("Calcular ➜", type="primary", disabled=(temp_invalida or comp_invalida or x_invalida)):
                st.session_state["params"] = dict(
                    reaccion=reaccion, arreglo=arreglo, tipo=tipo, n_tanques=n_tanques,
                    orden_a=orden_a, orden_b=orden_b, nu=nu, k_ref=k_ref,
                    usar_arr=usar_arr, ea=ea, t_ref=t_ref,
                    fase=fase, ca0=ca0, cb0=cb0, y_a0=y_a0, y_b0=y_b0,
                    temp=temp, t_unit=t_unit, pres=pres, p_unit=p_unit,
                    flujo_tipo=flujo_tipo, flujo_unit=flujo_unit, flujo_val=flujo_val, mw=mw, mw_b=mw_b,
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
    dos = r["dos"]
    m, n, nu, k, ca0, cb0 = r["m"], r["n"], r["nu"], r["k"], r["ca0"], r["cb0"]
    q_glob = m + (n if dos else 0.0)

    ley = f"−rA = k·CA^{m:g}·CB^{n:g} · ν = {nu:g}" if dos else f"−rA = k·CA^{m:g}"
    encabezado(4, f"{p['arreglo']} · {p['tipo']} · N = {r['N']} · {ley}")
    if st.button("⬅ Modificar datos"):
        st.session_state["pagina"] = "entrada"
        st.session_state["paso"] = 3
        st.rerun()

    if dos and r["x"] > r["x_max"] * 0.9999 and r["x_max"] < 1:
        st.info(f"B es el reactivo limitante: se alcanza la conversión máxima posible de A "
                f"({r['x_max'] * 100:.1f} %) y el resto de A no puede reaccionar.")
    elif r["x"] > 0.9999:
        st.info("El reactivo se consume por completo: el τ o el volumen dados alcanzan o superan la conversión "
                "completa (posible cuando el orden es < 1).")

    m1, m2, m3 = st.columns(3)
    m1.metric("Conversión de A (X)" if dos else "Conversión (X)", f"{r['x'] * 100:.2f} %")
    m2.metric("Tiempo de permanencia total (τ)", f"{r['tau']:.3f} min")
    m3.metric("Volumen total (V)", f"{r['V']:.2f} L", f"{r['V'] / 1000:.4f} m³", delta_color="off")

    if dos:
        m4, m5, m6 = st.columns(3)
        m4.metric("CA a la salida", f"{r['ca_final']:.4f} mol/L")
        m5.metric("CB a la salida", f"{r['cb_final']:.4f} mol/L")
        m6.metric("Conversión de B", f"{r['xb'] * 100:.2f} %")
        m7, m8, m9 = st.columns(3)
        m7.metric("Volumen por reactor", f"{r['V_i']:.2f} L")
        m8.metric("Velocidad final (−rA)", f"{r['rA_out']:.4g} mol/(L·min)")
        m9.metric("Relación CB0/CA0", f"{cb0 / ca0:.3f}")
    else:
        m4, m5, m6 = st.columns(3)
        m4.metric("CA a la salida", f"{r['ca_final']:.4f} mol/L")
        m5.metric("Volumen por reactor", f"{r['V_i']:.2f} L")
        m6.metric("Velocidad final (−rA)", f"{r['rA_out']:.4g} mol/(L·min)")

    with tarjeta("balance"):
        titulo_paso("Σ", "Balance y condiciones de alimentación", "Valores calculados a partir de tus datos.")
        resumen = {
            "k a la temperatura de operación": f"{k:.4g} {k_unidades(q_glob)}",
            "Orden global": f"{q_glob:g}",
            "T de operación": f"{r['T']:.2f} K ({r['T'] - 273.15:.2f} °C)",
            "P de operación": f"{r['P_atm']:.3f} atm",
        }
        if dos:
            resumen["CA0 / CB0"] = f"{ca0:.4f} / {cb0:.4f} mol/L"
            resumen["Reactivo limitante"] = r["lim_txt"]
        else:
            resumen["CA0"] = f"{ca0:.4f} mol/L"
        resumen["Flujo volumétrico Q"] = f"{r['Q']:.4g} L/min"
        resumen["FA entrada → salida"] = f"{r['FA0']:.4g} → {r['FA_out']:.4g} mol/min"
        resumen["A convertido"] = f"{r['FA0'] - r['FA_out']:.4g} mol/min"
        if dos:
            resumen["FB entrada → salida"] = f"{r['FB0']:.4g} → {r['FB_out']:.4g} mol/min"
            resumen["B consumido"] = f"{r['FB0'] - r['FB_out']:.4g} mol/min"
        if p["flujo_tipo"] == "Másico (de A)":
            if dos:
                resumen["Flujo másico sin reaccionar (A / B)"] = (
                    f"{r['FA_out'] * p['mw']:.4g} / {r['FB_out'] * p['mw_b']:.4g} g/min")
            else:
                resumen["Flujo másico de A sin reaccionar"] = f"{r['FA_out'] * p['mw']:.4g} g/min"
        st.table(pd.DataFrame({"Valor": resumen}))

    with tarjeta("detalle"):
        titulo_paso("R", "Detalle por reactor", "Concentraciones, volumen y conversión en cada etapa.")
        filas = []
        for i, (a_in, a_out, b_in, b_out, tau_i) in enumerate(r["filas"], start=1):
            fila = {
                "Reactor": f"R-{i}",
                "τ (min)": round(tau_i, 4),
                "V (L)": round(tau_i * (r["Q"] / (r["N"] if r["paralelo"] else 1)), 3),
                "CA entrada": round(a_in, 5),
                "CA salida": round(a_out, 5),
            }
            if dos:
                fila["CB entrada"] = round(b_in, 5)
                fila["CB salida"] = round(b_out, 5)
            fila["X acumulada (%)"] = round(100 * (1 - a_out / ca0), 2)
            fila["X por etapa (%)"] = round(100 * (1 - a_out / a_in), 2) if a_in > 0 else 0.0
            filas.append(fila)
        df = pd.DataFrame(filas)
        st.dataframe(df, hide_index=True)
        st.download_button("Descargar tabla (CSV)", df.to_csv(index=False).encode("utf-8"),
                           "detalle_reactores.csv", "text/csv")

    with tarjeta("graficas"):
        if r["paralelo"]:
            titulo_paso("G", "Perfiles de cada rama en paralelo",
                        "Las ramas son iguales y operan de forma independiente, por lo que no se acumulan.")
        else:
            titulo_paso("G", "Perfiles por reactor",
                        "Conversión y concentraciones a lo largo del sistema.")
        xa = [100 * (1 - f[1] / ca0) for f in r["filas"]]
        xe = [100 * (1 - f[1] / f[0]) if f[0] > 0 else 0 for f in r["filas"]]
        etiquetas = [f"R-{i + 1}" for i in range(r["N"])]
        h1, h2 = st.columns(2)

        with h1:
            fig, ax = plt.subplots(figsize=(5, 3.5))
            if r["paralelo"]:
                ax.bar(etiquetas, xa, color=AZUL)
                ax.set_ylabel("Conversión en la rama (%)")
            else:
                ii, w = np.arange(r["N"]), 0.38
                ax.bar(ii - w / 2, xa, w, color=AZUL, label="Acumulada")
                ax.bar(ii + w / 2, xe, w, color=CLARO, label="Por etapa")
                ax.set_xticks(ii)
                ax.set_xticklabels(etiquetas)
                ax.set_ylabel("Conversión (%)")
            ax.set_ylim(0, 105)
            ax.set_title("Conversión de A" if dos else "Conversión")
            estilo_grafica(fig, ax)
            if not r["paralelo"]:
                leyenda(ax)
            st.pyplot(fig)
            plt.close(fig)

        with h2:
            if r["paralelo"]:
                cats = ["Alimentación", "Salida de rama"]
                va = [ca0, r["ca_final"]]
                vb = [cb0, r["cb_final"]] if dos else None
            else:
                cats = ["Alim."] + etiquetas
                va = [ca0] + [f[1] for f in r["filas"]]
                vb = ([cb0] + [f[3] for f in r["filas"]]) if dos else None
            fig4, ax4 = plt.subplots(figsize=(5, 3.5))
            ii = np.arange(len(cats))
            if dos:
                w = 0.38
                ax4.bar(ii - w / 2, va, w, color=AZUL, label="CA")
                ax4.bar(ii + w / 2, vb, w, color=CLARO, label="CB")
                ax4.set_title("Concentraciones de A y B")
            else:
                ax4.bar(ii, va, 0.55, color=AZUL, label="CA")
                ax4.set_title("Concentración de A")
            ax4.set_xticks(ii)
            ax4.set_xticklabels(cats)
            ax4.set_ylabel("Concentración (mol/L)")
            estilo_grafica(fig4, ax4)
            if dos:
                leyenda(ax4)
            st.pyplot(fig4)
            plt.close(fig4)

    with tarjeta("comparativas"):
        titulo_paso("C", "Comparativas", "Cómo cambian los resultados con τ y con el número de tanques.")
        g1, g2 = st.columns(2)
        N = r["N"]

        with g1:
            taus = np.linspace(0.001, 2 * r["tau"], 200)
            fig2, ax2 = plt.subplots(figsize=(5, 3.5))
            ax2.plot(taus, 100 * conversion_desde_tau(False, False, 1, ca0, cb0, taus, k, nu, m, n),
                     label="RTFP", color=NAVY, linewidth=2)
            ax2.plot(taus, 100 * conversion_desde_tau(True, False, 1, ca0, cb0, taus, k, nu, m, n),
                     label="RTCA (N=1)", color=GRIS_AZUL, linestyle="--", linewidth=2)
            if N > 1 and not r["paralelo"]:
                ax2.plot(taus, 100 * conversion_desde_tau(True, False, N, ca0, cb0, taus, k, nu, m, n),
                         label=f"RTCA en serie (N={N})", color=ACERO, linewidth=2)
            ax2.scatter([r["tau"]], [100 * r["x"]], color=NAVY, marker="D", s=70,
                        edgecolor=HUESO, linewidth=1.5, zorder=5, label="Punto actual")
            ax2.set_xlabel("τ total (min)")
            ax2.set_ylabel("Conversión de A (%)" if dos else "Conversión (%)")
            ax2.set_ylim(0, 105)
            ax2.set_title(f"X vs. τ (m = {m:g}, n = {n:g})" if dos else f"X vs. τ (orden = {m:g})")
            estilo_grafica(fig2, ax2)
            leyenda(ax2)
            st.pyplot(fig2)
            plt.close(fig2)

        with g2:
            ns = np.arange(1, 11)
            x_ns = [100 * float(conversion_desde_tau(True, False, int(i), ca0, cb0, r["tau"], k, nu, m, n)) for i in ns]
            x_pfr = 100 * float(conversion_desde_tau(False, False, 1, ca0, cb0, r["tau"], k, nu, m, n))
            fig3, ax3 = plt.subplots(figsize=(5, 3.5))
            ax3.plot(ns, x_ns, "o-", color=ACERO, linewidth=2, label="RTCA en serie")
            ax3.axhline(x_pfr, color=NAVY, linestyle="--", linewidth=2, label="RTFP (límite N→∞)")
            ax3.set_xlabel("Número de tanques (N)")
            ax3.set_ylabel("Conversión de A (%)" if dos else "Conversión (%)")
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
