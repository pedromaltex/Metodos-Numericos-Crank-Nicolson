import matplotlib.pyplot as plt
import numpy as np

## Inicialização das matrizes e vetores
def crank_nicolson(Nt, Ns, S_max, T, V0, Va, Vb, sigma, r):

    S = np.linspace(0, S_max, Ns+1)
    t = np.linspace(0, T, Nt+1)

    ht = T / Nt
    hs = S_max / Ns

    U = np.zeros((Ns+1, Nt+1))

    # Condição inicial (payoff)
    U[:, -1] = V0(S)

    # Coeficientes
    a = np.zeros(Ns+1)
    b = np.zeros(Ns+1)
    c = np.zeros(Ns+1)
    d = np.zeros(Ns+1)

    for i in range(1, Ns):
        a[i] = -(sigma**2 * i**2 / 4 - r*i/4) * ht
        b[i] = 1 + (sigma**2 * i**2 / 2 + r/2) * ht
        c[i] = -(sigma**2 * i**2 / 4 + r*i/4) * ht
        d[i] = 1 - (sigma**2 * i**2 / 2 + r/2) * ht

    # Matriz A (fixa)
    A = np.zeros((Ns-1, Ns-1))
    for i in range(1, Ns):
        k = i-1
        if k > 0:
            A[k, k-1] = a[i]
        A[k, k] = b[i]
        if k < Ns-2:
            A[k, k+1] = c[i]

    # Backward no tempo
    for n in reversed(range(Nt)):
        rhs = np.zeros(Ns-1)

        for i in range(1, Ns):
            rhs[i-1] = (
                -a[i]*U[i-1, n+1]
                + d[i]*U[i, n+1]
                - c[i]*U[i+1, n+1]
            )

        # fronteiras
        rhs[0]  -= a[1] * Va(t[n])
        rhs[-1] -= c[Ns-1] * Vb(t[n])

        U[1:Ns, n] = np.linalg.solve(A, rhs)

        U[0, n]  = Va(t[n])
        U[-1, n] = Vb(t[n])

    return U

## Parâmetros
Nt = 100
Ns = 100
S_max = 15
T = 1

r = 0.06
sigma = 0.3
K = 10

## Funções (condições de fronteira e inicial)

V0 = lambda S: np.maximum(K - S, 0)                     # payoff no vencimento
Va = lambda t: K * np.exp(-r * (T - t))                   # fronteira S = 0
Vb = lambda t: 0                                          # fronteira S = S_max

## Crank-Nicolson
Result = crank_nicolson(Nt, Ns, S_max, T, V0, Va, Vb, sigma, r)

## Vetores de grelha
S = np.linspace(0, S_max, Ns+1)
t = np.linspace(T, 0, Nt+1)

## Criar grelha para o plot
[T_grid, S_grid] = np.meshgrid(t, S)

## Plot 3D
figure = plt.figure(figsize=(10, 7))
ax = figure.add_subplot(111, projection='3d')
ax.plot_surface(T_grid, S_grid, Result, cmap='viridis')
ax.set_xlabel('Tempo (t)')
ax.set_ylabel('Preço do Ativo Subjacente (S)')
ax.set_zlabel('Valor da Opção (V)')
ax.set_title('Valor da Opção ao Longo do Tempo e do Preço do Ativo Subjacente')
plt.show()