import numpy as np
import sympy as sp

x = sp.symbols("x")
g = sp.sin(x**2 + 3) - (sp.exp(x) - 5 * x**3 + 6 * x**2 - 4)
dg = sp.diff(g, x)

tolerance = 1e-10
max_iterations = 100
solutions = []

# The equation has several solutions, so try many starting guesses
for guess in np.linspace(-5, 5, 41):
    xn = sp.Float(guess)
    for i in range(max_iterations):
        slope = dg.subs(x, xn).evalf()
        if abs(slope) < 1e-12:  # flat slope, Newton-Raphson can't continue
            break
        xn_new = xn - g.subs(x, xn).evalf() / slope
        if abs(xn_new - xn) < tolerance:
            xn = xn_new
            # Check it really is a root, and not one we've already found
            if abs(g.subs(x, xn).evalf()) < 1e-8:
                root = round(float(xn), 6)
                if root not in solutions:
                    solutions.append(root)
            break
        xn = xn_new

solutions.sort()
print("Solutions:")
for s in solutions:
    print(s)
