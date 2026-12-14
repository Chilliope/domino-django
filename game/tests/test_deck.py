from django.test import SimpleTestCase

from game.domino.deck import create_deck, shuffle_deck, deal_tiles
from game.domino.player import Player
from game.domino.tiles import Tile


class DeckTest(SimpleTestCase):

    # DECK GENERATOR TESTS

    def test_deck_contains_28_tiles(self):
        deck = create_deck()

        self.assertEqual(len(deck), 28)

    def test_deck_contains_unique_tiles(self):
        deck = create_deck()

        self.assertEqual(len(set(deck)), 28)

    def test_deck_contains_double_six(self):
        deck = create_deck()

        self.assertIn(Tile(6, 6), deck)

    def test_shuffle_preserves_all_tiles(self):
        deck = create_deck()
        original = set(deck)

        shuffled = shuffle_deck(deck)

        self.assertEqual(set(shuffled), original)
        self.assertEqual(len(shuffled), 28)

    # DEAL TILES TESTS

    def test_deal_seven_tiles_to_four_players(self):
        deck = create_deck()
        players = [
            Player("Erlang"),
            Player("Rama"),
            Player("Luthfi"),
            Player("Fadil"),
        ]

        deal_tiles(deck, players)

        for player in players:
            self.assertEqual(len(player.hand), 7)

        self.assertEqual(len(deck), 0)

    def test_deal_uses_all_unique_tiles(self):
        deck = create_deck()
        players = [
            Player("Erlang"),
            Player("Rama"),
            Player("Luthfi"),
            Player("Fadil"),
        ]

        deal_tiles(deck, players)

        all_tiles = [
            tile
            for player in players
            for tile in player.hand
        ]

        self.assertEqual(len(all_tiles), 28)
        self.assertEqual(len(set(all_tiles)), 28)

    def test_deal_rejects_insufficient_deck(self):
        deck = create_deck()[:10]
        players = [
            Player("Erlang"),
            Player("Rama"),
        ]

        with self.assertRaises(ValueError):
            deal_tiles(deck, players)

    def test_deal_returns_players(self):
        deck = create_deck()
        players = [Player("Erlang")]

        result = deal_tiles(
            deck,
            players,
            tiles_per_player=7
        )

        self.assertIs(result, players)
