from django.test import SimpleTestCase

from game.domino.player import Player
from game.domino.tiles import Tile
from game.domino.scoring import (
    calculate_player_score,
    calculate_all_scores,
    determine_blocked_winner,
)


class ScoringTest(SimpleTestCase):

    def setUp(self):
        self.players = [
            Player("Erlang"),
            Player("Rama"),
            Player("Luthfi"),
            Player("Fadil"),
        ]

    def test_calculate_player_score(self):
        player = self.players[0]
        player.hand = [Tile(2, 5), Tile(1, 3)]

        self.assertEqual(calculate_player_score(player), 11)

    def test_calculate_empty_hand_score(self):
        player = self.players[0]

        self.assertEqual(calculate_player_score(player), 0)

    def test_calculate_all_scores(self):
        self.players[0].hand = [Tile(1, 2)]
        self.players[1].hand = [Tile(2, 3)]
        self.players[2].hand = [Tile(3, 4)]
        self.players[3].hand = [Tile(4, 5)]

        scores = calculate_all_scores(self.players)

        self.assertEqual(scores, {
            "Erlang": 3,
            "Rama": 5,
            "Luthfi": 7,
            "Fadil": 9,
        })

    def test_determine_blocked_winner(self):
        self.players[0].hand = [Tile(5, 6)]
        self.players[1].hand = [Tile(5, 5)]
        self.players[2].hand = [Tile(5, 4)]
        self.players[3].hand = [Tile(5, 3)]

        winners = determine_blocked_winner(self.players)

        self.assertEqual(
            [player.name for player in winners],
            ["Fadil"]
        )

    def test_determine_tied_blocked_winners(self):
        self.players[0].hand = [Tile(1, 2)]
        self.players[1].hand = [Tile(2, 1)]
        self.players[2].hand = [Tile(3, 4)]
        self.players[3].hand = [Tile(4, 5)]

        winners = determine_blocked_winner(self.players)

        self.assertEqual(
            [player.name for player in winners],
            ["Erlang", "Rama"]
        )

    def test_empty_players_raise_error(self):
        with self.assertRaises(ValueError):
            determine_blocked_winner([])
