from django.test import SimpleTestCase

from game.domino.board import Board
from game.domino.cpu import choose_move
from game.domino.player import Player
from game.domino.tiles import Tile


class CpuTest(SimpleTestCase):
    def test_chooses_highest_tile_on_empty_board(self):
        player = Player("CPU", [Tile(0, 1), Tile(5, 6)])

        self.assertEqual(choose_move(player, Board()), (Tile(5, 6), "right"))

    def test_chooses_legal_move(self):
        board = Board()
        board.play(Tile(1, 2), "right")
        player = Player("CPU", [Tile(1, 5), Tile(4, 6)])

        self.assertEqual(choose_move(player, board), (Tile(1, 5), "left"))

    def test_returns_none_when_no_move_is_possible(self):
        board = Board()
        board.play(Tile(1, 2), "right")
        player = Player("CPU", [Tile(5, 6)])

        self.assertIsNone(choose_move(player, board))

    def test_does_not_change_hand_or_board(self):
        board = Board()
        board.play(Tile(1, 2), "right")
        player = Player("CPU", [Tile(1, 5)])
        original_hand = player.hand.copy()
        original_board = board.tiles.copy()

        choose_move(player, board)

        self.assertEqual(player.hand, original_hand)
        self.assertEqual(board.tiles, original_board)