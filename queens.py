import z3

def solve(grid: list[list[int]]) -> list[list[int]]:
    """
    grid: n x n grid. each element must be between 0 and n-1 (inclusive) which represents the color of the cell.
    return: solved grid. 0 represents an empty cell. 1 represents a cell with a queen.
    """
    n = len(grid)
    
    assert all(len(row) == n for row in grid)
    assert all(0 <= cell < n for row in grid for cell in row)

    s = z3.Solver()
    cells = [[z3.Int(f"cell_{i}_{j}") for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            s.add(cells[i][j] >= 0)
            s.add(cells[i][j] <= 1)

    # row uniqueness
    for i in range(n):
        s.add(sum([cells[i][j] for j in range(n)]) == 1)

    # column uniqueness
    for j in range(n):
        s.add(sum([cells[i][j] for i in range(n)]) == 1)

    # color uniqueness
    color_sum = [0] * n
    for i in range(n):
        for j in range(n):
            color_sum[grid[i][j]] += cells[i][j]
    for color in range(n):
        s.add(color_sum[color] == 1)
    
    # prohibit adjacent queens
    for dx, dy in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        for i in range(n):
            ni = i + dx
            if not 0 <= ni < n:
                continue
            for j in range(n):
                nj = j + dy
                if not 0 <= nj < n:
                    continue
                current_cell = cells[i][j]
                next_cell = cells[ni][nj]
                s.add(current_cell + next_cell <= 1)
    
    if s.check() == z3.sat:
        model = s.model()
        return [[model.evaluate(cells[i][j]).as_long() for j in range(n)] for i in range(n)]
    else:
        return None


def main():
    grid = [
        [0, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 1, 1],
        [2, 2, 2, 2, 2, 2],
        [3, 3, 3, 3, 3, 3],
        [4, 4, 4, 4, 4, 4],
        [5, 5, 5, 5, 5, 5],
    ]
    solved_grid = solve(grid)
    for row in solved_grid:
        print(row)


if __name__ == "__main__":
    main()