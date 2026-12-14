from django.test import SimpleTestCase

from game.domino.player import Player
from game.domino.tiles import Tile


class PlayerTest(SimpleTestCase):

    def test_player_can_draw_tile(self):
        player = Player(name="Erlang")
        tile = Tile(2, 5)

        player.draw(tile)

        self.assertEqual(len(player.hand), 1)
        self.assertIn(tile, player.hand)

    def test_player_can_remove_tile(self):
        player = Player(name="Erlang")
        tile = Tile(2, 5)
        player.draw(tile)

        player.remove_tile(tile)

        self.assertEqual(len(player.hand), 0)

    def test_player_cannot_remove_missing_tile(self):
        player = Player(name="Erlang")

        with self.assertRaises(ValueError):
            player.remove_tile(Tile(2, 5))

    def test_remaining_pips(self):
        player = Player(name="Erlang")
        player.draw(Tile(2, 5))
        player.draw(Tile(1, 3))

        self.assertEqual(player.remaining_pips, 11)

    def test_players_have_separate_hands(self):
        player1 = Player(name="Erlang")
        player2 = Player(name="Rama")

        player1.draw(Tile(2, 5))

        self.assertEqual(len(player1.hand), 1)
        self.assertEqual(len(player2.hand), 0)
