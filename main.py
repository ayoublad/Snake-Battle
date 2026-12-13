import asyncio

from game.pygame_display import PygameDisplay
from game.pygame_human_player import PygameHumanPlayer
from game.play import play_game, create_game
from game.difficulty import Difficulty

import pygame

WIDTH = 15
HEIGHT = 10
DENSITY = 0.2

async def main():
    pygame.init()
    scores = {difficulty : [0, 0] for difficulty in Difficulty} 
    display = PygameDisplay(width=WIDTH, height=HEIGHT, size_cell=40)
    await display.show_home_screen()
    key = await display.wait_for_key([pygame.K_RETURN, pygame.K_ESCAPE])  # Wait for Enter or Escape key
    if key == pygame.K_ESCAPE:
        pygame.quit()
        return
    
    name_human = await display.ask_name()
    current_difficulty = await display.choose_difficulty()
    label, ai_class = current_difficulty.value
    players = [PygameHumanPlayer(name_human, player_id=0), ai_class(f"IA {label}", player_id=1)]
    while True:
        game = create_game(width=WIDTH, height=HEIGHT, density=DENSITY)
        winner = await play_game(game=game, players=players, display=display)
        scores[current_difficulty][winner] += 1  # Update the score for the winning player
        await display.show_end_screen(players, scores[current_difficulty], winner)
        key = await display.wait_for_key([pygame.K_r, pygame.K_ESCAPE])  # Wait for R or Escape key
        if key == pygame.K_ESCAPE:
            break
    pygame.quit()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nGame interrupted by user.")