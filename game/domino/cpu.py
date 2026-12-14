def choose_move(player, board):
    if board.is_empty:
        if not player.hand:
            return None

        tile = max(player.hand, key=lambda item: item.pip_count)
        return tile, "right"

    moves = [
        (tile, side)
        for tile in player.hand
        for side in ("left", "right")
        if board.can_play(tile, side)
    ]

    if not moves:
        return None

    return max(moves, key=lambda move: move[0].pip_count)