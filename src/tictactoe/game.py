import sys

import board
from tictactoe import setup, difficulty


class Game:
    def __init__(self):
        self.board = None
        self.mode = None
        self.difficulty = None
        self.player_symbols = None
        self.setup_game()
        self.start_game()


    def setup_game(self):
        self.board = board.Board()
        self.mode = setup.select_mode()
        self.difficulty = difficulty.Difficulty()

        if self.mode == 1:
            self.difficulty.select_difficulty()

        p1 = setup.select_symbol()

        self.player_symbols = {
            "Player 1": p1,
            "Player 2": "O" if p1 == "X" else "X",
            "CPU": "O" if p1 == "X" else "X"
        }

    def reset(self):
        self.setup_game()

    def start_game(self):
        if self.mode == 1:
            x_player = "Player 1" if self.player_symbols["Player 1"] == "X" else "CPU"
            o_player = "CPU" if x_player == "Player 1" else "Player 1"

            self.run_turn_1p(x_player, o_player)
        elif self.mode == 2:
            x_player = "Player 1" if self.player_symbols["Player 1"] == "X" else "Player 2"
            o_player = "Player 2" if x_player == "Player 1" else "Player 1"

            self.run_turn_2p(x_player, o_player)

    def run_turn_1p(self, x_player, o_player):
        self.board.print_grid()

        # get and modify coordinates depending on whether the X player is user or CPU
        if x_player == "CPU":
            x_coords = self.difficulty.cpu_select_move(self.board.grid, self.player_symbols[x_player])
        else:
            x_coords = select_move(x_player, self.player_symbols[x_player], self.board.grid)

        self.board.modify_grid(x_coords[0], x_coords[1], self.player_symbols[x_player], x_player)

        # check status for win conditions before O player moves
        status = self.board.check_status()
        if status == "X" or status == "O":
            self.end_game(status)

        self.board.print_grid()

        # get and modify coordinates depending on whether the O player is user or CPU
        if o_player == "CPU":
            o_coords = self.difficulty.cpu_select_move(self.board.grid, self.player_symbols[o_player])
        else:
            o_coords = select_move(o_player, self.player_symbols[o_player], self.board.grid)

        self.board.modify_grid(o_coords[0], o_coords[1], self.player_symbols[o_player], o_player)

        status = self.board.check_status()
        if status == "X" or status == "O":
            self.end_game(status)
        else:
            self.run_turn_1p(x_player, o_player)

    def run_turn_2p(self, x_player, o_player):
        self.board.print_grid()

        # get player coordinates and modify board accordingly for X player
        x_coords = select_move(x_player, self.player_symbols[x_player], self.board.grid)
        self.board.modify_grid(x_coords[0], x_coords[1], self.player_symbols[x_player], x_player)

        # check status for win conditions before O player moves
        status = self.board.check_status()
        if status in ("X", "O", "TIE"):
            self.end_game(status)

        self.board.print_grid()

        # get player coordinates and modify board accordingly for O player
        o_coords = select_move(o_player, self.player_symbols[o_player], self.board.grid)
        self.board.modify_grid(o_coords[0], o_coords[1], self.player_symbols[o_player], o_player)

        # check status for win conditions at end of turn
        status = self.board.check_status()
        if status in ("X", "O", "TIE"):
            self.end_game(status)
        else:
            self.run_turn_2p(x_player, o_player)


    def end_game(self, status):
        self.board.print_grid()

        if status == "TIE":
            print(f"The game had ended in a tie. Would you like to play again? (Y/N)")
            self.restart_handler()
        else:
            winner = ""

            for key, value in self.player_symbols.items():
                if value == status:
                    winner = key

            print(f"{winner} has won the game! Would you like to play again? (Y/N)")
            self.restart_handler()



    def restart_handler(self):
        play_again = input().upper()
        if play_again == "Y":
            self.reset()
            self.start_game()
        elif play_again == "N":
            sys.exit()
        else:
            print("Restarting game...")
            self.restart_handler()


# move selection logic
def select_move(player, symbol, grid):
    print(f"{player} ({symbol}), select a square (enter / to exit):")
    input_square = input()

    if input_square == "/":
        print("Exiting...")
        sys.exit()

    input_cleaned = clean_input(input_square)

    # input longer than 2 char
    if len(input_cleaned) > 2:
        print("Invalid input. Try again.")
        return select_move(player, symbol, grid)

    coords = [None, None]

    for char in input_cleaned:
        if char.isdigit():
            coords[1] = char
        elif char.isalpha():
            coords[0] = char

    # one of the chars is invalid (not digit/alphabet)
    if None in coords:
        print("Invalid input. Try again.")
        return select_move(player, symbol, grid)

    new_coords = interpret_input(coords)

    # occupied square
    if grid[new_coords[0]][new_coords[1]] != " ":
        print("That square is occupied. Try again.")
        return select_move(player, symbol, grid)

    return new_coords

# format to all caps and remove spaces
def clean_input(s):
    upper_str = s.upper()
    return upper_str.replace(" ", "")

# convert to board range
def interpret_input(coords):
    row = ord(coords[0]) - ord("A")
    column = int(coords[1]) - 1
    return row, column
