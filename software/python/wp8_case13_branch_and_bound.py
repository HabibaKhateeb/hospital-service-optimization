"""WP8 - Branch and Bound for DS321 Case 13.

Hospital Service Activation and Volume
Group 13 | Case 13

This script:
1. Solves the LP relaxation at the root node.
2. Solves every LP subproblem listed in the supplied TORA B&B tree.
3. Solves the original MILP with integer production and binary opening variables.
4. Prints objective values and variable values for comparison with TORA.

Install:  python -m pip install pulp==2.9.0
Run:      python wp8_case13_branch_and_bound.py
"""

from __future__ import annotations

from typing import Iterable
import pulp as pl

SERVICES = ["MRI", "CT", "Ultrasound", "X-ray", "Laboratory"]

VALUE = [16, 21, 35, 27, 17]
OPENING_COST = [7, 11, 6, 7, 11]

# Each row follows the service order in SERVICES.
RESOURCES = {
    "Clinical_Staff": ([1, 4, 7, 3, 2], 45),
    "Equipment_Time": ([7, 4, 1, 2, 2], 56),
    "Operating_Budget": ([1, 4, 3, 1, 6], 53),
    "Maintenance_Time": ([4, 5, 3, 7, 4], 61),
    "Patient_Flow": ([4, 1, 2, 6, 7], 55),
}

# Branch tuple: (variable family, zero-based service index, sense, RHS).
# For example, ("y", 3, "<=", 0) means y4 <= 0.
BRANCHES = {
    "N10": [],
    "N20": [("y", 3, "<=", 0)],
    "N21": [("y", 3, ">=", 1)],
    "N30": [("y", 3, ">=", 1), ("y", 2, "<=", 0)],
    "N31": [("y", 3, ">=", 1), ("y", 2, ">=", 1)],
    "N40": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4)],
    "N41": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, ">=", 5)],
    "N50": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, "<=", 3)],
    "N51": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, ">=", 4)],
    "N60": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, ">=", 4), ("y", 0, "<=", 0)],
    "N61": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, ">=", 4), ("y", 0, ">=", 1)],
    "N70": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, ">=", 4), ("y", 0, ">=", 1), ("x", 0, "<=", 5)],
    "N71": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, ">=", 4), ("y", 0, ">=", 1), ("x", 0, ">=", 6)],
    "N80": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, ">=", 4), ("y", 0, ">=", 1), ("x", 0, "<=", 5), ("x", 3, "<=", 4)],
    "N81": [("y", 3, ">=", 1), ("y", 2, ">=", 1), ("x", 2, "<=", 4), ("x", 3, ">=", 4), ("y", 0, ">=", 1), ("x", 0, "<=", 5), ("x", 3, ">=", 5)],
}


def build_model(relax: bool, branch_rules: Iterable[tuple] = ()):
    """Build either an LP relaxation or the original MILP at one B&B node."""
    model = pl.LpProblem("Case13_Hospital_Service_Activation", pl.LpMaximize)

    if relax:
        x_category = pl.LpContinuous
        y_category = pl.LpContinuous
    else:
        x_category = pl.LpInteger
        y_category = pl.LpBinary

    x = [
        pl.LpVariable(f"x{i + 1}", lowBound=0, upBound=6, cat=x_category)
        for i in range(5)
    ]
    y = [
        pl.LpVariable(f"y{i + 1}", lowBound=0, upBound=1, cat=y_category)
        for i in range(5)
    ]

    # Net contribution = production contribution - one-time opening charges.
    model += (
        pl.lpSum(VALUE[i] * x[i] for i in range(5))
        - pl.lpSum(OPENING_COST[i] * y[i] for i in range(5)),
        "Net_Contribution",
    )

    # Five resource constraints.
    for resource_name, (coefficients, capacity) in RESOURCES.items():
        model += (
            pl.lpSum(coefficients[i] * x[i] for i in range(5)) <= capacity,
            resource_name,
        )

    # Correct service-specific linking constraints.
    for i in range(5):
        model += x[i] >= 2 * y[i], f"Min_Blocks_Service_{i + 1}"
        model += x[i] <= 6 * y[i], f"Max_Blocks_Service_{i + 1}"

    # At most three services may be opened.
    model += pl.lpSum(y) <= 3, "Max_Open_Services"

    # Apply node-specific branching decisions.
    for family, index, sense, rhs in branch_rules:
        variable = x[index] if family == "x" else y[index]
        if sense == "<=":
            model += variable <= rhs
        elif sense == ">=":
            model += variable >= rhs
        else:
            raise ValueError(f"Unsupported branching sense: {sense}")

    return model, x, y


def solve_and_print(node_name: str, relax: bool, branch_rules=()):
    model, x, y = build_model(relax=relax, branch_rules=branch_rules)
    solver = pl.PULP_CBC_CMD(msg=False)
    model.solve(solver)
    status = pl.LpStatus[model.status]

    print(f"\n{'=' * 58}\n{node_name} | {'LP RELAXATION' if relax else 'FULL MILP'}")
    print("Status:", status)
    if status != "Optimal":
        print("No optimal solution returned for this node.")
        return None

    objective = pl.value(model.objective)
    print(f"Objective value: {objective:.6f} thousand EGP")
    print("Production variables:")
    for i, variable in enumerate(x):
        print(f"  x{i + 1} ({SERVICES[i]}): {variable.value():.6f}")
    print("Opening variables:")
    for i, variable in enumerate(y):
        print(f"  y{i + 1} ({SERVICES[i]}): {variable.value():.6f}")

    return objective


def main():
    print("CASE 13 - HOSPITAL SERVICE ACTIVATION AND VOLUME")
    print("WP8 - Branch and Bound verification")
    print("All objective values are in thousand EGP.")

    # Solve every node recorded in the supplied TORA tree as an LP subproblem.
    for node_name, branch_rules in BRANCHES.items():
        solve_and_print(node_name, relax=True, branch_rules=branch_rules)

    # Independently verify the final original integer model.
    solve_and_print("FINAL_INTEGER_MODEL", relax=False)


if __name__ == "__main__":
    main()
