from pulp import *

# Lucros unitarios
lucro_futebol = 40
lucro_basquete = 30

# Horas de corte por unidade
corte_futebol = 3
corte_basquete = 2
horas_corte = 30

# Horas de costura por unidade
costura_futebol = 2
costura_basquete = 3
horas_costura = 24

# Limites
minimo_futebol = 2
maximo_total = 10
maximo_basquete = 6

prob = LpProblem("Uniformes_Esportivos", LpMaximize)

x1 = LpVariable("Futebol", lowBound=0, cat="Integer")
x2 = LpVariable("Basquete", lowBound=0, cat="Integer")

# Funcao objetivo: maximizar lucro
prob += lucro_futebol*x1 + lucro_basquete*x2

# Restricoes
prob += corte_futebol*x1 + corte_basquete*x2 <= horas_corte
prob += costura_futebol*x1 + costura_basquete*x2 <= horas_costura
prob += x1 >= minimo_futebol
prob += x1 + x2 <= maximo_total
prob += x2 <= maximo_basquete

prob.solve(PULP_CBC_CMD(msg=0))

print("Status:", LpStatus[prob.status])
print(f"Futebol (x1): {x1.varValue:.0f} kits")
print(f"Basquete (x2): {x2.varValue:.0f} kits")
print(f"Lucro total: R$ {value(prob.objective):.2f}")