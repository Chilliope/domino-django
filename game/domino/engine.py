from game.domino.board import Board
from game.domino.deck import create_deck, shuffle_deck, deal_tiles
from game.domino.player import Player
from game.domino.scoring import determine_blocked_winner


class GameEngine:
    @property
    def blocked_winners(self):
        if not self.is_blocked:
            return []

        return determine_blocked_winner(self.players)

    def __init__(self, player_names):     
        if len(player_names) != 4:
            raise ValueError("Permainan harus memiliki tepat 4 pemain")

        self.players = [
            Player(name=name)
            for name in player_names
        ]

        self.board = Board()
        self.current_player_index = 0
        self.started = False
        self.winner = None
        self.consecutive_passes = 0
        self.is_blocked = False

    @property
    def current_player(self):
        return self.players[self.current_player_index]

    def start(self):
        if self.started:
            raise ValueError("Permainan sudah dimulai")

        deck = create_deck()
        shuffle_deck(deck)
        deal_tiles(deck, self.players)

        self.started = True

        return self

    def next_turn(self):
        if not self.started:
            raise ValueError("Permainan belum dimulai")

        self.current_player_index = (
            self.current_player_index + 1
        ) % len(self.players)

        return self.current_player

    def play_tile(self, tile, side):
        if not self.started:
            raise ValueError("Permainan belum dimulai")

        if self.winner is not None or self.is_blocked:
            raise ValueError("Permainan sudah selesai")

        player = self.current_player

        if tile not in player.hand:
            raise ValueError("Kartu tidak dimiliki pemain")

        if not self.board.can_play(tile, side):
            raise ValueError("Kartu tidak cocok dengan board")

        self.board.play(tile, side)
        player.remove_tile(tile)

        self.consecutive_passes = 0

        if not player.hand:
            self.winner = player
            return True

        self.next_turn()

        return True

    def can_player_play(self, player=None):
        if player is None:
            player = self.current_player

        if self.board.is_empty:
            return len(player.hand) > 0

        return any(
            self.board.can_play(tile, "left")
            or self.board.can_play(tile, "right")
            for tile in player.hand
        )


    def pass_turn(self):
        if not self.started:
            raise ValueError("Permainan belum dimulai")

        if self.winner is not None or self.is_blocked:
            raise ValueError("Permainan sudah selesai")

        if self.can_player_play():
            raise ValueError("Pemain masih memiliki kartu yang bisa dimainkan")

        self.consecutive_passes += 1

        if self.consecutive_passes >= len(self.players):
            self.is_blocked = True
            return True

        self.next_turn()
        return True

