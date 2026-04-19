from sympy import symbols, diff, solve

def lagrange_optimizer(f, g, c):
    lam = symbols('lam')
    variables = sorted(f.free_symbols, key=lambda s: s.name)
    if len(variables) != 2:
        raise ValueError("lagrange_optimizer requires exactly two variables")
    x_var, y_var = variables
    lagrangian = f - lam * (g - c)
    eqs = [diff(lagrangian, x_var), diff(lagrangian, y_var), g - c]
    solutions = solve(eqs, [x_var, y_var, lam], dict=True)
    print("Solutions:")
    for sol in solutions:
        print(sol)
    return solutions

x, y = symbols('x y')

f = x * y
g = x**2 + y**2
CONSTRAINT_VALUE = 4

print("Question 1:")
print("  f(x, y) = xy")
print("  g(x, y) = x^2 + y^2 = 4")
print()

lagrange_optimizer(f, g, CONSTRAINT_VALUE)
