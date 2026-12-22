import pulp


def run_model(staff_limit=45, maint_limit=61, integer_mode=False):
    model = pulp.LpProblem("Case13_WP7", pulp.LpMaximize)

    services = ["MRI", "CT", "US", "Xray", "Lab"]
    profit = {"MRI": 16, "CT": 21, "US": 35, "Xray": 27, "Lab": 17}
    fixed_cost = {"MRI": 7, "CT": 11, "US": 6, "Xray": 7, "Lab": 11}

    x_type = pulp.LpInteger if integer_mode else pulp.LpContinuous
    y_type = pulp.LpBinary if integer_mode else pulp.LpContinuous

    x = {s: pulp.LpVariable(f"x_{s}", lowBound=0, upBound=6, cat=x_type) for s in services}
    y = {s: pulp.LpVariable(f"y_{s}", lowBound=0, upBound=1, cat=y_type) for s in services}

    model += pulp.lpSum(profit[s] * x[s] - fixed_cost[s] * y[s] for s in services)

    model += x["MRI"] + 4 * x["CT"] + 7 * x["US"] + 3 * x["Xray"] + 2 * x["Lab"] <= staff_limit, "Clinical_Staff"
    model += 7 * x["MRI"] + 4 * x["CT"] + x["US"] + 2 * x["Xray"] + 2 * x["Lab"] <= 56, "Equipment_Time"
    model += x["MRI"] + 4 * x["CT"] + 3 * x["US"] + x["Xray"] + 6 * x["Lab"] <= 53, "Operating_Budget"
    model += 4 * x["MRI"] + 5 * x["CT"] + 3 * x["US"] + 7 * x["Xray"] + 4 * x["Lab"] <= maint_limit, "Maintenance_Time"
    model += 4 * x["MRI"] + x["CT"] + 2 * x["US"] + 6 * x["Xray"] + 7 * x["Lab"] <= 55, "Patient_Flow"

    for s in services:
        model += x[s] >= 2 * y[s], f"Min_{s}"
        model += x[s] <= 6 * y[s], f"Max_{s}"

    model += pulp.lpSum(y[s] for s in services) <= 3, "Max_3_Services"

    model.solve(pulp.PULP_CBC_CMD(msg=False))

    mode_name = "MILP" if integer_mode else "LP Relaxation"
    print(f"\n--- {mode_name} | Staff={staff_limit}, Maint={maint_limit} ---")
    print("Status:", pulp.LpStatus[model.status])
    print("Objective Z =", round(pulp.value(model.objective), 4))

    for s in services:
        print(f"  {s}: x = {round(x[s].varValue, 3)}, y = {round(y[s].varValue, 3)}")

    if not integer_mode:
        print("\nShadow Prices & Slack:")
        for cname, constraint in model.constraints.items():
            print(f"  {cname}: shadow = {round(constraint.pi, 4)}, slack = {round(constraint.slack, 4)}")

        print("\nReduced Costs:")
        for var in model.variables():
            print(f"  {var.name}: {round(var.dj, 4)}")


if __name__ == "__main__":
    # LP Relaxation
    run_model(45, 61, False)
    run_model(49.5, 61, False)
    run_model(45, 54.9, False)

    # Integer (MILP)
    run_model(45, 61, True)
    run_model(49.5, 61, True)
    run_model(45, 54.9, True)
