import math

def evaluate(game, player_id):
    opponent = 1 - player_id
    if game.winner is not None:
        if game.winner == player_id:
            return math.inf
        return -math.inf

    set_cell_blocked = set(game.snakes[0].body) | set(game.snakes[1].body)
    my_reachable_cells = game.arena.reachable_cells(initial_cell=game.snakes[player_id].head(), set_cell_blocked=set_cell_blocked)
    his_reachable_cells = game.arena.reachable_cells(initial_cell=game.snakes[opponent].head(), set_cell_blocked=set_cell_blocked)
    return len(my_reachable_cells) - len(his_reachable_cells)