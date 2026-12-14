def calculate_player_score(player):
    return player.remaining_pips


def calculate_all_scores(players):
    return {
        player.name: calculate_player_score(player)
        for player in players
    }


def determine_blocked_winner(players):
    if not players:
        raise ValueError("Daftar pemain tidak boleh kosong")

    lowest_score = min(
        calculate_player_score(player)
        for player in players
    )

    winners = [
        player
        for player in players
        if calculate_player_score(player) == lowest_score
    ]

    return winners
