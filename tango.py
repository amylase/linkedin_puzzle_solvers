import itertools

import z3


def solve_row(row: str, constraints: str) -> str | None:
    """
    row: 6 characters string. each character is one of "_", "o", "D". represents empty, sun, and moon respectively.
    constraints: 5 characters string. each character is one of " ", "=", "x". represents empty, equal, and different respectively.
    """

    assert len(row) == 6
    assert len(constraints) == 5
    
    s = z3.Solver()
    row_var = [z3.Int(f"cell_{i}") for i in range(6)]
    for i in range(6):
        s.add(row_var[i] >= 0)
        s.add(row_var[i] < 2)
        if row[i] == "o":
            s.add(row_var[i] == 0)
        elif row[i] == "D":
            s.add(row_var[i] == 1)

    s.add(sum(row_var) == 3)
    for i in range(6 - 3):
        s.add(sum(row_var[i:i+3]) < 3)    
        s.add(sum(row_var[i:i+3]) > 0)    

    for i in range(5):
        if constraints[i] == "=":
            s.add(row_var[i] == row_var[i + 1])
        elif constraints[i] == "x":
            s.add(row_var[i] != row_var[i + 1])

    if s.check() == z3.unsat:
        return None

    proved_row = []
    for i in range(6):
        is_sats = []
        for v in range(2):
            s.push()
            s.add(row_var[i] != 1 - v)
            is_sats.append(s.check() == z3.sat)
            s.pop()
        if all(is_sats):
            proved_row.append("_")
        elif any(is_sats):
            if is_sats[0]:
                proved_row.append("o")
            else:
                proved_row.append("D")
        else:
            # never happens
            raise ValueError(f"Never happens: row {row} with constraints {constraints}")
    updated_row = "".join(proved_row)

    proved_constraints = []
    for i in range(5):
        is_sats = []
        for c in ["=", "x"]:
            s.push()
            if c == "=":
                s.add(row_var[i] == row_var[i + 1])
            elif c == "x":
                s.add(row_var[i] != row_var[i + 1])
            is_sats.append(s.check() == z3.sat)
            s.pop()
        if all(is_sats):
            proved_constraints.append(" ")
        elif any(is_sats):
            if is_sats[0]:
                proved_constraints.append("=")
            else:
                proved_constraints.append("x")
        else:
            # never happens
            raise ValueError(f"Never happens: row {row} with constraints {constraints}")
    updated_constraints = "".join(proved_constraints)

    return updated_row, updated_constraints


def visualize_row(row: str, constraints: str) -> str:
    return ''.join([row[i] + constraints[i] for i in range(5)]) + row[5]


def main():

    rows = []
    for row in itertools.product(["_", "o", "D"], repeat=6):
        row_str = "".join(row)
        if row_str.count("_") != 5:
            continue
        rows.append(row_str)
    print(len(rows))
    constraints = []
    for constraint in itertools.product([" ", "=", "x"], repeat=5):
        constraint_str = "".join(constraint)
        if constraint_str.count(" ") != 4:
            continue
        constraints.append(constraint_str)
    print(len(constraints))

    for row, constraint in itertools.product(rows, constraints):
        result = solve_row(row, constraint)
        if result is None:
            continue
        updated_row, updated_constraint = result
        if updated_row == row:
            continue
        print(visualize_row(row, constraint))
        print(visualize_row(updated_row, updated_constraint))
        print()


if __name__ == "__main__":
    main()