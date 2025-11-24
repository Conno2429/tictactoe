import random
import sys
from board import Board


class Difficulty:
    def __init__(self):
        self.level = 0

    def select_difficulty(self):
        print("Select Difficulty (enter / to exit):")
        print("  Easy - 1")
        print("  Normal - 2")
        print("  Hard - 3")

        difficulty = input()

        if difficulty == "/":
            sys.exit()
        elif difficulty.isdigit():
            if 1 <= int(difficulty) <= 3:
                self.level = int(difficulty)
            else:
                print("Invalid input. Try again.")
                self.select_difficulty()
        else:
            print("Invalid input. Try again.")
            self.select_difficulty()

    def cpu_select_move(self, grid, symbol):
        opp_symbol = "X" if symbol == "O" else "O"

        if self.level == 1:
            return self.run_easy(grid)
        elif self.level == 2:
            return self.run_medium(grid, opp_symbol)
        elif self.level == 3:
            return self.run_hard(grid)
        else:
            print("Something catastrophic happened. Exiting...")
            sys.exit()

    def run_easy(self, grid):
        return select_random_square(grid)

    def run_medium(self, grid, symbol):
        winning_move = find_winning_move(grid, symbol)
        if winning_move is None:
            return select_random_square(grid)
        else:
            return winning_move

    def run_hard(self, grid):
        # todo do shit
        return select_random_square(grid)

def select_random_square(grid):
    coords = (random.randint(0, 2), random.randint(0, 2))

    if grid[coords[0]][coords[1]] != " ":
        return select_random_square(grid)

    return coords

def find_winning_move(grid, symbol):
    for line in Board.WINNING_LINES:
        cells = [grid[row][column] for row, column in line]

        if cells.count(symbol) == 2 and cells.count(" ") == 1:
            empty_index = cells.index(" ")
            return line[empty_index]

    return None