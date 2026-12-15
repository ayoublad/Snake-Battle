import json
from game.serialization import game_to_dict
from websockets.exceptions import ConnectionClosed

class NetworkDisplay:
    def __init__(self, connections):
        self.connections = connections

    async def send_to_all(self, message):
        text = json.dumps(message)
        for connection in self.connections:
            try:
                await connection.send(text)
            except ConnectionClosed:
                print("Un joueur s'est déconnecté. Impossible d'envoyer le message.")

    async def send_to_player(self, player_id, message):
        text = json.dumps(message)
        try:
            await self.connections[player_id].send(text)
        except ConnectionClosed:
            print("Un joueur s'est déconnecté. Impossible d'envoyer le message.")

    async def show_turn(self, game, player):
        await self.send_to_all({
            "type": "state",
            "game": game_to_dict(game)
        })

    async def show_move(self, player, direction):
        await self.send_to_all({
            "type": "move",
            "player_id": player.player_id,
            "direction": direction.name
        })

    async def show_refused(self, player):
        await self.send_to_player(player.player_id, {
            "type": "refused"
        })

    async def show_game_over(self, game, winner):
        await self.send_to_all({
            "type": "game_over",
            "game": game_to_dict(game),
            "winner_id": winner.player_id
        })