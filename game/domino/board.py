from game.domino.tiles import Tile


class Board:
    def __init__(self):
        self.tiles = []

    @property
    def is_empty(self):
        return len(self.tiles) == 0

    @property
    def left_end(self):
        if self.is_empty:
            return None

        return self.tiles[0].left

    @property
    def right_end(self):
        if self.is_empty:
            return None

        return self.tiles[-1].right

    def can_play(self, tile: Tile, side: str):
        if self.is_empty:
            return True

        if side == "left":
            return tile.can_connect(self.left_end)

        if side == "right":
            return tile.can_connect(self.right_end)

        raise ValueError("Side harus 'left' atau 'right'")

    def play(self, tile: Tile, side: str):
        if self.is_empty:
            self.tiles.append(tile)
            return

        if side == "left":
            if not self.can_play(tile, side):
                raise ValueError("Kartu tidak cocok dengan ujung kiri")

            if tile.right == self.left_end:
                self.tiles.insert(0, tile)
            else:
                self.tiles.insert(0, tile.flipped())

        elif side == "right":
            if not self.can_play(tile, side):
                raise ValueError("Kartu tidak cocok dengan ujung kanan")

            if tile.left == self.right_end:
                self.tiles.append(tile)
            else:
                self.tiles.append(tile.flipped())

        else:
            raise ValueError("Side harus 'left' atau 'right'")
