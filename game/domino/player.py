from dataclasses import dataclass, field

from game.domino.tiles import Tile


@dataclass
class Player:
    name: str
    hand: list[Tile] = field(default_factory=list)

    def draw(self, tile: Tile):
        self.hand.append(tile)

    def remove_tile(self, tile: Tile):
        if tile not in self.hand:
            raise ValueError("Kartu tidak ditemukan di tangan pemain")

        self.hand.remove(tile)

    @property
    def remaining_pips(self):
        return sum(tile.pip_count for tile in self.hand)
