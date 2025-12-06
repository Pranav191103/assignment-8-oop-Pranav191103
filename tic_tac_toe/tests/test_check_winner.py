import unittest
from tic_tac_toe.models.board import Board

class TestCheckWinner(unittest.TestCase):

    def test_row_win(self):
        board = Board()
        board.cells = ["X", "X", "X",
                       " ", " ", " ",
                       " ", " ", " "]
        self.assertEqual(board.check_winner(), "X")

    def test_col_win(self):
        board = Board()
        board.cells = ["O", " ", " ",
                       "O", " ", " ",
                       "O", " ", " "]
        self.assertEqual(board.check_winner(), "O")

    def test_diag_win(self):
        board = Board()
        board.cells = ["X", " ", " ",
                       " ", "X", " ",
                       " ", " ", "X"]
        self.assertEqual(board.check_winner(), "X")

    def test_no_win(self):
        board = Board()
        board.cells = ["X", "O", "X",
                       "X", "O", "O",
                       "O", "X", "X"]
        self.assertIsNone(board.check_winner())

if __name__ == "__main__":
    unittest.main()