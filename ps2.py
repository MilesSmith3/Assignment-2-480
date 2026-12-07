# ps2.py
# Layout a Circuit Board using a CSP
# Starter Code by David Kopec
# Completed by: Miles Smith
from __future__ import annotations
from csp import CSP, Constraint
from typing import NamedTuple


Grid = list[list[str]]  # type alias for grids


class GridLocation(NamedTuple):
    row: int
    column: int


class Chip(NamedTuple):
    width: int
    height: int
    symbol: str


def generate_grid(rows: int, columns: int) -> Grid:
    # initialize grid with random letters
    return [["-" for c in range(columns)] for r in range(rows)]


def display_grid(grid: Grid) -> None:
    for row in grid:
        print("".join(row))

def generate_domain(chip: Chip, grid: Grid) -> List[List[GridLocation]]:
    rows, columns = len(grid), len(grid[0])
    orientations = {(chip.width, chip.height), (chip.height, chip.width)}
    domain: List[List[GridLocation]] = []
    for width, height in sorted(orientations):
        for row in range(rows - height + 1):
            for column in range(columns - width + 1):
                domain.append([GridLocation(r, c)
                               for r in range(row, row + height)
                               for c in range(column, column + width)])
    return domain


class CircuitBoardConstraint(Constraint[int, List[GridLocation]]):
    def __init__(self, chips: List[int]) -> None:
        super().__init__(chips)
        self.chips = chips

    def satisfied(self, assignment: Dict[int, List[GridLocation]]) -> bool:
        used = set()
        for locations in assignment.values():
            for location in locations:
                if location in used:
                    return False
                used.add(location)
        return True


def solution(chips: list[Chip], grid: Grid) -> Grid | None:
    """
    Find a way to fit all of the chips onto the board and return 
    a filled-in grid. If the chips can't fit, return None.
    """
    variables = list(range(len(chips)))
    domains = {v: generate_domain(chips[v], grid) for v in variables}
    if any(len(domain) == 0 for domain in domains.values()):
        return None
    csp = CSP(variables, domains)
    csp.add_constraint(CircuitBoardConstraint(variables))
    result = csp.backtracking_search()
    if result is None:
        return None
        
    filled = [row[:] for row in grid]
    for index, locations in result.items():
        for location in locations:
            filled[location.row][location.column] = chips[index].symbol
    return filled


if __name__ == "__main__":
    easy_grid = generate_grid(10, 10)
    easy_chips = [Chip(5, 5, "*"), Chip(4, 4, "#"), Chip(2, 2, "@")]
    sol = solution(easy_chips, easy_grid)
    if sol is None:
        print("No solution found!")
    else:
        display_grid(sol)
