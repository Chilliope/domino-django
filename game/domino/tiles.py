from dataclasses import dataclass

@dataclass(frozen=True)
class Tile:
    left: int
    right: int

    def __post_init__(self):
        if not (0 <= self.left <= 6):
            raise ValueError("Nilai kiri harus antara 0 dan 6")

        if not (0 <= self.right <= 6):
            raise ValueError("Nilai kanan harus antara 0 dan 6")

    @property
    def pip_count(self):
        return self.left + self.right

    def can_connect(self, value):
        return self.left == value or self.right == value

    def flipped(self):
        return Tile(self.right, self.left)
