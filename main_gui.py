from game.strategic_ai_player import StrategicAIPlayer
from game.human_player import HumanPlayer
from game.pygame_display import PygameDisplay
from game.pygame_human_player import PygameHumanPlayer
from game.play import play_game, create_game

import pygame

WIDTH = 15
HEIGHT = 10
DENSITY = 0.2

def main():
    pygame.init()
    running = True
    scores = [0, 0]  # Initialize scores for both players
    name_human = input("Enter your name: ")
    players = [PygameHumanPlayer(name_human, player_id=0), StrategicAIPlayer("AI", player_id=1)] 
    display = PygameDisplay(width=WIDTH, height=HEIGHT, size_cell=40)
    display.show_home_screen()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            break
        if not running:
            break
        pygame.time.delay(100)  # Delay to avoid busy waiting
    while running:
        game = create_game(width=WIDTH, height=HEIGHT, density=DENSITY)
        winner = play_game(game=game, players=players, display=display)
        scores[winner] += 1  # Update the score for the winning player
        clock = pygame.time.Clock()
        running2 = True
        while running2:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    running2 = False
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        running2 = False
            display.show_end_screen(players, scores, winner)
            clock.tick(30) #Limit the frame rate to 30 FPS
    pygame.quit()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted by user.")