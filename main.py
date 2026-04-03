import streamlit as st
import numpy as np
import plotly.graph_objects as go
from crank_nicolson import crank_nicolson

st.set_page_config(page_title="Option Pricing Engine")

st.title("📈 Option Pricing via Crank-Nicolson")

black_scholes_pde = r"\frac{\partial V}{\partial t} + \frac{1}{2} \sigma^2 S^2 \frac{\partial^2 V}{\partial S^2} + r S \frac{\partial V}{\partial S} - r V = 0"
st.markdown("""### The option price satisfies the Black-Scholes PDE:""")
st.latex(black_scholes_pde)
st.markdown("""The Crank-Nicolson method is a numerical technique used to solve this PDE, providing a stable and accurate solution for option pricing.""")  


# ----------------------------
# UI Layout (Sliders)
# ----------------------------
col1, col2, col3 = st.columns(3)

T = 1
sigma = 0.2

with col1:
    S_max = st.slider("Max underlying price (S_max)", 5, 50, 15)
    Nt = int(st.slider("Time steps (Nt)", 10, 300, 100))


with col2:
    K = st.slider("Strike (K)", 1, S_max, 5)
    Ns = int(st.slider("Space steps (Ns)", 10, 300, 100))


with col3:
    r = st.slider("Risk-free rate (r)", 0.0, 0.2, 0.07)
    option_type = st.selectbox(
        "Option type",
        ("VanillaPut", "VanillaCall", "DigitalPut", "DigitalCall")
    )
    

# ----------------------------
# Cached computation
# ----------------------------
@st.cache_data
def compute_solution(Nt, Ns, S_max, T, sigma, r, option_type, K):
    if option_type == "VanillaCall":
        V0 = lambda S: np.maximum(S - K, 0)
        Va = lambda t: 0
        Vb = lambda t: S_max - K * np.exp(-r * (T - t))

    elif option_type == "VanillaPut":
        V0 = lambda S: np.maximum(K - S, 0)
        Va = lambda t: K * np.exp(-r * (T - t))
        Vb = lambda t: 0

    elif option_type == "DigitalCall":
        V0 = lambda S: np.where(S > K, 1, 0)
        Va = lambda t: 0
        Vb = lambda t: np.exp(-r * (T - t))

    elif option_type == "DigitalPut":
        V0 = lambda S: np.where(S < K, 1, 0)
        Va = lambda t: np.exp(-r * (T - t))
        Vb = lambda t: 0

    return crank_nicolson(Nt, Ns, S_max, T, V0, Va, Vb, sigma, r)

# ----------------------------
# Run computation
# ----------------------------
with st.spinner("Computing solution..."):
    U = compute_solution(Nt, Ns, S_max, T, sigma, r, option_type, K)

# ----------------------------
# Grid
# ----------------------------
S = np.linspace(0, S_max, Ns+1)
t = np.linspace(0, T, Nt+1)
T_grid, S_grid = np.meshgrid(t, S)

# ----------------------------
# Plot (Plotly - better UI)
# ----------------------------
fig = go.Figure(data=[go.Surface(z=U, x=T_grid, y=S_grid, colorscale='Viridis')])

fig.update_layout(
    title=f"{option_type} Price Surface",
    scene=dict(
        xaxis_title='Time (t)',
        yaxis_title='Underlying Price (S)',
        zaxis_title='Option Value (V)'
    ),
    margin=dict(l=0, r=0, b=0, t=40)
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Footer
# ----------------------------
st.markdown("---")
st.caption("Numerical method: Crank-Nicolson | PDE: Black-Scholes")