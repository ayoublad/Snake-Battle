import pytest
from game.difficulty import Difficulty

@pytest.mark.parametrize("current_level, expected_level", [
    (Difficulty.EASY, Difficulty.MEDIUM),
    (Difficulty.MEDIUM, Difficulty.HARD),
    (Difficulty.HARD, Difficulty.EXPERT)
])
def test_next_level_returns_the_following_difficulty(current_level, expected_level):
    assert current_level.next_level() == expected_level

def test_next_level_returns_none_for_the_last_level():
    assert Difficulty.EXPERT.next_level() is None