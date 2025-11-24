class Board:
    WINNING_LINES = [
        # rows
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],

        # columns
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],

        # diagonals
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)],
    ]

    def __init__(self):
        self.grid = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]

    def print_grid(self):
        print("   1   2   3")
        for i, row in enumerate(self.grid):
            print(f"{chr(i + ord("A"))}  {row[0]} | {row[1]} | {row[2]}")
            if i < len(self.grid) - 1:
                print("  ---+---+---")

    def modify_grid(self, x_coord, y_coord, symbol, player):
        range_coords = [0, 1, 2]

        # check for out of bounds. should never reach this point though
        if x_coord not in range_coords or y_coord not in range_coords:
            print("Invalid input")
            return

        # set symbol at coordinate
        self.grid[x_coord][y_coord] = symbol
        print(f"{player} placed an {symbol} at {chr(x_coord + ord("A"))}{y_coord + 1}.")

    def check_status(self):
        # check all winning lines
        for line in self.WINNING_LINES:
            cells = [self.grid[row][column] for row, column in line]

            # all 3 match and not spaces
            if cells[0] != " " and cells[0] == cells[1] == cells[2]:
                return cells[0]

        # tie condition
        if all(cell != " " for row in self.grid for cell in row):
            return "TIE"

        # game continues
        return " "


