from game.domino.board import Board
from game.domino.deck import create_deck, shuffle_deck, deal_tiles
from game.domino.player import Player


class GameEngine:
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
