"""Minimax AI for Tic-Tac-Toe."""

from game import TicTacToe
from typing import Tuple


def minimax(game: TicTacToe, is_maximizing: bool) -> int:
    """Evaluate the board using minimax.

    Args:
        game: Current game state.
        is_maximizing: True if maximising player's turn.

    Returns:
        Best score: +1 (X wins), -1 (O wins), 0 (draw).
    """
    raise NotImplementedError("TODO: implement minimax")


def best_move(game: TicTacToe, player: str) -> Tuple[int, int]:
    """Find the optimal move for the given player.

    Args:
        game: Current game state.
        player: 'X' or 'O'.

    Returns:
        (row, col) of the best move.
    """
    raise NotImplementedError("TODO: implement best_move")
