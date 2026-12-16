import asyncio
import json
import traceback
import os
from collections import deque
from websockets.asyncio.server import serve
from game.network_player import NetworkPlayer, PlayerDisconnected
from game.network_display import NetworkDisplay
from game.play import create_game, play_game

WIDTH = 15
HEIGHT = 10
DENSITY = 0.2

waiting_players = deque()
running_games = set()

def log_game_exception(task):
    if task.cancelled():
        return

    error = task.exception()

    if error is not None:
        traceback.print_exception(error)

async def run_game(player_0, websocket_0, player_1, websocket_1):
    await websocket_0.send(json.dumps({
        "type": "start",
        "player_id": 0
    }))
    await websocket_1.send(json.dumps({
            "type": "start",
            "player_id": 1
    }))
    display = NetworkDisplay([websocket_0, websocket_1])
    game = create_game(width=WIDTH, height=HEIGHT, density=DENSITY)
    try:    
        await play_game(game=game, players=[player_0, player_1], display=display)
    except PlayerDisconnected as error:
        print(f"Le joueur {error.player_id} s'est déconnecté. Fin de la partie.")
        opponent_id = 1 - error.player_id
        await display.send_to_player(opponent_id, {
            "type": "opponent_left"
        })

async def handler(websocket):
    player = NetworkPlayer(name="Joueur", player_id=None)
    if waiting_players:
        opponent, opponent_websocket = waiting_players.popleft()
        opponent.player_id = 0
        player.player_id = 1
        task = asyncio.create_task(run_game(opponent, opponent_websocket, player, websocket))
        running_games.add(task)
        task.add_done_callback(running_games.discard)
        task.add_done_callback(log_game_exception)
    else:
        waiting_players.append((player, websocket))
        await websocket.send(json.dumps({
            "type": "waiting"
        }))

    try:
        async for message in websocket:
            player.queue.put_nowait(message)
    finally:
        player.queue.put_nowait(None)
        if (player, websocket) in waiting_players:
            waiting_players.remove((player, websocket))

async def main():
    host = os.getenv("HOST", "localhost")
    port = int(os.getenv("PORT", "8765"))
    async with serve(handler, host, port) as server:
        print(f"Serveur Snake Battle sur ws://{host}:{port}")
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())