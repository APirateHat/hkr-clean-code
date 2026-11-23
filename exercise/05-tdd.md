# 05 TDD: a computer player, test first

You add a new feature to your game of Pig: a computer player that decides when to roll and when to hold. You build
it test first, in the cycle red, green, refactor, from a test list you are given, and you commit each step so that
your history shows how you worked. That is how the new feature in Assignment 2 is built. It takes about 1.5–2 hours.

## Background

In test-driven development (TDD) you never write code without a failing test that asks for it. The work goes in a
cycle of a few minutes:

1. **Red.** Write one small test for the next behaviour on your list. Run it and see it fail.
2. **Green.** Write the simplest code that makes it pass, even if it looks naive.
3. **Refactor.** With all tests green, improve the names and the structure of the code and the tests. Run the tests
   after each change.

The test list keeps you to one small step at a time, and the failing test proves that the test can fail and that it
checks what you think. [Test-driven development](../doc/test-driven-development.md) explains the cycle, why it
works, and what it costs, with a worked example; read it first.

**Your commits show the cycle.** In this exercise you commit each step, with a message that starts with the step:

```text
Red: HoldAt rolls below its limit
Green: HoldAt rolls below its limit
Refactor: name the two reasons to hold
```

A red commit has a failing test, so `uv run poe check` fails on it: that is the point of it. Run `uv run poe lint` and
`uv run poe format-check` before a red commit, and push only after a green one, so that your remote always ends on
working code. In Assignment 2, your group's history should show the new feature built the same way.

## Before you start

You have done [04 Unit tests and coverage](04-unit-tests.md): `tests/pig/test_game.py` tests the rules, the bug at
the goal is fixed, and your work is committed. Pull the latest material:

```bash
git pull --no-edit upstream main
```

The code of this exercise is your own: you write it in `src/pig/` and `tests/pig/`, where your code from 04 is.

## 1. Refactor first: share the fake die

The tests of the computer player need the `FakeDie` you wrote in 04, but it is in `test_game.py`. Rather than a
copy, make it a fixture that every test in `tests/pig/` can use. That is a refactoring of the tests: the structure
changes, the behaviour does not, and the tests are green before and after.

Create `tests/pig/conftest.py`, and move the `FakeDie` class there from `test_game.py`, with a fixture that hands it
out:

```python
"""Shared test helpers for the pig package."""

import pytest


class FakeDie: ...  # moved here from test_game.py, unchanged


@pytest.fixture
def fake_die():
    """Make a die that rolls the given values: fake_die(6, 6, 1)."""
    return FakeDie
```

pytest reads `conftest.py` by itself and gives its fixtures to every test in the directory. The `...` in the
class above stands for the whole class from 04; it is no longer in `test_game.py`. A test that used
`FakeDie(5, 1)` now asks for the fixture as a parameter and calls it, for example (your test names may differ):

```python
def test_a_one_loses_the_turn_total(game, fake_die):
    game.die = fake_die(5, 1)
```

Run the tests: they pass, as before. Commit:

```bash
git add tests/pig/
git commit -m "Refactor: share the fake die through conftest.py"
```

## 2. The feature and the test list

The computer player is a *strategy*: an object that looks at the game and decides whether the current player rolls
again. A well-known one for Pig is *hold at 20*: roll until the turn total is 20 or more, then hold. A function plays
a whole turn with a strategy. When you are done, it can be used like this:

```python
from pig.computer import HoldAt, play_turn

game = PigGame(["Ada", "Bo"])
play_turn(game, HoldAt(20))  # Ada's turn, played by the computer
```

The test list, in the order to take it:

```text
HoldAt
  1. HoldAt(20) rolls when the turn total is 0
  2. HoldAt(20) holds when the turn total is 20
  3. HoldAt(20) rolls when the turn total is 19, and holds at 25
  4. the limit is 20 by default
  5. the limit can be chosen: HoldAt(10) holds at 10
  6. holds below the limit when holding wins the game: score 95, turn total 5, goal 100
  7. rolls when holding is one short of winning: score 95, turn total 4

play_turn
  8. rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give a score of 22, and it is Bo's turn
  9. stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
 10. returns the values it rolled
 11. can win the game: score 95, a 6, and Ada has won
 12. two computer players play a whole game to the end
```

Put the list as a comment at the top of the test file, and tick off each item as it turns green. Add an item when
you think of a case the list does not have.

## 3. The first cycle

**Red.** Create `tests/pig/test_computer.py` with a fixture for a game and the first test:

```python
"""Tests for pig.computer: a computer player for Pig, built test first."""

import pytest

from pig.computer import HoldAt
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    assert HoldAt(20).wants_to_roll(game)
```

Run it, `uv run pytest tests/pig -v`. It fails: there is no `pig.computer`. That is a fine first red; read the
message, it says exactly what is missing. Commit the red step:

```bash
uv run poe lint
git add tests/pig/test_computer.py
git commit -m "Red: HoldAt rolls when the turn total is 0"
```

**Green.** Create `src/pig/computer.py` with the simplest code that makes the test pass:

```python
"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit):
        self.limit = limit

    def wants_to_roll(self, game):
        return True
```

`return True` looks like cheating, and it is on purpose (*fake it*): the test passes, and the next test will force
real code. Run the tests, then commit the green step:

```bash
uv run poe check
git add src/pig/computer.py
git commit -m "Green: HoldAt rolls when the turn total is 0"
```

**Refactor.** Look at the code and the test: is there a name to improve, something duplicated? Not yet. Go on to
the next item.

## 4. Red, green, through the list

Take items 2–7 one at a time, each in its own cycle: write the test, see it fail, commit red; make it pass, commit
green; refactor if there is something to improve, and commit that too. Some hints:

- **Item 2** makes `return True` wrong, so you need a real comparison. Set the situation in the arrange part of the
  test, `game.turn_total = 20`.
- **Item 3** may pass at once, and so may items 5 and 7. A test that passes at once is fine, it confirms the design
  rather than drives it, but check that it can fail: move the edge of your comparison for a moment (`<` to `<=`, or
  `>=` to `>`) and see a test go red. Commit the test as a green step. It is a good place for
  `parametrize`.
- **Item 4** is a default value for `limit`.
- **Item 6** needs the player's score: `game.scores[game.player]` and `game.goal`. Item 7 checks the edge next to it.
  The condition may get longer than the 120 characters ruff allows: break it over lines inside parentheses, or leave
  it to the refactoring in step 5, which splits it.

Keep the steps small. If a test needs more than a few lines of new code, the step is too big: write a smaller test
first.

## 5. Refactor, with the tests green

After item 7, `wants_to_roll` says two things in one line: it holds when the turn total has reached the limit, and
when holding would win. Refactor it so that the code says that in words, for example:

```python
def wants_to_roll(self, game):
    return not (self._reached_the_limit(game) or self._holding_wins(game))
```

with two small methods, one for each reason. Then look at the tests: are there tests that are the same but for a
value, which `parametrize` could make one? Do the names say what should happen? Add type hints and docstrings to
`computer.py`, as in `game.py`.

Run the tests after each change; they stay green all the way. A refactoring that turns a test red was not a
refactoring: undo it and take a smaller step. Commit:

```bash
uv run poe check
git add src/pig/computer.py tests/pig/test_computer.py
git commit -m "Refactor: name the two reasons to hold"
```

## 6. Play a turn

Now the function that plays a turn, items 8–11, in the same cycle. Import it in the test file, and use the fake die:

```python
def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"
```

The fake die makes the turn the same every time: it rolls 6, 6 and 6 (18, under the limit), then 4 (22), and holds.
If `play_turn` rolls once too often, the fake die runs out of values and the test fails with an `IndexError`: that
is a useful failure too. Item 9 needs `play_turn` to stop on a 1 without holding, since the game has already passed
the turn to Bo.

Refactor when the tests are green, and commit each step.

## 7. A whole game

Item 12 puts it together: two computer players play until someone wins. The die is real here, so the test cannot
know who wins, only that the game ends and that the winner reached the goal:

```python
def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Ada", "Bo"])
    players = {"Ada": HoldAt(20), "Bo": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
```

Then use your code for something: which is the better strategy, holding at 20 or at 25? Let them play 1000 games in
the interpreter, `uv run python`:

```python
from pig.computer import HoldAt, play_turn
from pig.game import PigGame

wins = {20: 0, 25: 0}
for n in range(1000):
    names = ["twenty", "twenty-five"] if n % 2 == 0 else ["twenty-five", "twenty"]
    game = PigGame(names)
    players = {"twenty": HoldAt(20), "twenty-five": HoldAt(25)}
    while not game.is_over():
        play_turn(game, players[game.player])
    wins[players[game.winner].limit] += 1
print(wins)
```

The two take turns to start, since the first player has an advantage. Try other limits. Which wins most?

## 8. Look at the history

```bash
git log --oneline
```

Your history should read as the work went: a refactoring of the tests, then red, green and refactor for each item on
the list. That is what the teacher looks for in the history of Assignment 2.

## 9. Your findings on TDD

Write a few lines in your `report.md`, under *4 TDD*, on what you saw in this exercise: what you did, with a commit or a
line as evidence, and a question you are not sure of the answer to. Bullets are fine for now. Some questions to start
from:

- Where did the tests decide the design: the names, the parameters, the split into `HoldAt` and `play_turn`?
- Was any step too big, so that you were red for long? What did you do?
- How did it feel to write the test first, compared with 04, where the code came first?

## Check and commit

```bash
uv run poe check
uv run poe coverage
git add src/pig/computer.py tests/pig/ report.md
git commit -m "Pig: a computer player that holds at a limit, built test first"
git push
```

`uv run poe coverage` should show 100 % for `src/pig/computer.py`: in TDD, no line was written without a test.

### Verify

- [ ] `FakeDie` is in `tests/pig/conftest.py`, and both test files use it through the `fake_die` fixture.
- [ ] `tests/pig/test_computer.py` has a test for each item on the list, and they pass.
- [ ] `src/pig/computer.py` has `HoldAt` and `play_turn`, with names that say why the player holds.
- [ ] `git log --oneline` shows red, green and refactor commits, one cycle after another.
- [ ] `uv run poe coverage` shows 100 % for `src/pig/computer.py`.
- [ ] You know which of your strategies wins most, and how you found out.
- [ ] `uv run poe check` passes, and your commits are pushed.

## Read more

- [Test-driven development](../doc/test-driven-development.md), the cycle, an example, and the research
- [Unit testing with pytest](../doc/unit-testing.md), fixtures and `conftest.py`
- Kent Beck, *Test-Driven Development: By Example* (Addison-Wesley, 2002)
- Kent Beck, Canon TDD: https://tidyfirst.substack.com/p/canon-tdd
- Martin Fowler, Test Driven Development: https://martinfowler.com/bliki/TestDrivenDevelopment.html
- pytest, sharing fixtures with `conftest.py`: https://docs.pytest.org/en/stable/reference/fixtures.html
