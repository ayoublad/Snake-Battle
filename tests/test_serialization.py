import json
import pytest
from game.serialization import game_to_dict
from game.arena import Arena
from game.snake import Snake
from game.game import Game


@pytest.fixture
def build_game():
    arena = Arena(width=5, height=5, walls=[(2, 1), (0, 1)])
    snake_human = Snake(initial_position=(2, 2))
    snake_ai = Snake(initial_position=(4, 4))
    snake_human.move_forward(destination=(2, 3), growth=True)
    game = Game(arena=arena, snake_human=snake_human, snake_ai=snake_ai, first_player=0, turn=0)
    return game

@pytest.fixture
def expected_dict():
    return {
        "width": 5,
        "height": 5,
        "walls": [[0, 1], [2, 1]],
        "snakes": [
            [[2, 2], [2, 3]],
            [[4, 4]]
        ],
        "turn": 0,
        "current_player": 0,
        "winner": None
    }

def test_game_to_dict(build_game, expected_dict):
    assert game_to_dict(build_game) == expected_dict

def test_game_to_dict_is_json_compatible(build_game, expected_dict):
    assert json.loads(json.dumps(game_to_dict(build_game))) == expected_dict 