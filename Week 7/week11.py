import math

def f (x,y):
    return 2*x**2*y
print(f)
def y_exact(x):
    return math.exp(2/3*x**3)
xn=0
yn=1
h=0.05
num_steps = 20

for i in range(num_steps):
    ynext = yn + h * f(xn, yn)
    xnext = xn + h
    yn = ynext
    xn = xnext

y_true = y_exact (xn)
perc_error = 100 * ((yn - y_true) / y_true)

print(f"nAt x={xn:.1f}")
print(f"Eulers estimate: {yn:.5f}")
print(f" Exact solution : {y_true:.5f}")
print(f"Percentage error: {perc_error:.5f}")
      
