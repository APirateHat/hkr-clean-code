# Writing the report for Assignment 3

The report in Assignment 3 is a short *technical report*: it tells a reader what you did to a piece of code, what
you measured, and what you make of it. This article explains what each part should contain and how to write it in
Markdown, with tables, code, images and diagrams. The task itself and the grading criteria are in Canvas.

## Get started

The template is [`doc/report-template.md`](report-template.md). Copy it to the root of your repo when you start on
the report, and write in the copy:

```bash
cp doc/report-template.md report.md
git add report.md
git commit -m "Report: start from the template"
```

Never write in `doc/report-template.md` itself: it belongs to the template and may be updated. Put the images of
your report in a directory `img/` in the root. Write the report as you go, not at the end: a few notes in each part
after each working session are worth far more than your memory of them two weeks later.

## Who you write for

Write for a fellow student who knows Python and has taken a programming course, but has not seen your code or this
assignment. They should be able to follow what you did, check your numbers and judge your conclusions without
asking you. That reader decides most choices: explain the terms the course introduced (cyclomatic complexity,
characterisation test) the first time you use them, show code rather than describe it, and give numbers rather than
adjectives.

A technical report is factual and to the point. You may write "I", since it is your work; avoid filler such as
"in today's society, code is everywhere".

## The parts, one by one

The headings are fixed and numbered. The rough lengths below are for guidance; the whole report is often 6–10 pages
when printed, figures and tables included.

### Name and video

Your name, and a link to your video (5–7 minutes) at the top, where the reader looks first. Make sure the link works
for someone who is not logged in.

### 1 Introduction (half a page)

What the report is about: the code you worked with, the question you look into, and how the report is organised.
The question can be as simple as "how much more sustainable did the code become, and how well do the metrics show
it?". End with one or two sentences on what the reader will find, so they know where the report is going.

### 2 The code before (1 page)

The starting point: Assignment 2's code base and the code for your own refactoring. What does it do, and what made
it hard to read, test and change? Name the problems with the words from the course (*long function*, *duplicated
code*, *mixed responsibilities*, *magic numbers*) and show a short excerpt of each, not whole files. The figures
belong in Results; here you describe what you saw when you read the code.

### 3 How I worked (1–2 pages)

How you got from before to after:

- How you put the code under test: which characterisation tests, what was hard to test and how you solved it.
- The refactorings, in the order you made them, with their names where they have one (*extract function*, *replace
  magic number with constant*, *introduce parameter*). Show one or two of them as before-and-after excerpts.
- The tools: which commands you ran, and the settings if you changed any.
- How the commit history shows the work. Link to a few commits rather than retelling all of them.

The test of this part: could another student repeat your steps from it?

### 4 Results (1–2 pages)

The measurements, before and after, in tables. Typical measures: cyclomatic and cognitive complexity of the worst
functions, maintainability index per file, linter warnings, test coverage, number of lines, number of tests. Say
how you measured (the command, the version of the code: a commit or a tag), so that someone else can repeat it.

Describe what the numbers show ("the most complex function went from 14 to 4"), but save the interpretation for the
Discussion. A table with a short paragraph of text is easier to read than either alone.

### 5 Discussion (1–2 pages)

The heart of the report, and where the higher grades are decided. What do your numbers say about sustainable code,
and what do they not say? Questions to start from:

- Did the code become easier to read, test and change, in your own experience? Do the numbers agree?
- Which measures told you something useful, and which were misleading or easy to game?
- What did the tests make possible, and where did they get in the way?
- What does the literature (the lectures' sources, books, articles) say, and does your experience match it?

Weigh the three against each other: your measurements, your experience and the literature. Disagreements between
them are the most interesting things to write about.

### 6 Conclusions (half a page)

Short answers to the question in the Introduction, and what you would do differently next time. No new material
here: everything you conclude should be backed by what you wrote in Results and Discussion.

### 7 References

The sources you refer to in the text, in one consistent style. A simple author-year style works well:

```markdown
Refactoring is "a change made to the internal structure of software to make it easier to understand and cheaper
to modify without changing its observable behavior" (Fowler, 2018, ch. 2).

## 7 References

- Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.). Addison-Wesley.
- Campbell, G. A. (2017). *Cognitive Complexity*. SonarSource.
  https://www.sonarsource.com/docs/CognitiveComplexity.pdf
```

Each source in the list is referred to in the text, and each reference in the text is in the list. A web page needs
its author or organisation, title, year and address. Tool documentation counts as a source when you use what it
says.

### 8 Today I learned (a few lines)

What you take with you from the course, in your own words: an insight, a habit you will keep, something that
surprised you. This part is personal and short.

## The video

The video is the oral part: 5–7 minutes where you show your code before and after and present your main
conclusions. Record your screen and your voice, with your face if you like (OBS Studio is free, and so is the
screen recording built into Windows and macOS). Show code and numbers rather than slides full of text, and keep to
the time. Upload it where the teacher can watch it through the link, for example YouTube as *unlisted*.

## Markdown: what you need

The report is a Markdown file, which GitLab and GitHub show as a formatted page. In VS Code, Ctrl+Shift+V
(Cmd+Shift+V on macOS) opens a preview beside the file. Check the result on your remote as well, since that is
where the teacher reads it.

### Text

```markdown
## A heading (two # for the report's headings, three for a sub-heading)

A paragraph is lines of text with an empty line before and after. *Italics* for terms, **bold** sparingly,
`code` for names from the code such as `Hand.total()`.

- A bullet list
- with two items

1. A numbered list
2. with two items

A [link to a page](https://docs.pytest.org/) and a [link to a file in the repo](src/dice/dice.py).
```

### Code

Code goes in a *fenced block* with the language after the opening fence, which gives it colours:

````markdown
```python
def total(self) -> int:
    return sum(die.value or 0 for die in self.dice)
```
````

Show the part that matters, not whole files; link to the file for the rest.

### Tables

```markdown
| Function             | Cyclomatic before | Cyclomatic after |
|----------------------|------------------:|-----------------:|
| `play_round`         |                14 |                4 |
| `score`              |                11 |                3 |
```

which shows as:

| Function             | Cyclomatic before | Cyclomatic after |
|----------------------|------------------:|-----------------:|
| `play_round`         |                14 |                4 |
| `score`              |                11 |                3 |

The colon in `--:` aligns a column to the right, which suits numbers. The columns need not line up in the file,
but it makes the table easier to edit.

### Images

Save the image in `img/` and refer to it with a path relative to `report.md`:

```markdown
![Coverage before the refactoring: the game loop is never run by a test](img/coverage-before.png)
```

The text in the brackets is shown if the image cannot be, and is read aloud by screen readers: describe what the
image shows. Screenshots of a coverage report (`htmlcov/index.html`) or of the game are good images. Keep them
small, cropped to what matters, and prefer a table to a screenshot of numbers: a table can be read, searched and
copied.

### Diagrams with Mermaid

GitLab, GitHub and VS Code (with the extension *Markdown Preview Mermaid Support*) draw diagrams from text written
in a `mermaid` block. A diagram in text is easy to change and its history is in Git, like the code. A flowchart of
how you worked:

````markdown
```mermaid
flowchart LR
  A[Read the code] --> B[Characterisation tests]
  B --> C[Refactor in small steps]
  C --> D{Tests green?}
  D -- yes --> E[Commit, measure]
  D -- no --> C
  E --> C
```
````

```mermaid
flowchart LR
  A[Read the code] --> B[Characterisation tests]
  B --> C[Refactor in small steps]
  C --> D{Tests green?}
  D -- yes --> E[Commit, measure]
  D -- no --> C
  E --> C
```

A class diagram shows the structure of the code, for example after the refactoring:

````markdown
```mermaid
classDiagram
  Game --> Hand
  Game --> ScoreCard
  Hand --> Die
  class Hand {
    +roll()
    +total() int
  }
```
````

```mermaid
classDiagram
  Game --> Hand
  Game --> ScoreCard
  Hand --> Die
  class Hand {
    +roll()
    +total() int
  }
```

A before-and-after pair of class diagrams often says more about a refactoring than a page of text.

### Comments

Text between `<!--` and `-->` is not shown. The template uses comments for its instructions; delete them as you
replace them with your own text.

## Before you hand in

- [ ] Every part has content, under the template's headings, and the comments are gone.
- [ ] Your name and a working link to the video are at the top.
- [ ] Every number in Results can be repeated: the command and the version of the code are given.
- [ ] Every source referred to is in References, and the other way round.
- [ ] The report looks right on GitLab or GitHub: tables, code, images and diagrams.
- [ ] Everything is committed and pushed, and the repo can be read through the link you hand in.

## Read more

- The Markdown guide, basic syntax: https://www.markdownguide.org/basic-syntax/
- GitLab Flavored Markdown: https://docs.gitlab.com/user/markdown/
- GitHub, writing on GitHub: https://docs.github.com/en/get-started/writing-on-github
- Mermaid, the diagram types: https://mermaid.js.org/intro/
- Mermaid Live Editor, to try a diagram: https://mermaid.live/
- OBS Studio, screen recording: https://obsproject.com/
