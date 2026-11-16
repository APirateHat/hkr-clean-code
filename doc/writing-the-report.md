# Writing the report for Assignment 3

The report in Assignment 3 is a short *technical report*: it tells a reader what you did to a piece of code, what
you measured, and what you make of it. This article explains what each part should contain, how to write it, and
the criteria each part is graded against. What you hand in and how is in the assignment in Canvas.

## Get started

The template is [`doc/report-template.md`](report-template.md). You copy it to the root of your repo in
[03 Markdown](../exercise/03-markdown.md), and write in the copy:

```bash
cp doc/report-template.md report.md
git add report.md
git commit -m "Report: start from the template"
```

Never write in `doc/report-template.md` itself: it belongs to the template and may be updated. Put the images of
your report in a directory `img/` in the root. Write the report as you go, not at the end: a few notes in each part
after each working session are worth far more than your memory of them two weeks later.

## How the report is graded

The grade is U, 3, 4 or 5. Five parts of the report, and the video, each have criteria for 3, 4 and 5, given
under each part below. The criteria for 4 come in addition to those for 3, and those for 5 in addition to those
for 4. Where a part has no criterion for 4 or 5, meeting the one for 3 is enough for every grade.

**Your grade is the highest level that every part reaches.** One part at 3 makes the grade 3, however good the
others are, so a report that is even across the parts pays off.

The graded parts are *2 The code before*, *3 How I worked*, *4 Results*, *5 Clean code and programming principles*,
*6 Discussion* and the video. In addition, for any grade:

- Every part of the template has content, and the comments are gone.
- The text refers to at least four sources, and every one of them is in *8 References*.
- The code you refactored passes `uv run poe check`.
- The work is your own, as the assignment in Canvas describes.

The grade is U if one of these is missing, or if a part does not meet its criterion for 3. You then get feedback
and can hand in again at a re-examination.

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

### Name, email, program and video

At the top, where the reader looks first. Make sure the video link works for someone who is not logged in.

### 1 Introduction (half a page)

What the report is about: the code you worked with, the question you look into, and how the report is organised.
The question can be as simple as "how much more sustainable did the code become, and how well do the metrics show
it?". End with one or two sentences on what the reader will find, so they know where the report is going.

### 2 The code before (1 page)

The starting point: Assignment 2's code base and the code for your own refactoring. What does it do, and what made
it hard to read, test and change? Show a short excerpt of each problem, not whole files. The figures belong in
Results; here you describe what you saw when you read the code.

| Grade | Criterion |
|---|---|
| 3 | Both code bases are described, with what made them hard to read, test and change, and short excerpts. |
| 4 | The problems are named with the course's concepts, the code smells (*long function*, *duplicated code*, *mixed responsibilities*, *magic numbers*), each with an excerpt. |
| 5 | As for 4. |

### 3 How I worked (1–2 pages)

How you got from before to after:

- How you put the code under test: which characterisation tests, what was hard to test, and the seams you opened.
- The refactorings, in the order you made them, with their names where they have one (*extract function*, *replace
  magic number with constant*, *introduce parameter*). Show one or two of them as before-and-after excerpts.
- The tools: which commands you ran, and the settings if you changed any.
- How the commit history shows the work. Link to a few commits rather than retelling all of them.

The test of this part: could another student repeat your steps from it?

| Grade | Criterion |
|---|---|
| 3 | The tests and the refactorings are described in the order you made them, so that another student could repeat them. The commit history shows small steps with the tests green, and the code is clearly easier to read and change than before. |
| 4 | Each refactoring is motivated by the problem it solves, a named code smell, and the text shows how the tests made the change safe. |
| 5 | The text shows deliberate trade-offs: what you chose not to change, or to solve differently, and why. |

### 4 Results (1–2 pages)

The measurements, before and after, in tables. Typical measures: cyclomatic and cognitive complexity of the worst
functions, maintainability index per file, linter warnings, test coverage, number of lines, number of tests. Say
how you measured (the command, the version of the code: a commit or a tag), so that someone else can repeat it.

Describe what the numbers show ("the most complex function went from 14 to 4"), but save the interpretation for the
Discussion. A table with a short paragraph of text is easier to read than either alone.

| Grade | Criterion |
|---|---|
| 3 | The measurements before and after, of both code bases, are in tables, with the commands and the versions of the code that repeat them. |
| 4 | The text explains what each measure captures, and points out the changes that matter most. |
| 5 | As for 4. |

### 5 Clean code and programming principles (1–2 pages)

What makes code clean and sustainable, in your own words, and how it shows in your code. Start from the lectures
*Good and clean code* and *Software development philosophies and principles*: what "clean code" means, and the
principles programmers use to argue for one solution over another, such as DRY, KISS, YAGNI, separation of concerns
and the Zen of Python. Choose the principles that matter in your code, and refer to the sources.

The strongest examples are your own: a piece of code that broke a principle and how your refactoring fixed it, or a
place where following one principle meant giving up another, such as removing duplication (DRY) at the cost of a
harder-to-read abstraction (KISS).

| Grade | Criterion |
|---|---|
| 3 | Clean code, and at least three principles from the lectures, are described in your own words, with references. |
| 4 | Each principle is connected to a concrete example in your own code or in the group's code from Assignment 2. |
| 5 | The text discusses where the principles pull in different directions in your code, how you chose between them, and sets your choice against the literature. |

### 6 Discussion (1–2 pages)

The heart of the report. What do your results say about sustainable code, and what do they not say? Questions to
start from:

- Did the code become easier to read, test and change, in your own experience? Do the numbers agree?
- Which measures told you something useful, and which were misleading or easy to game?
- What did the tests make possible, and where did they get in the way?
- What does the literature (the lectures' sources, books, articles) say, and does your experience match it?

Weigh the three against each other: your measurements, your experience and the literature. Disagreements between
them are the most interesting things to write about.

| Grade | Criterion |
|---|---|
| 3 | The text discusses what the results mean for sustainable code, with support from the literature. |
| 4 | The discussion builds on your own results: what the measurements show and where they fall short, with examples from your code. |
| 5 | The discussion weighs your measurements, your experience and the literature against each other, and reaches conclusions of its own, including where they disagree. |

### 7 Conclusions (half a page)

Short answers to the question in the Introduction, and what you would do differently next time. No new material
here: everything you conclude should be backed by what you wrote earlier in the report.

### 8 References

The sources you refer to in the text, in one consistent style. A simple author-year style works well:

```markdown
Refactoring is "a change made to the internal structure of software to make it easier to understand and cheaper
to modify without changing its observable behavior" (Fowler, 2018, ch. 2).

## 8 References

- Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.). Addison-Wesley.
- Campbell, G. A. (2017). *Cognitive Complexity*. SonarSource.
  https://www.sonarsource.com/docs/CognitiveComplexity.pdf
```

Each source in the list is referred to in the text, and each reference in the text is in the list. A web page needs
its author or organisation, title, year and address. Tool documentation counts as a source when you use what it
says.

### 9 Today I learned (a few lines)

What you take with you from the course, in your own words: an insight, a habit you will keep, something that
surprised you. This part is personal and short.

## The video

The video is the oral part: 5–7 minutes where you show your code before and after and present your main
conclusions. Record your screen and your voice, with your face if you like (OBS Studio is free, and so is the
screen recording built into Windows and macOS). Show code and numbers rather than slides full of text, and keep to
the time. Upload it where the teacher can watch it through the link, for example YouTube as *unlisted*.

| Grade | Criterion |
|---|---|
| 3 | The video is 5–7 minutes, shows your code before and after, and presents your main conclusions. |
| 4 | As for 3. |
| 5 | As for 3. |

## Markdown

The report is a Markdown file, which GitLab and GitHub show as a formatted page. Everything you need for it, from
headings and code to tables, images and Mermaid diagrams, is in [Markdown: what you need](markdown.md), and you
practise it in [03 Markdown](../exercise/03-markdown.md). Check the report on your remote as well as in the editor,
since that is where the teacher reads it.

## Before you hand in

- [ ] Every part has content, under the template's headings, and the comments are gone.
- [ ] Your name, email, program and a working link to the video are at the top.
- [ ] Go through the criteria under each part: which level does each part reach?
- [ ] Every number in Results can be repeated: the command and the version of the code are given.
- [ ] At least four sources are referred to, and every one of them is in References, and the other way round.
- [ ] The report looks right on GitLab or GitHub: tables, code, images and diagrams.
- [ ] Everything is committed and pushed, and the repo can be read through the link you hand in.

## Read more

- [Markdown: what you need](markdown.md), with links to the Markdown and Mermaid documentation.
- OBS Studio, screen recording: https://obsproject.com/
