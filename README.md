# 📈 Option Pricing Engine (Crank-Nicolson)

Interactive option pricing tool based on a numerical solution of the Black-Scholes PDE using the Crank-Nicolson method.

![Demo](screenshot.png)

---

## 🚀 Overview

This project implements a finite difference solver to compute option prices across time and underlying asset values.

It focuses on:
- Numerical stability
- Financial interpretation
- Efficient PDE discretization

---

## 🧠 Mathematical Model

The option price \( $V(S,t)$ \) satisfies the Black-Scholes PDE:

$$
\frac{\partial V}{\partial t}
+ \frac{1}{2} \sigma^2 S^2 \frac{\partial^2 V}{\partial S^2}
+ r S \frac{\partial V}{\partial S}
- r V = 0
$$

The equation is solved numerically using the Crank-Nicolson scheme.

📄 Full derivation: [docs/method.md](docs/method.md)

---

## 📊 Interpretation of Results

The computed surface $V(S,t)$ provides insight into both financial behavior and numerical properties:

- **Convexity in $S$**  
  Option prices are convex due to their non-linear payoff structure.

- **Time decay**  
  As maturity approaches, the solution converges to the payoff function.

- **Volatility effect**  
  Higher volatility increases option value and smooths the surface.

- **Boundary behavior**  
  Prices follow asymptotic limits for extreme values of the underlying.

- **Numerical stability**  
  Crank-Nicolson produces smooth and stable solutions across the grid.

---

## ⚙️ Computational Complexity

At each time step, a linear system is solved:
$A \cdot U^{j+1} = \text{rhs}$

### Current implementation
Uses a dense solver:
$\mathcal{O}(N_T \cdot N_S^3)$


### Optimal approach
Since the matrix is tridiagonal:
$\mathcal{O}(N_T \cdot N_S)$


(using the Thomas algorithm)

> The matrix structure remains constant across time steps, allowing further optimization via pre-factorization.

---

## 🛠️ Features

- Crank-Nicolson PDE solver
- Supports:
  - Vanilla Call / Put
  - Digital Options
- Interactive Streamlit UI
- 3D visualization with Plotly

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## ⚠️ Limitations

- Assumes constant volatility and interest rates
- No stochastic volatility or jumps
- Uses a dense solver (not yet optimized for tridiagonal systems)

## 📌 Future Improvements

- Implement Thomas algorithm for efficiency
- Add comparison with analytical Black-Scholes solution
- Compute Greeks (Delta, Gamma)
- Extend to American options