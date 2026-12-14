import random

from game.domino.tiles import Tile
from game.domino.player import Player


from game.domino.player import Player


def deal_tiles(deck, players, tiles_per_player=7):
    required_tiles = len(players) * tiles_per_player

    if len(deck) < required_tiles:
        raise ValueError("Jumlah kartu tidak mencukupi")

    for player in players:
        for _ in range(tiles_per_player):
            player.draw(deck.pop())

    return players

def create_deck():
    deck = []

    for left in range(7):
        for right in range(left, 7):
            deck.append(Tile(left, right))

    return deck

def shuffle_deck(deck):
    random.shuffle(deck)
    return deck