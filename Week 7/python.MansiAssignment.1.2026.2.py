import numpy as np
import sympy as sp

data = np.loadtxt("input.csv", delimiter=",", ndmin=2)

a1, a2, a3, a4, a5 = (sp.Float(v) for v in data[:, 0])

x = sp.symbols("x")
f = a1 * sp.cos(a2 * x + a3) + a4 * sp.exp(-a5 * x)

# i. f(7)
f7 = f.subs(x, 7).evalf()
print("f(7) =", f7)

# ii. second derivation
d2f = sp.diff(f, x, 2)
print("d2f/dx2 = ", d2f)

# iii. integral of f(x) 
integral = sp.integrate(f, (x, sp.pi, 2 * sp.sqrt(10)))
print("Integral from pi to 2*sqrt(10) of f(x) dx =", integral.evalf())

A = data[:, 1:6]
print("A =")
print(A)

# i. A^4
print("A^4 =")
print(np.linalg.matrix_power(A, 4))

# ii. det(A)
print("det(A) = ", np.linalg.det(A))

# iii. A^-1
try:
    print("A^-1 =")
    print(np.linalg.inv(A))
except np.linalg.LinAlgError:
    print("Ais singular, so it has no inverse.")

# iv + v. eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(A)
print("Eigenvalues of A =")
print(eigenvalues)
print("Eigenvectors of A (each column is an eigenvector) =")
print(eigenvectors)

