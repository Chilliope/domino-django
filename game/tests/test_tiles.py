from django.test import SimpleTestCase

from game.domino.tiles import Tile

class TileTest(SimpleTestCase):
    def test__tile_creation(self):
        tile = Tile(2, 5)

        self.assertEqual(tile.left, 2)
        self.assertEqual(tile.right, 5)

    def test_pip_count(self):
        tile = Tile(2, 5)

        self.assertEqual(tile.pip_count, 7)

    def test_can_connect(self):
        tile = Tile(2, 5)

        self.assertTrue(tile.can_connect(2))
        self.assertTrue(tile.can_connect(5))
        self.assertFalse(tile.can_connect(3))

    def test_flip_tile(self):
        tile = Tile(2, 5)
        flipped = tile.flipped()

        self.assertEqual(flipped, Tile(5, 2))

    def test_invalid_tile(self):
        with self.assertRaises(ValueError):
            Tile(2, 8)