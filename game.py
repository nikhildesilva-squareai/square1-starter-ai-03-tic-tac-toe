"""Tic-Tac-Toe game logic."""

from typing import List, Optional


class TicTacToe:
    """Tic-Tac-Toe board and rules."""

    def __init__(self):
        """Initialise an empty 3x3 board."""
        raise NotImplementedError("TODO: implement TicTacToe.__init__")

    def make_move(self, row: int, col: int, player: str) -> bool:
        """Place a mark on the board.

        Args:
            row: Row index (0-2).
            col: Column index (0-2).
            player: 'X' or 'O'.

        Returns:
            True if the move was valid and placed, False otherwise.
        """
        raise NotImplementedError("TODO: implement make_move")

    def check_winner(self) -> Optional[str]:
        """Check if there is a winner.

        Returns:
            'X', 'O', or None.
        """
        raise NotImplementedError("TODO: implement check_winner")

    def get_available_moves(self) -> List[tuple]:
        """Return list of (row, col) for empty cells."""
        raise NotImplementedError("TODO: implement get_available_moves")
