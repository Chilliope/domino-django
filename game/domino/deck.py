import random

from game.domino.tiles import Tile

def create_deck():
    deck = []

    for left in range(7):
        for right in range(left, 7):
            deck.append(Tile(left, right))

    return deck

def shuffle_deck(deck):
    random.shuffle(deck)
    return deck