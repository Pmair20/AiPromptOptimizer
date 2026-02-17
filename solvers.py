import sympy as sp

def solve_math(expr: str):
    try:
        return str(sp.sympify(expr))
    except:
        return None


def solve_sql(prompt: str):
    return f"-- SQL generated for: {prompt}"