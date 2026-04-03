from pulp import *

# Lucros unitarios
lucro_tablet = 100
lucro_smartphone = 120

# Horas de montagem por unidade
montagem_tablet = 4
montagem_smartphone = 2
horas_montagem = 40

# Horas de teste por unidade
teste_tablet = 1
teste_smartphone = 2
horas_teste = 16

# Limites
maximo_tablets = 8
minimo_total = 5

prob = LpProblem("Dispositivos_Eletronicos", LpMaximize)

x1 = LpVariable("Tablets", lowBound=0, cat="Integer")
x2 = LpVariable("Smartphones", lowBound=0, cat="Integer")

# Funcao objetivo: maximizar lucro
prob += lucro_tablet*x1 + lucro_smartphone*x2

# Restricoes
prob += montagem_tablet*x1 + montagem_smartphone*x2 <= horas_montagem
prob += teste_tablet*x1 + teste_smartphone*x2 <= horas_teste
prob += x2 <= 2*x1
prob += x1 <= maximo_tablets
prob += x1 + x2 >= minimo_total

prob.solve(PULP_CBC_CMD(msg=0))

print("Status:", LpStatus[prob.status])
print(f"Tablets (x1): {x1.varValue:.0f} unidades")
print(f"Smartphones (x2): {x2.varValue:.0f} unidades")
print(f"Lucro total: R$ {value(prob.objective):.2f}")