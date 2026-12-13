import math
from game.arena import Arena
from game.snake import Snake
from game.game import Game
from game.directions import Direction
from game.move_result import MoveResult
from game.minimax_ai_player import evaluate

def test_evaluate_is_minus_infinity_when_my_snake_is_dead():
    arena = Arena(width=2, height=1, walls=[])
    snake_1 = Snake(initial_position=(0, 0))
    snake_2 = Snake(initial_position=(1, 0))
    game = Game(arena=arena, snake_human=snake_1, snake_ai=snake_2, first_player=0)
    result = game.play(Direction.LEFT)
    assert result == MoveResult.FATAL, f"Le mouvement devrait être fatal, mais le résultat est {result}"
    assert game.is_over(), f"La partie devrait être terminée après un mouvement fatal"
    assert evaluate(game, player_id=0) == -math.inf

def test_evaluate_is_infinity_when_my_opponent_is_dead():
    arena = Arena(width=2, height=1, walls=[])
    snake_1 = Snake(initial_position=(0, 0))
    snake_2 = Snake(initial_position=(1, 0))
    game = Game(arena=arena, snake_human=snake_1, snake_ai=snake_2, first_player=1)
    result = game.play(Direction.UP)
    assert result == MoveResult.FATAL, f"Le mouvement devrait être fatal, mais le résultat est {result}"
    assert game.is_over(), f"La partie devrait être terminée après un mouvement fatal"
    assert evaluate(game, player_id=0) == math.inf

def test_evaluate_is_my_reachable_cells_minus_opponent_reachable_cells():
    arena = Arena(width=5, height=2, walls=[(1, 0), (1, 1)])
    snake_1 = Snake(initial_position=(0, 0))
    snake_2 = Snake(initial_position=(2, 0))
    game = Game(arena=arena, snake_human=snake_1, snake_ai=snake_2, first_player=0)
    assert evaluate(game, player_id=0) == -4
    assert evaluate(game, player_id=1) == 4