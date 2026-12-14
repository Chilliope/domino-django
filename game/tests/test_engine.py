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

    
    def test_player_can_play_tile(self):
        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player
        tile = player.hand[0]

        game.play_tile(tile, "right")

        self.assertIn(tile, game.board.tiles)
        self.assertNotIn(tile, player.hand)

    def test_playing_tile_moves_to_next_player(self):
        game = GameEngine(self.player_names)
        game.start()

        tile = game.current_player.hand[0]

        game.play_tile(tile, "right")

        self.assertEqual(game.current_player.name, "Rama")

    def test_player_cannot_play_tile_not_in_hand(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player

        # Pastikan tangan pemain tidak memiliki Tile(0, 0).
        player.hand = [Tile(1, 2)]

        with self.assertRaises(ValueError):
            game.play_tile(Tile(0, 0), "right")

        # Pastikan kondisi permainan tidak berubah.
        self.assertEqual(player.hand, [Tile(1, 2)])
        self.assertTrue(game.board.is_empty)
        self.assertEqual(game.current_player_index, 0)


    def test_player_cannot_play_invalid_tile(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player

        player.hand = [Tile(1, 2)]
        game.board.play(Tile(4, 5), "right")

        original_tiles = game.board.tiles.copy()
        original_hand = player.hand.copy()

        with self.assertRaises(ValueError):
            game.play_tile(Tile(1, 2), "right")

        self.assertEqual(game.board.tiles, original_tiles)
        self.assertEqual(player.hand, original_hand)

    def test_cannot_play_tile_before_game_starts(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)

        with self.assertRaises(ValueError):
            game.play_tile(Tile(1, 2), "right")

    
    def test_player_wins_when_hand_becomes_empty(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player
        winning_tile = Tile(2, 5)

        player.hand = [winning_tile]

        game.play_tile(winning_tile, "right")

        self.assertEqual(game.winner, player)
        self.assertEqual(len(player.hand), 0)

    def test_turn_does_not_change_after_winning(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player
        player.hand = [Tile(2, 5)]

        game.play_tile(Tile(2, 5), "right")

        self.assertEqual(game.current_player, player)

    def test_cannot_play_after_game_finishes(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player
        player.hand = [Tile(2, 5)]

        game.play_tile(Tile(2, 5), "right")

        with self.assertRaises(ValueError):
            game.play_tile(Tile(2, 5), "right")


    def test_player_cannot_pass_if_they_can_play(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player
        player.hand = [Tile(2, 5)]
        game.board.play(Tile(2, 3), "right")

        with self.assertRaises(ValueError):
            game.pass_turn()

    def test_player_can_pass_if_no_valid_tile(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        player = game.current_player
        player.hand = [Tile(5, 6)]
        game.board.play(Tile(1, 2), "right")

        game.pass_turn()

        self.assertEqual(game.consecutive_passes, 1)
        self.assertEqual(game.current_player.name, "Rama")

    def test_pass_counter_increases(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        game.board.play(Tile(1, 2), "right")

        for player in game.players:
            player.hand = [Tile(5, 6)]

        game.pass_turn()
        game.pass_turn()

        self.assertEqual(game.consecutive_passes, 2)

    def test_four_consecutive_passes_block_game(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        game.board.play(Tile(1, 2), "right")

        for player in game.players:
            player.hand = [Tile(5, 6)]

        for _ in range(4):
            game.pass_turn()

        self.assertTrue(game.is_blocked)
        self.assertEqual(game.consecutive_passes, 4)

    def test_playing_tile_resets_pass_counter(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        game.board.play(Tile(1, 2), "right")

        for player in game.players:
            player.hand = [Tile(5, 6)]

        game.consecutive_passes = 2

        player = game.current_player
        playable_tile = Tile(2, 4)
        player.hand = [playable_tile]

        game.play_tile(playable_tile, "right")

        self.assertEqual(game.consecutive_passes, 0)

    def test_cannot_pass_before_game_starts(self):
        game = GameEngine(self.player_names)

        with self.assertRaises(ValueError):
            game.pass_turn()

    def test_cannot_pass_after_game_is_blocked(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        game.board.play(Tile(1, 2), "right")

        for player in game.players:
            player.hand = [Tile(5, 6)]

        for _ in range(4):
            game.pass_turn()

        with self.assertRaises(ValueError):
            game.pass_turn()

    def test_blocked_game_winner_has_lowest_remaining_pips(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        game.board.play(Tile(1, 2), "right")

        game.players[0].hand = [Tile(6, 6)]  # 12
        game.players[1].hand = [Tile(6, 5)]  # 11
        game.players[2].hand = [Tile(6, 4)]  # 10
        game.players[3].hand = [Tile(3, 3)]  # 6

        for _ in range(4):
            game.pass_turn()

        self.assertEqual(
            [player.name for player in game.blocked_winners],
            ["Fadil"]
        )


    def test_blocked_winner_is_none_before_blocked(self):
        game = GameEngine(self.player_names)
        game.start()

        self.assertEqual(game.blocked_winners, [])

    
    def test_engine_returns_blocked_winner(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        game.board.play(Tile(1, 2), "right")

        game.players[0].hand = [Tile(5, 6)]
        game.players[1].hand = [Tile(5, 5)]
        game.players[2].hand = [Tile(5, 4)]
        game.players[3].hand = [Tile(5, 3)]

        for _ in range(4):
            game.pass_turn()

        self.assertEqual(
            [player.name for player in game.blocked_winners],
            ["Fadil"]
        )
        
    def test_engine_returns_multiple_blocked_winners_on_tie(self):
        from game.domino.tiles import Tile

        game = GameEngine(self.player_names)
        game.start()

        game.board.play(Tile(1, 2), "right")

        game.players[0].hand = [Tile(5, 5)]  # 10
        game.players[1].hand = [Tile(4, 6)]  # 10
        game.players[2].hand = [Tile(6, 6)]  # 12
        game.players[3].hand = [Tile(5, 6)]  # 11

        for _ in range(4):
            game.pass_turn()

        self.assertEqual(
            [player.name for player in game.blocked_winners],
            ["Erlang", "Rama"]
        )





