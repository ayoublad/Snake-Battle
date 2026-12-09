import asyncio

from game.strategic_ai_player import StrategicAIPlayer
from game.pygame_display import PygameDisplay
from game.pygame_human_player import PygameHumanPlayer
from game.play import play_game, create_game

import pygame

WIDTH = 15
HEIGHT = 10
DENSITY = 0.2

async def main():
    pygame.init()
    scores = [0, 0]  # Initialize scores for both players
    display = PygameDisplay(width=WIDTH, height=HEIGHT, size_cell=40)
    await display.show_home_screen()
    key = await display.wait_for_key([pygame.K_RETURN, pygame.K_ESCAPE])  # Wait for Enter or Escape key
    if key == pygame.K_ESCAPE:
        pygame.quit()
        return
    name_human = await display.ask_name()
    players = [PygameHumanPlayer(name_human, player_id=0), StrategicAIPlayer("AI", player_id=1)] 
    while True:
        game = create_game(width=WIDTH, height=HEIGHT, density=DENSITY)
        winner = await play_game(game=game, players=players, display=display)
        scores[winner] += 1  # Update the score for the winning player
        await display.show_end_screen(players, scores, winner)
        key = await display.wait_for_key([pygame.K_r, pygame.K_ESCAPE])  # Wait for R or Escape key
        if key == pygame.K_ESCAPE:
            break
    pygame.quit()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nGame interrupted by user.")