import asyncio
from game.directions import Direction

class NetworkPlayer:
    def __init__(self, name, player_id):
        self.name = name
        self.player_id = player_id
        self.queue = asyncio.Queue()

    async def choose_direction(self, game):
        while True:
            message = await self.queue.get()
            if not message:
                print("Aucune réponse fournie.")
                continue
            try:
                direction = Direction[message.strip().upper()]
            except:
                print("Direction invalide. Veuillez recommencer.")
                continue
            return direction