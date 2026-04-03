# 📘 Crank-Nicolson Method for Black-Scholes PDE

## 🧠 Discretization

We discretize the Black-Scholes PDE using a finite difference grid:

- Time step: \( $h_t$ \)
- Space step: \( $h_S$ \)

The Crank-Nicolson scheme averages the spatial operator between time steps \( $t_j$ \) and \( $t_{j+1}$ \):

$$
\frac{U_{i,j+1} - U_{i,j}}{h_t}
=
\frac{1}{2} \left[ \mathcal{L} U_{i,j} + \mathcal{L} U_{i,j+1} \right]
$$

where \( $L$ \) is the Black-Scholes operator.

---

## ⚙️ Finite Difference Scheme

Expanding the derivatives:

$$
\frac{U_{i,j+1} - U_{i,j}}{h_t} =
\frac{1}{2} \left[
\sigma^2 S_i^2 \frac{U_{i+1,j} - 2U_{i,j} + U_{i-1,j}}{h_S^2}
+ r S_i \frac{U_{i+1,j} - U_{i-1,j}}{2h_S}
- r U_{i,j}
\right]
$$

$$
+
\frac{1}{2} \left[
\sigma^2 S_i^2 \frac{U_{i+1,j+1} - 2U_{i,j+1} + U_{i-1,j+1}}{h_S^2}
+ r S_i \frac{U_{i+1,j+1} - U_{i-1,j+1}}{2h_S}
- r U_{i,j+1}
\right]
$$

---

## 🔁 Rearranged System

After rearranging:

$$
a_i U_{i-1,j+1} + b_i U_{i,j+1} + c_i U_{i+1,j+1}
=
-a_i U_{i-1,j} + d_i U_{i,j} - c_i U_{i+1,j}
$$

---

## 📐 Coefficients

Using \( $S_i = i h_S$ \), we obtain:

$$
a_i = -\frac{\sigma^2}{4} h_t i^2 + \frac{r h_t}{4} i
$$

$$
b_i = 1 + \frac{\sigma^2}{2} h_t i^2 + \frac{r h_t}{2}
$$

$$
c_i = -\frac{\sigma^2}{4} h_t i^2 - \frac{r h_t}{4} i
$$

$$
d_i = 1 - \frac{\sigma^2}{2} h_t i^2 - \frac{r h_t}{2}
$$

---

## 🔷 Matrix Form

At each time step, we solve:

$$
A \cdot U^{j+1} = \text{rhs}
$$

where:

- \( $A$ \) is a tridiagonal matrix
- \( $U^{j+1}$ \) is the unknown vector

---

## ⚡ Computational Insight

- Matrix \( $A$ \) is constant over time
- System is tridiagonal → can be solved efficiently
- Crank-Nicolson is:
  - Second-order accurate
  - Unconditionally stable

---

## 🎯 Summary

The method transforms the PDE into a sequence of linear systems, allowing efficient and stable numerical pricing of options.