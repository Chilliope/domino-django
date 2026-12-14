from django.test import SimpleTestCase

from game.domino.deck import create_deck, shuffle_deck


class DeckTest(SimpleTestCase):

    def test_deck_contains_28_tiles(self):
        deck = create_deck()

        self.assertEqual(len(deck), 28)

    def test_deck_contains_unique_tiles(self):
        deck = create_deck()

        self.assertEqual(len(set(deck)), 28)

    def test_deck_contains_double_six(self):
        deck = create_deck()

        self.assertIn(deck[-1], deck)
        self.assertIn(
            next(tile for tile in deck
                 if tile.left == 6 and tile.right == 6),
            deck
        )

    def test_shuffle_preserves_all_tiles(self):
        deck = create_deck()
        original = set(deck)

        shuffled = shuffle_deck(deck)

        self.assertEqual(set(shuffled), original)
        self.assertEqual(len(shuffled), 28)
