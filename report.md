# My view on clean code: *a title of your own*

- **Name:** *Anton Bjäreborn*
- **Email:** *anton.bjareborn0157@stud.hkr.se*
- **Education program:** *Software Development*
- **Group in Assignment 2:** *Group 7*
[Repo](https://github.com/johannaidaa/group13_assignment2)
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

I would say clean code is code with clear variable and method names. The code should be loosely coupled and made to be easily modified. Parameters in functions should be used so they work with different kinds of variables for easier testing. Code should be written in bite-sized classes or components that can easily be reused for other purposed.

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did

I added tests according to the exercise. Here I test when the player loses a turn it should pass the turn to the other player [25db120
](https://github.com/APirateHat/hkr-clean-code/commit/25db120bf0fadb2b5f5821b85452385d7f961f65). Two players "Ada" and "Bo" are playing, Ada loses her turn and it should pass over to Bo. The test passes which shows that it does.

Tests seem to be a good way to find unintended behaviour, but that also is dependant on actually writing the correct test cases. 

If you want to keep a certain behaviour while still changing the code I can see how tests are very useful.

**Coverage ran the line with the bug, and both of its branches. Why did that not find it?**

I assume it was because the method was covered in a different test case. Coverage doesn't check for all cases because it wouldn't know them.

**What does 100 % coverage tell you, and what does it not? Is a low coverage more or less informative than a high?**

Coverage tells you which methods have test cases but won't tell you more than that which makes 100% basically as informative as 0%. It does give some kind of metric which might be useful which I'm unaware of at this time.

**Which other edges of the rules would you test: a hold with a turn total of zero, a goal of 1?**

Why not both?

### An open question

Wouldn't test driven development be useless if you haven't found the correct cases to test?

### What I think now

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

### An open question

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
