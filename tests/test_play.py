import asyncio
from game.arena import Arena
from game.directions import Direction
from game.game import Game
from game.play import play_game
from game.snake import Snake

class ScriptedPlayer:
    def __init__(self, name, player_id, directions):
        self.name = name
        self.player_id = player_id
        self.moves = iter(directions)

    async def choose_direction(self, game):
        return next(self.moves)


def test_fatal_first_move_makes_opponent_win():
    arena = Arena(width=2, height=1, walls=[])
    snake_1 = Snake(initial_position=(0, 0))
    snake_2 = Snake(initial_position=(1, 0))
    game = Game(arena=arena, snake_human=snake_1, snake_ai=snake_2, first_player=0)
    player_1 = ScriptedPlayer(name="Player 1", player_id=0, directions=[Direction.RIGHT])
    player_2 = ScriptedPlayer(name="Player 2", player_id=1, directions=[])
    winner = asyncio.run(play_game(game=game, players=[player_1, player_2], display=None))
    assert winner == 1, "Player 2 should win after Player 1 makes a fatal first move."

def test_refused_move_asks_same_player_again():
    arena = Arena(width=4, height=1, walls=[])
    snake_1 = Snake(initial_position=(0, 0))
    snake_2 = Snake(initial_position=(3, 0))
    snake_1.move_forward(destination=(1, 0), growth=True)
    game = Game(arena=arena, snake_human=snake_1, snake_ai=snake_2, first_player=0)
    player_1 = ScriptedPlayer(name="Player 1", player_id=0, directions=[Direction.LEFT, Direction.UP])
    player_2 = ScriptedPlayer(name="Player 2", player_id=1, directions=[])
    winner = asyncio.run(play_game(game=game, players=[player_1, player_2], display=None))
    assert winner == 1, "Player 2 should win after Player 1 makes a refused move and then a fatal move."
    assert list(player_1.moves) == [], "Player 1 should have no remaining moves after the game ends."

