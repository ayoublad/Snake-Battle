import asyncio
import pytest

from game.directions import Direction
from game.network_player import NetworkPlayer, PlayerDisconnected


async def play_turn(player, *messages):
    task = asyncio.create_task(player.choose_direction(None))

    await asyncio.sleep(0)

    for message in messages:
        player.queue.put_nowait(message)

    return await asyncio.wait_for(task, timeout=1)


def test_choose_direction_valid():
    player = NetworkPlayer(name="Joueur", player_id=0)

    direction = asyncio.run(play_turn(player, "LEFT"))

    assert direction == Direction.LEFT
    assert player.queue.empty()


def test_choose_direction_invalid_then_valid():
    player = NetworkPlayer(name="Joueur", player_id=0)

    direction = asyncio.run(
        play_turn(player, "DIAGONALE", "UP")
    )

    assert direction == Direction.UP
    assert player.queue.empty()


def test_choose_direction_raises_when_player_disconnects():
    player = NetworkPlayer(name="Joueur", player_id=0)

    with pytest.raises(PlayerDisconnected) as error:
        asyncio.run(play_turn(player, None))

    assert error.value.player_id == 0


def test_choose_direction_preserves_disconnection_signal():
    player = NetworkPlayer(name="Joueur", player_id=0)

    player.queue.put_nowait("LEFT")
    player.queue.put_nowait(None)

    with pytest.raises(PlayerDisconnected) as error:
        asyncio.run(
            asyncio.wait_for(player.choose_direction(None), timeout=1)
        )

    assert error.value.player_id == 0


def test_choose_direction_ignores_old_moves():
    player = NetworkPlayer(name="Joueur", player_id=0)

    player.queue.put_nowait("LEFT")

    direction = asyncio.run(play_turn(player, "UP"))

    assert direction == Direction.UP
    assert player.queue.empty()