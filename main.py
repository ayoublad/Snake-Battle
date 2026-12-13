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
    scores = [0, 0]  # Initialize scores for both players
    display = PygameDisplay(width=WIDTH, height=HEIGHT, size_cell=40)
    await display.show_home_screen()
    key = await display.wait_for_key([pygame.K_RETURN, pygame.K_ESCAPE])  # Wait for Enter or Escape key
    if key == pygame.K_ESCAPE:
        pygame.quit()
        return
    name_human = await display.ask_name()
    
    await display.show_difficulty_screen()
    list_difficulty = list(Difficulty)
    key = await display.wait_for_key([pygame.K_1 + i for i in range(len(list_difficulty))])  # Wait for keys 1, 2, 3, or 4
    index_level = key - pygame.K_1
    
    current_difficulty = list_difficulty[index_level]
    label, ai_class = current_difficulty.value
    players = [PygameHumanPlayer(name_human, player_id=0), ai_class(f"IA {label}", player_id=1)]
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