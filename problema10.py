from pulp import *

# Precos por kg
preco_milho = 2
preco_soja = 5
preco_suplemento = 12

# Proteina por kg
proteina_milho = 5
proteina_soja = 20
proteina_suplemento = 10
proteina_minima = 400

# Energia por kg
energia_milho = 30
energia_soja = 10
energia_suplemento = 5
energia_minima = 600

# Limites
peso_maximo = 100
limite_suplemento = 0.10  # 10% da mistura

prob = LpProblem("Dieta_Gado", LpMinimize)

x1 = LpVariable("Milho", lowBound=0)
x2 = LpVariable("Farelo_de_Soja", lowBound=0)
x3 = LpVariable("Suplemento_Mineral", lowBound=0)

# Funcao objetivo: minimizar custo
prob += preco_milho*x1 + preco_soja*x2 + preco_suplemento*x3

# Restricoes
prob += proteina_milho*x1 + proteina_soja*x2 + proteina_suplemento*x3 >= proteina_minima
prob += energia_milho*x1 + energia_soja*x2 + energia_suplemento*x3 >= energia_minima
prob += x1 + x2 + x3 <= peso_maximo
prob += x3 <= limite_suplemento * (x1 + x2 + x3)
prob += x1 >= 2*x2

prob.solve(PULP_CBC_CMD(msg=0))

print("Status:", LpStatus[prob.status])
print(f"Milho (x1): {x1.varValue:.2f} kg")
print(f"Farelo de Soja (x2): {x2.varValue:.2f} kg")
print(f"Suplemento Mineral (x3): {x3.varValue:.2f} kg")
print(f"Custo total: R$ {value(prob.objective):.2f}")