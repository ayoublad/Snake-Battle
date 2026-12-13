import pytest
import asyncio
from game.arena import Arena
from game.minimax_ai_player import MinimaxAIPlayer
from game.directions import Direction
from game.snake import Snake
from game.game import Game
from game.strategic_ai_player import StrategicAIPlayer

@pytest.fixture
def build_game():
    arena = Arena(width=7, height=7, walls=[(4, 4)])

    snake_ia = Snake(initial_position=(4, 1))
    snake_ia.move_forward(destination=(4, 2), growth=True)
    snake_ia.move_forward(destination=(4, 3), growth=True)

    assert snake_ia.neck() == (4, 2)

    snake_human = Snake(initial_position=(1, 3))
    snake_human.move_forward(destination=(0, 3), growth=True)

    assert snake_human.neck() == (1, 3)

    game = Game(arena=arena, snake_human=snake_human, snake_ai=snake_ia, first_player=1, turn=1)

    return game

@pytest.fixture
def trap_game():
    arena = Arena(width=7, height=3, walls=[(2, 0), (2, 2), (3, 2)])

    snake_human = Snake(initial_position=(3, 0))

    snake_ai = Snake(initial_position=(1, 2))
    snake_ai.move_forward(destination=(1, 1), growth=True)

    game = Game(arena=arena, snake_human=snake_human, snake_ai=snake_ai, first_player=1, turn=1)

    return game

def test_minimax_never_chooses_a_fatal_move_when_a_safe_one_exists(build_game):
    game = build_game
    ai_player = MinimaxAIPlayer(name="Minimax AI", player_id=1)
    direction_chosen_by_minimax_ai_player = set()
    for _ in range(10):
        direction = asyncio.run(ai_player.choose_direction(game))
        direction_chosen_by_minimax_ai_player.add(direction)
    assert direction_chosen_by_minimax_ai_player <= {Direction.LEFT, Direction.RIGHT}

def test_minimax_avoids_the_trap_the_strategic_ai_falls_into(trap_game):
    game = trap_game
    ai_minimax_player = MinimaxAIPlayer(name="Minimax AI", player_id=1)
    ai_strategic_player = StrategicAIPlayer(name="Strategic AI", player_id=1)
    direction_chosen_by_minimax_ai_player = set()
    direction_chosen_by_strategic_ai_player = set()
    for _ in range(10):
        direction = asyncio.run(ai_minimax_player.choose_direction(game))
        direction_chosen_by_minimax_ai_player.add(direction)
        direction = asyncio.run(ai_strategic_player.choose_direction(game))
        direction_chosen_by_strategic_ai_player.add(direction)
    assert direction_chosen_by_strategic_ai_player == {Direction.RIGHT}
    assert direction_chosen_by_minimax_ai_player <= {Direction.UP, Direction.LEFT}