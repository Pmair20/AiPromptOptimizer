from solvers import solve_math, solve_sql
from llm import call_llm
import re

def route_query(query: str):
    if is_math(query):
        return solve_math(query), "math_solver"

    if is_sql(query):
        return solve_sql(query), "sql_solver"

    return call_llm(query), "llm"


def is_math(q: str):
    return bool(re.match(r"^[\d\s\+\-\*\/\(\)]+$", q))


def is_sql(q: str):
    return "sql" in q.lower()