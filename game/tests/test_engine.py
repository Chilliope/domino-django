from django.test import SimpleTestCase

from game.domino.engine import GameEngine


class GameEngineTest(SimpleTestCase):

    def setUp(self):
        self.player_names = [
            "Erlang",
            "Rama",
            "Luthfi",
            "Fadil",
        ]

    def test_game_requires_four_players(self):
        with self.assertRaises(ValueError):
            GameEngine(["Erlang", "Rama", "Luthfi"])

    def test_game_initializes_four_players(self):
        game = GameEngine(self.player_names)

        self.assertEqual(len(game.players), 4)

    def test_game_initializes_with_empty_board(self):
        game = GameEngine(self.player_names)

        self.assertTrue(game.board.is_empty)

    def test_game_initializes_with_first_player(self):
        game = GameEngine(self.player_names)

        self.assertEqual(game.current_player.name, "Erlang")
        self.assertEqual(game.current_player_index, 0)

    def test_game_starts_successfully(self):
        game = GameEngine(self.player_names)

        game.start()

        self.assertTrue(game.started)

    def test_each_player_receives_seven_tiles(self):
        game = GameEngine(self.player_names)
        game.start()

        for player in game.players:
            self.assertEqual(len(player.hand), 7)

    def test_board_is_empty_after_start(self):
        game = GameEngine(self.player_names)
        game.start()

        self.assertTrue(game.board.is_empty)

    def test_turn_moves_to_next_player(self):
        game = GameEngine(self.player_names)
        game.start()

        next_player = game.next_turn()

        self.assertEqual(next_player.name, "Rama")
        self.assertEqual(game.current_player_index, 1)

    def test_turn_returns_to_first_player(self):
        game = GameEngine(self.player_names)
        game.start()

        for _ in range(4):
            game.next_turn()

        self.assertEqual(game.current_player.name, "Erlang")
        self.assertEqual(game.current_player_index, 0)

    def test_game_cannot_start_twice(self):
        game = GameEngine(self.player_names)
        game.start()

        with self.assertRaises(ValueError):
            game.start()

    def test_cannot_change_turn_before_game_starts(self):
        game = GameEngine(self.player_names)

        with self.assertRaises(ValueError):
            game.next_turn()
