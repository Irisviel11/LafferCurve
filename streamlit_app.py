import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Laffer Curve Simulator", layout="wide")

st.title("Laffer Curve Simulator")
st.write("A stylized simulator where the shape of the curve is governed only by the sensitivity parameter b.")

st.latex(r"Y=(1-x)^b")
st.latex(r"R=x(1-x)^b")

with st.sidebar:
    st.header("Controls")
    b = st.slider(
        "Sensitivity (b)",
        min_value=0.0,
        max_value=5.0,
        value=0.363,
        step=0.001,
        help="Higher b makes output more sensitive to taxation."
    )
    x_selected = st.slider(
        "Tax rate (x)",
        min_value=0.0,
        max_value=1.0,
        value=0.300,
        step=0.001,
        help="Selected tax rate."
    )

x = np.linspace(0, 1, 1000)
Y = (1 - x) ** b
R = x * Y

Y_selected = (1 - x_selected) ** b
R_selected = x_selected * Y_selected

x_star = 1 / (1 + b)
Y_star = (1 - x_star) ** b
R_star = x_star * Y_star

c1, c2, c3, c4 = st.columns(4)
c1.metric("Selected tax rate x", f"{x_selected:.3f}")
c2.metric("Output Y at x", f"{Y_selected:.3f}")
c3.metric("Revenue R at x", f"{R_selected:.3f}")
c4.metric("Revenue-maximizing x*", f"{x_star:.3f}")

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, R, linewidth=2.5, label=r"Tax revenue $R=x(1-x)^b$")
ax.plot(x, Y, linewidth=2.5, label=r"Output $Y=(1-x)^b$")

ax.axvline(x_selected, linestyle="--", linewidth=1.5, label=f"Selected tax rate x={x_selected:.3f}")
ax.scatter([x_selected], [R_selected], s=80, zorder=5)
ax.scatter([x_selected], [Y_selected], s=80, zorder=5)

ax.axvline(x_star, linestyle=":", linewidth=1.5, label=f"Revenue-maximizing x*={x_star:.3f}")
ax.scatter([x_star], [R_star], s=100, zorder=6)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1.05)
ax.set_xlabel("Tax rate x")
ax.set_ylabel("Value")
ax.set_title("Laffer Curve and Output Curve")
ax.grid(True, alpha=0.3)
ax.legend()

st.pyplot(fig)

with st.expander("Interpretation"):
    st.write(
        "- **b** is the only shape parameter.\n"
        "- **Y=(1-x)^b** is total economic output.\n"
        "- **R=x(1-x)^b** is tax revenue.\n"
        "- The dashed line marks your chosen tax rate.\n"
        "- The dotted line marks the revenue-maximizing tax rate in this toy model."
    )

st.subheader("Selected-point values")
st.write({
    "b": round(float(b), 6),
    "x": round(float(x_selected), 6),
    "Y=(1-x)^b": round(float(Y_selected), 6),
    "R=x(1-x)^b": round(float(R_selected), 6),
    "x* = 1/(1+b)": round(float(x_star), 6),
    "Y at x*": round(float(Y_star), 6),
    "R at x*": round(float(R_star), 6),
})
