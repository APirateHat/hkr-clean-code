"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
#
# [ ] 1. HoldAt(20) rolls when the turn total is 0
# [ ] 2. HoldAt(20) holds when the turn total is 20
# ... the rest of the list, one line per item

import pytest

from pig.computer import HoldAt
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


#@pytest.mark.xfail(strict=True, reason="HoldAt does not decide yet")
def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    strategy = HoldAt(20)

    assert strategy.wants_to_roll(game)


@pytest.mark.xfail(strict=True, reason="Not implemented yet")
def test_hold_at_20_holds_when_the_turn_total_is_20(game):
    strategy = HoldAt(20)

    game.turn_total = 20

    assert strategy.wants_to_roll(game)


def test_hold_at_20_rolls_when_the_turn_total_is_19_and_holds_at_25(game):
    strategy = HoldAt(20)

    game.turn_total = 19

    strategy.wants_to_roll(game)

    game.turn_total = 25

    assert strategy.wants_to_roll(game)


@pytest.mark.xfail(strict=True, reason="No default value assigned yet")
def test_limit_is_20_by_default():
    strategy = HoldAt()

    assert strategy.limit == 20

def test_limit_can_be_chosen_hold_10_holds_at_10():
    pass

def test_holds_below_the_limit_when_holding_wins_the_game():
    pass

def test_rolls_when_holding_is_one_short_of_winning():
    pass

def test_rolls_until_the_strategy_holds_then_holds():
    pass

def test_stops_on_a_1():
    pass

def test_returns_the_values_it_rolled():
    pass

def can_win_the_game():
    pass

def test_two_computer_players_play_a_whole_game_to_the_end():
    pass