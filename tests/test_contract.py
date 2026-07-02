"""Contract tests for Tic-Tac-Toe AI."""
import pytest
from game import TicTacToe
from ai import minimax, best_move

def test_make_move_and_winner():
    game = TicTacToe()
    game.make_move(0, 0, "X")
    game.make_move(0, 1, "X")
    game.make_move(0, 2, "X")
    assert game.check_winner() == "X"

def test_available_moves_initial():
    game = TicTacToe()
    moves = game.get_available_moves()
    assert len(moves) == 9

def test_best_move_returns_valid():
    game = TicTacToe()
    game.make_move(0, 0, "X")
    row, col = best_move(game, "O")
    assert 0 <= row <= 2 and 0 <= col <= 2
