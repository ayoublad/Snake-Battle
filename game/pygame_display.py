import asyncio

import pygame
from assets.colors import *
from game.directions import Direction
from game.difficulty import Difficulty

class PygameDisplay:
    def __init__(self, width, height, size_cell=40):
        self.width = width
        self.height = height
        self.size_cell = size_cell
        self.info_bar_height = 40
        pygame.init()
        self.screen = pygame.display.set_mode(size=(self.width * self.size_cell, (self.height * self.size_cell) + self.info_bar_height))
        pygame.display.set_caption("Snake Battle")
        #font = pygame.font.Font("assets/fonts/Pricedown Bl.otf", 28)
        font = pygame.font.SysFont("ubuntu", 28)  # Use default font if the custom font is not available
        self.font = font

    async def wait_for_key(self, allowed_keys):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key in allowed_keys:
                        return event.key
            clock.tick(30) 
            await asyncio.sleep(0.01) 

    def draw_info_bar(self, text):
        pygame.draw.rect(self.screen, LIGHT_GREY, pygame.Rect(0, self.height * self.size_cell, self.width * self.size_cell, self.info_bar_height))
        text_surface = self.font.render(text, True, BLACK)
        self.screen.blit(text_surface, (10, self.height * self.size_cell + 10))
        pygame.display.flip()

    def draw_text(self, text, y):
        text_surface = self.font.render(text, True, BLACK)
        text_rect = text_surface.get_rect(center=(self.width * self.size_cell // 2, y))
        self.screen.blit(text_surface, text_rect)

    def cell_color(self, game, cell):
        if game.snakes[0].head() == cell:
            return LIGHT_GREEN
        if game.snakes[0].is_cell_occupied(cell):
            return DARK_GREEN
        if game.snakes[1].head() == cell:
            return LIGHT_RED
        if game.snakes[1].is_cell_occupied(cell):
            return DARK_RED
        if game.arena.is_wall(cell):
            return BLACK
        return WHITE

    def draw_arena(self, game):
        self.screen.fill(LIGHT_GREY)
        head_colors = {0: LIGHT_GREEN, 1: LIGHT_RED}
        for y in range(0, self.height):
            for x in range(0, self.width):
                pixel_x = x * self.size_cell
                pixel_y = y * self.size_cell
                cell = (x, y)
                color = self.cell_color(game, cell)
                pygame.draw.rect(self.screen, color, pygame.Rect(pixel_x, pixel_y, self.size_cell - 1, self.size_cell - 1))
        for snake_index, head_color in head_colors.items():
            cell = game.snakes[snake_index].head()
            pixel_x = cell[0] * self.size_cell
            pixel_y = cell[1] * self.size_cell
            direction = self.head_direction(game, snake_index)
            triangle = self.head_triangle(cell, direction)
            pygame.draw.rect(self.screen, WHITE, pygame.Rect(pixel_x, pixel_y, self.size_cell - 1, self.size_cell - 1))
            pygame.draw.polygon(self.screen, head_color, triangle)
    
    def head_direction(self, game, snake_index):
        head = game.snakes[snake_index].head()
        neck = game.snakes[snake_index].neck()
        if neck is not None:
            dx = head[0] - neck[0]
            dy = head[1] - neck[1]
            return Direction((dx, dy))  # Return the direction based on the difference between head and neck
        else:
            if snake_index == 0:
                return Direction.RIGHT  
            elif snake_index == 1:
                return Direction.LEFT 

    def head_triangle(self, cell, direction):
        #possible optimization:  try using the regularity of the array to avoid having to copy and paste almost identical formulas four times
        px = self.size_cell * cell[0]
        py = self.size_cell * cell[1]
        size = self.size_cell - 1
        if direction == Direction.UP:
            return [(px + size // 2, py), (px, py + size), (px + size, py + size)]
        elif direction == Direction.DOWN:
            return [(px + size // 2, py + size), (px, py), (px + size, py)]
        elif direction == Direction.LEFT:
            return [(px, py + size // 2), (px + size, py), (px + size, py + size)]
        elif direction == Direction.RIGHT:
            return [(px + size, py + size // 2), (px, py), (px, py + size)]

    async def show_turn(self, game, player):
        self.draw_arena(game)
        self.draw_info_bar(f"Turn: {game.turn} - {player.name}'s turn")

    async def show_move(self, player, direction):
        await asyncio.sleep(0.1)
        self.draw_info_bar(f"{player.name} played direction: {direction.name}")

    async def show_refused(self, player):
        self.draw_info_bar(f"{player.name}'s move was refused. Please choose a different direction.")

    async def show_game_over(self, game, winner):
        self.draw_arena(game)
        text = f"{winner.name} wins!"
        self.draw_info_bar(text)
    
    async def show_home_screen(self):
        self.screen.fill(WHITE)
        text = "Welcome to Snake Battle!"
        self.draw_text(text, y=self.height * self.size_cell // 2 - 20)
        text_instructions = "Press Enter to start the game."
        self.draw_text(text_instructions, y=self.height * self.size_cell // 2 + 20)
        pygame.display.flip()

    async def show_end_screen(self, players, scores, winner, next_difficulty):
        self.screen.fill(WHITE)
        lines = [
            f"{players[winner].name} wins!",
            f"Scores: {players[0].name}: {scores[0]}, {players[1].name}: {scores[1]}",
        ]
        if winner == 0:
            if next_difficulty is not None:
                label, _ = next_difficulty.value
                lines.append(f"Press N to go to the next level: {label}")
            else:
                lines.append("You defeated our strongest AI!")
        lines+=[
            "Press R to replay",
            "Press D to choose a different difficulty",
            "Press Escape to exit",
        ]

        spacing = 40
        center_y = self.height * self.size_cell // 2
        start_y = center_y - (len(lines) - 1) * spacing // 2
        for i, line in enumerate(lines):
            self.draw_text(line, y=start_y + i * spacing)
        pygame.display.flip()

    def draw_name_screen(self, name):
        self.screen.fill(WHITE)
        text = "Enter your name (max 20 characters):"
        self.draw_text(text, y=self.height * self.size_cell // 2 - 20)
        self.draw_text(name, y=self.height * self.size_cell // 2 + 20)
        pygame.display.flip()

    async def ask_name(self):
        clock = pygame.time.Clock()
        name = ""
        self.draw_name_screen(name)
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        if name:
                            return name
                    if event.key == pygame.K_BACKSPACE:    
                        if name:
                            name = name[:-1]
                            self.draw_name_screen(name)
                elif event.type == pygame.TEXTINPUT:
                    if len(name) < 20:  # Limit the name length to 20 characters
                        name += event.text
                        self.draw_name_screen(name)
            clock.tick(30)
            await asyncio.sleep(0)

    async def show_difficulty_screen(self):
        self.screen.fill(WHITE)
        text = "Choisissez votre difficulté"
        title_y = self.height * self.size_cell // 2 - 60
        self.draw_text(text, y=title_y)
        for number, difficulty in enumerate(Difficulty, start=1):
            label, _ = difficulty.value
            text_level = f"{number} - {label}"
            self.draw_text(text_level, y=title_y + number * 40)
        text_guide = "Appuyez sur 1, 2, 3 ou 4 pour choisir la difficulté."
        self.draw_text(text_guide, y=title_y + 200)
        pygame.display.flip()

    async def choose_difficulty(self):
        await self.show_difficulty_screen()
        list_difficulty = list(Difficulty)
        key = await self.wait_for_key([pygame.K_1 + i for i in range(len(list_difficulty))])
        index_level = key - pygame.K_1
        return list_difficulty[index_level]