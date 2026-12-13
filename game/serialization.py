def game_to_dict(game):
    return {
        "width": game.arena.width,
        "height": game.arena.height,
        "walls": [list(cell) for cell in sorted(game.arena.walls)],
        "snakes": [
            [list(cell) for cell in snake.body]
            for snake in game.snakes
        ],
        "turn": game.turn,
        "current_player": game.current_player,
        "winner": game.winner,
    }