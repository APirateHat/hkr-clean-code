# The dice example

## What it does

It rolls 5 dice and sums the total which is then printed.

- `Hand` 
    - Found in the file [dice.py](src/dice/dice.py)
    - The hand class holds a list of dice with the amount of default 5. Has a `roll` and a `total` method.
- `Die`
     - Found in the file [dice.py](src/dice/dice.py)
    - Returns a value from 1 to amount of sides. Default being 6 sides. Has a `roll` method.
- `Main`
     - Found in the file [__main__.py](src/dice/__main__.py)
    - Main calls the `roll` method from the `Hand` class and prints the results.

## The code 

```python 
def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
    if sides < 2:
        raise ValueError(f"a die needs at least 2 sides, got {sides}")
    self.sides = sides
    self._rng = rng or random.Random()
    self.value: int | None = None
```

The die receives its random values from the rng parameter and `Random` class. The argument is not used in the actual program but is when the test runs. A value which is not random can be used as argument during tests.

## Measurements


|Method               |Cyclomatic complexity             |Cognitive omplexity            |
|-------------------|------------------:|------------------:|
|Die.roll()               |1                   |0              |
|Hand.roll()              |2                   |0
|Hand.total()             |3                   |1

Metrics collected using the command `uv run poe metrics`

## Test coverage

![Coverage report.](img/coverage.png)
*Figure 1. All statements for the tests are green!*

## Diagrams

```mermaid
classDiagram
  Hand *-- Die
  class Die {
    +int sides
    +int value
    +roll() int
  }
  class Hand {
    +list dice
    +roll() list
    +total() int
  }
```