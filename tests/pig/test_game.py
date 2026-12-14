"""Tests for pig.game."""

import pytest

from pig.game import PigGame


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


# @pytest.fixture
# def game2():
#     """A two-player game with a low goal, so that a few rolls can win it."""
#     return PigGame(["Ada", "Bo"])

def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Ada":0, "Bo":0}


def test_a_new_game_is_not_over(game):
    assert game.is_over() == False


def test_the_goal_is_100_when_none_is_given():
    game = PigGame(["Ada", "Bo"])

    assert game.goal == 100
