import asyncio
import pytest
import json

from websockets import ConnectionClosed
from game.network_display import NetworkDisplay
from game.network_player import NetworkPlayer
from game.directions import Direction

class FakeConnection:
    def __init__(self):
        self.messages = []

    async def send(self, message):
        self.messages.append(message)

class FakeClosedConnection:
    async def send(self, message):
        raise ConnectionClosed(None, None)

@pytest.fixture
def setup_display():
    connections = [FakeConnection(), FakeConnection()]
    display = NetworkDisplay(connections)
    player_0 = NetworkPlayer(name="Ayoub", player_id=0)
    return connections, display, player_0

def test_show_refused(setup_display):
    connections, display, player_0 = setup_display
    asyncio.run(display.show_refused(player=player_0))
    assert len(connections[0].messages) == 1
    assert json.loads(connections[0].messages[0]) == {
        "type":"refused"
    }
    assert len(connections[1].messages) == 0

def test_show_move(setup_display):
    connections, display, player_0 = setup_display
    asyncio.run(display.show_move(player=player_0, direction=Direction.LEFT))
    expected = {
        "type": "move",
        "player_id": 0,
        "direction": "LEFT"
    }

    for connection in connections:
        assert len(connection.messages) == 1
        assert json.loads(connection.messages[0]) == expected

def test_send_to_all_continues_when_connection_is_closed():
    closed_connection = FakeClosedConnection()
    open_connection = FakeConnection()

    display = NetworkDisplay([
        closed_connection,
        open_connection
    ])

    message = {"type": "state"}

    asyncio.run(display.send_to_all(message))

    assert len(open_connection.messages) == 1
    assert json.loads(open_connection.messages[0]) == message