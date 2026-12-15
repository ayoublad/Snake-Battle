import asyncio
from game.directions import Direction

class PlayerDisconnected(Exception):
    def __init__(self, player_id):
        super().__init__(f"Le joueur {player_id} s'est déconnecté.")
        self.player_id = player_id

class NetworkPlayer:
    def __init__(self, name, player_id):
        self.name = name
        self.player_id = player_id
        self.queue = asyncio.Queue()

    async def choose_direction(self, game):
        while not self.queue.empty():
            message = await self.queue.get()
            if message is None:
                raise PlayerDisconnected(self.player_id)
        while True:
            message = await self.queue.get()
            if message is None:
                raise PlayerDisconnected(self.player_id)
            try:
                return Direction[message.strip().upper()]
            except KeyError:
                print("Direction invalide. Veuillez recommencer.")