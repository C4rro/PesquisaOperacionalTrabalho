from pulp import *

# Lucros unitarios
lucro_armario = 150
lucro_estante = 100
lucro_gaveteiro = 80

# Consumo de MDF por unidade (m²)
mdf_armario = 10
mdf_estante = 5
mdf_gaveteiro = 4
mdf_disponivel = 200

# Horas de montagem por unidade
horas_armario = 6
horas_estante = 3
horas_gaveteiro = 2
horas_disponiveis = 120

# Limites de producao
minimo_cada = 5
maximo_armario = 15
maximo_estantes_gaveteiros = 30

prob = LpProblem("Mix_Moveis", LpMaximize)

x1 = LpVariable("Armarios", lowBound=0, cat="Integer")
x2 = LpVariable("Estantes", lowBound=0, cat="Integer")
x3 = LpVariable("Gaveteiros", lowBound=0, cat="Integer")

# Funcao objetivo: maximizar lucro
prob += lucro_armario*x1 + lucro_estante*x2 + lucro_gaveteiro*x3

# Restricoes
prob += mdf_armario*x1 + mdf_estante*x2 + mdf_gaveteiro*x3 <= mdf_disponivel
prob += horas_armario*x1 + horas_estante*x2 + horas_gaveteiro*x3 <= horas_disponiveis
prob += x1 >= minimo_cada
prob += x2 >= minimo_cada
prob += x3 >= minimo_cada
prob += x1 <= maximo_armario
prob += x2 + x3 <= maximo_estantes_gaveteiros

prob.solve(PULP_CBC_CMD(msg=0))

print("Status:", LpStatus[prob.status])
print(f"Armarios (x1): {x1.varValue:.0f} unidades")
print(f"Estantes (x2): {x2.varValue:.0f} unidades")
print(f"Gaveteiros (x3): {x3.varValue:.0f} unidades")
print(f"Lucro total: R$ {value(prob.objective):.2f}")