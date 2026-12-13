from enum import Enum
from game.random_ai_player import RandomAIPlayer
from game.prudent_ai_player import PrudentAIPlayer
from game.strategic_ai_player import StrategicAIPlayer  
from game.minimax_ai_player import MinimaxAIPlayer

class Difficulty(Enum):
    EASY = ("Facile", RandomAIPlayer)
    MEDIUM = ("Moyen", PrudentAIPlayer)
    HARD = ("Difficile", StrategicAIPlayer) 
    EXPERT = ("Expert", MinimaxAIPlayer)

    def next_level(self):
        """Renvoie le niveau suivant, ou None si c'est le dernier niveau."""
        list_difficulty = list(Difficulty)
        index_current_level = list_difficulty.index(self)
        if index_current_level < len(list_difficulty) - 1:
            return list_difficulty[index_current_level + 1]
        return None 