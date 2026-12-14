import asyncio
from game.network_player import NetworkPlayer
from game.directions import Direction

def test_choose_direction_valid():
    player = NetworkPlayer(name="PlayerNet", player_id=0)
    player.queue.put_nowait("LEFT")
    direction = asyncio.run(player.choose_direction(None))
    assert direction == Direction.LEFT
    assert player.queue.empty()

def test_choose_direction_invalid_then_valid():
    player = NetworkPlayer(name="PlayerNet", player_id=0)
    player.queue.put_nowait("DIAGONALE")
    player.queue.put_nowait("UP")
    direction = asyncio.run(player.choose_direction(None))
    assert direction == Direction.UP
    assert player.queue.empty()