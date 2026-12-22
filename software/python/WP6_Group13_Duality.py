import pulp as pl

# 1. PRIMAL PROBLEM (LP RELAXATION) :

primal = pl.LpProblem("Primal_Problem", pl.LpMaximize)

# Decision variables
x = [pl.LpVariable(f"x{i+1}", lowBound=0) for i in range(5)]
y = [pl.LpVariable(f"y{i+1}", lowBound=0, upBound=1) for i in range(5)]

# Objective function
primal += (
    16*x[0] + 21*x[1] + 35*x[2] + 27*x[3] + 17*x[4]
    - 7*y[0] - 11*y[1] - 6*y[2] - 7*y[3] - 11*y[4]
)

# Resource constraints
primal += x[0] + 4*x[1] + 7*x[2] + 3*x[3] + 2*x[4] <= 45
primal += 7*x[0] + 4*x[1] + x[2] + 2*x[3] + 2*x[4] <= 56
primal += x[0] + 4*x[1] + 3*x[2] + x[3] + 6*x[4] <= 53
primal += 4*x[0] + 5*x[1] + 3*x[2] + 7*x[3] + 4*x[4] <= 61
primal += 4*x[0] + x[1] + 2*x[2] + 6*x[3] + 7*x[4] <= 55

# Linking constraints
for i in range(5):
    primal += 2*y[i] - x[i] <= 0
    primal += x[i] - 6*y[i] <= 0

# Maximum number of services
primal += pl.lpSum(y) <= 3

# Solve Primal
solver = pl.PULP_CBC_CMD(msg=False)
primal.solve(solver)

print("PRIMAL SOLUTION :")
print("Status:", pl.LpStatus[primal.status])
print("Optimal Z =", pl.value(primal.objective))

for i in range(5):
    print(f"x{i+1} =", x[i].varValue)

for i in range(5):
    print(f"y{i+1} =", y[i].varValue)


# 2. DUAL PROBLEM :

dual = pl.LpProblem("Dual_Problem", pl.LpMinimize)

# Dual variables
a = [pl.LpVariable(f"a{i+1}", lowBound=0) for i in range(5)]
b = [pl.LpVariable(f"b{i+1}", lowBound=0) for i in range(5)]
c = [pl.LpVariable(f"c{i+1}", lowBound=0) for i in range(5)]
d = pl.LpVariable("d", lowBound=0)
e = [pl.LpVariable(f"e{i+1}", lowBound=0) for i in range(5)]

# Dual objective function
dual += (
    45*a[0] + 56*a[1] + 53*a[2] + 61*a[3] + 55*a[4]
    + 3*d + pl.lpSum(e)
)

# Dual constraints for x variables
dual += a[0] + 7*a[1] + a[2] + 4*a[3] + 4*a[4] - b[0] + c[0] >= 16
dual += 4*a[0] + 4*a[1] + 4*a[2] + 5*a[3] + a[4] - b[1] + c[1] >= 21
dual += 7*a[0] + a[1] + 3*a[2] + 3*a[3] + 2*a[4] - b[2] + c[2] >= 35
dual += 3*a[0] + 2*a[1] + a[2] + 7*a[3] + 6*a[4] - b[3] + c[3] >= 27
dual += 2*a[0] + 2*a[1] + 6*a[2] + 4*a[3] + 7*a[4] - b[4] + c[4] >= 17

# Dual constraints for y variables
for i in range(5):
    dual += 2*b[i] - 6*c[i] + d + e[i] >= [-7, -11, -6, -7, -11][i]

# Solve Dual
dual.solve(solver)

print("\nDUAL SOLUTION :")
print("Status:", pl.LpStatus[dual.status])
print("Optimal W =", pl.value(dual.objective))

for i in range(5):
    print(f"a{i+1} =", a[i].varValue)

for i in range(5):
    print(f"b{i+1} =", b[i].varValue)

for i in range(5):
    print(f"c{i+1} =", c[i].varValue)

print("d =", d.varValue)

for i in range(5):
    print(f"e{i+1} =", e[i].varValue)


# 3. STRONG DUALITY CHECK :

Z = pl.value(primal.objective)
W = pl.value(dual.objective)

print("\nSTRONG DUALITY CHECK :")
print("Primal Z =", Z)
print("Dual W   =", W)

if abs(Z - W) < 0.0001:
    print("Strong Duality Verified!")
else:
    print("Strong Duality NOT Verified!")
