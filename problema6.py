from pulp import *

prob = LpProblem("Fabrica_de_Tintas", LpMaximize)

x1 = LpVariable("Fachadas", lowBound=0)
x2 = LpVariable("Interiores", lowBound=0)

prob += 10 * x1 + 8 * x2

prob += 6 * x1 + 4 * x2 <= 24  # pigmento M1
prob += x1 + 2 * x2 <= 6       # solvente M2
prob += x2 - x1 <= 1           # interiores nao pode exceder fachadas em mais de 1
prob += x2 <= 2                 # demanda maxima de interiores
prob += x1 + x2 <= 5           # limite de producao total

prob.solve(PULP_CBC_CMD(msg=0))

print("Status:", LpStatus[prob.status])
print("Fachadas (x1):", value(x1))
print("Interiores (x2):", value(x2))
print("Lucro maximo: R$", value(prob.objective))