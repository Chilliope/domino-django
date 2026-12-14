from django.test import SimpleTestCase

from game.domino.board import Board
from game.domino.tiles import Tile


class BoardTest(SimpleTestCase):

    def test_board_is_empty_initially(self):
        board = Board()

        self.assertTrue(board.is_empty)
        self.assertEqual(len(board.tiles), 0)

    def test_empty_board_has_no_ends(self):
        board = Board()

        self.assertIsNone(board.left_end)
        self.assertIsNone(board.right_end)

    def test_first_tile_can_be_played(self):
        board = Board()
        tile = Tile(2, 5)

        self.assertTrue(board.can_play(tile, "left"))
        self.assertTrue(board.can_play(tile, "right"))

    def test_play_first_tile(self):
        board = Board()
        tile = Tile(2, 5)

        board.play(tile, "right")

        self.assertEqual(len(board.tiles), 1)
        self.assertEqual(board.left_end, 2)
        self.assertEqual(board.right_end, 5)

    def test_play_tile_on_right(self):
        board = Board()
        board.play(Tile(2, 5), "right")

        board.play(Tile(5, 3), "right")

        self.assertEqual(board.left_end, 2)
        self.assertEqual(board.right_end, 3)
        self.assertEqual(board.tiles[-1], Tile(5, 3))

    def test_play_tile_on_left(self):
        board = Board()
        board.play(Tile(2, 5), "right")

        board.play(Tile(1, 2), "left")

        self.assertEqual(board.left_end, 1)
        self.assertEqual(board.right_end, 5)
        self.assertEqual(board.tiles[0], Tile(1, 2))

    def test_tile_is_flipped_when_played_on_left(self):
        board = Board()
        board.play(Tile(2, 5), "right")

        board.play(Tile(2, 4), "left")

        self.assertEqual(board.tiles[0], Tile(4, 2))
        self.assertEqual(board.left_end, 4)

    def test_tile_is_flipped_when_played_on_right(self):
        board = Board()
        board.play(Tile(2, 5), "right")

        board.play(Tile(3, 5), "right")

        self.assertEqual(board.tiles[-1], Tile(5, 3))
        self.assertEqual(board.right_end, 3)

    def test_invalid_play_does_not_change_board(self):
        board = Board()
        board.play(Tile(2, 5), "right")

        original_tiles = board.tiles.copy()

        with self.assertRaises(ValueError):
            board.play(Tile(1, 4), "right")

        self.assertEqual(board.tiles, original_tiles)

    def test_invalid_side_raises_value_error(self):
        board = Board()
        board.play(Tile(2, 5), "right")

        with self.assertRaises(ValueError):
            board.play(Tile(3, 5), "middle")
