from collections import defaultdict

import z3


def solve(initial_grid: list[list[int]]) -> list[list[int]]:
    """
    initial_grid: 6x6 mini-sudoku grid. numbers other than 1-6 are considered as empty cells.
    return: solved grid.
    """
    s = z3.Solver()
    cells = [[z3.Int(f"cell_{i}_{j}") for j in range(6)] for i in range(6)]
    for i in range(6):
        for j in range(6):
            s.add(cells[i][j] >= 1)
            s.add(cells[i][j] <= 6)
            if 1 <= initial_grid[i][j] <= 6:
                s.add(cells[i][j] == initial_grid[i][j])
    
    # row uniqueness
    for r in range(6):
        s.add(z3.Distinct([cells[r][c] for c in range(6)]))
    
    # column uniqueness
    for c in range(6):
        s.add(z3.Distinct([cells[r][c] for r in range(6)]))
    
    # 2x3 subgrid uniqueness
    subgrid_cells = defaultdict(list)
    for r in range(6):
        for c in range(6):
            subgrid_cells[(r % 2, c % 3)].append(cells[r][c])
    for subgrid in subgrid_cells.values():
        s.add(z3.Distinct(subgrid))

    if s.check() == z3.sat:
        model = s.model()
        return [[model.evaluate(cells[i][j]).as_long() for j in range(6)] for i in range(6)]
    else:
        return None


def main():
    initial_grid = [
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
    ]
    solved_grid = solve(initial_grid)
    for row in solved_grid:
        print(row)


if __name__ == "__main__":
    main()
