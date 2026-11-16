# Writing the report for Assignment 3

The report in Assignment 3 is a short *technical report*: it tells a reader what you did to a piece of code, what
you measured, and what you make of it. This article explains what each part should contain and how to write it in
Markdown. The task itself and the grading criteria are in Canvas.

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

## Markdown

The report is a Markdown file, which GitLab and GitHub show as a formatted page. Everything you need for it, from
headings and code to tables, images and Mermaid diagrams, is in [Markdown: what you need](markdown.md), and you
practise it in [03 Markdown](../exercise/03-markdown.md). Check the report on your remote as well as in the editor,
since that is where the teacher reads it.

## Before you hand in

- [ ] Every part has content, under the template's headings, and the comments are gone.
- [ ] Your name and a working link to the video are at the top.
- [ ] Every number in Results can be repeated: the command and the version of the code are given.
- [ ] Every source referred to is in References, and the other way round.
- [ ] The report looks right on GitLab or GitHub: tables, code, images and diagrams.
- [ ] Everything is committed and pushed, and the repo can be read through the link you hand in.

## Read more

- [Markdown: what you need](markdown.md), with links to the Markdown and Mermaid documentation.
- OBS Studio, screen recording: https://obsproject.com/
