class Board:
    def __init__(self):
        # Flat list representing the 3x3 board
        # ' ' means empty
        self.cells = [" "] * 9

    def draw_board(self):
        """Print the current Tic Tac Toe board in a 3x3 layout."""
        print()
        for r in range(3):
            c0 = self.cells[r * 3 + 0]
            c1 = self.cells[r * 3 + 1]
            c2 = self.cells[r * 3 + 2]

            print(f" {c0} | {c1} | {c2} ")
            if r < 2:
                print("---+---+---")
        print()

    def update_board(self, row, col, symbol):
        """Place the player's symbol (X or O) on the board.
        Returns True if the move is valid, False otherwise.
        """
        index = row * 3 + col

        # Check if the index is valid
        if index < 0 or index > 8:
            return False

        # Only place symbol if the cell is empty
        if self.cells[index] == " ":
            self.cells[index] = symbol
            return True

        return False

    def check_winner(self):
        """Return 'X' or 'O' if that player has won. Otherwise return None."""
        winning_lines = [
            (0, 1, 2),  # Rows
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),  # Columns
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),  # Diagonals
            (2, 4, 6)
        ]

        for a, b, c in winning_lines:
            if (
                self.cells[a] != " "
                and self.cells[a] == self.cells[b] == self.cells[c]
            ):
                return self.cells[a]  # 'X' or 'O'

        return None

    def is_full(self):
        """Return True if the board has no empty spaces."""
        return all(cell != " " for cell in self.cells)