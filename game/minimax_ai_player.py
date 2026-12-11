import math
import copy
from random import choice
from game.directions import Direction
from game.move_result import MoveResult

class MinimaxAIPlayer:
    def __init__(self, name, player_id, depth=4):
        self.name = name
        self.player_id = player_id
        self.depth = depth

    async def choose_direction(self, game):
        dict_directions_possible = dict()
        for direction in Direction:
            move_result = game.validate_move(self.player_id, direction)
            dict_directions_possible[direction] = move_result

        move_not_refused = [direction for direction, result in dict_directions_possible.items() if result != MoveResult.REFUSED]
        dict_score_each_move = dict()
        for move in move_not_refused:
            game_copy = copy.deepcopy(game)
            game_copy.play(move)
            score = minimax(game=game_copy, depth=self.depth-1, player_id=self.player_id)
            dict_score_each_move[move] = score
        best_score = max(dict_score_each_move.values())
        candidates_for_best_move = [move for move, score in dict_score_each_move.items() if score == best_score]
        return choice(candidates_for_best_move)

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

def minimax(game, depth, player_id):
    if depth == 0 or game.is_over():
        return evaluate(game=game, player_id=player_id)
    
    list_directions_possible = list()
    for direction in Direction:
        move_result = game.validate_move(game.current_player, direction)
        if move_result != MoveResult.REFUSED:
            list_directions_possible.append(direction)

    notes = []
    for move in list_directions_possible:
        game_copy = copy.deepcopy(game)
        game_copy.play(move)
        note = minimax(game=game_copy, depth=depth-1, player_id=player_id)
        notes.append(note)

    if game.current_player == player_id:
        return max(notes)
    else:
        return min(notes)