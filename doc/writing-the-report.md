# Writing the report for Assignment 3

The report in Assignment 3 is *your view on clean code*: what you think makes code clean and sustainable, and why,
backed by what you did in the course. It is an argument, written in the first person, that rests on evidence only
you have: your commits, your tests, your numbers, your mistakes, and your group's work in Assignment 2. This article
explains what each part should contain, how to write it, and how it is graded. What you hand in and how is in the
assignment in Canvas.

## Get started

The template is [`doc/report-template.md`](report-template.md). You copy it to the root of your repo in
[03 Markdown](../exercise/03-markdown.md), and write in the copy:

```bash
cp doc/report-template.md report.md
```

Never write in `doc/report-template.md` itself: it belongs to the template and may be updated. Put the images of
your report in a directory `img/` in the root.

**Write the report as you go.** Most exercises end with a step *Your findings on ...*, that tells you which chapter
to add a few lines to. Bullets are fine while you work; you rewrite them into prose at the end. A few notes after
each exercise are worth far more than your memory of them weeks later, and a report that has grown in the history of
`report.md` over the weeks shows that the work is your own.

| Exercise | Chapter |
|---|---|
| 03 Markdown | 1 What I think clean code is, version 1, and 2 The project and its tools |
| 04 Unit tests | 3 Unit tests |
| 05 TDD | 4 TDD |
| 06 Hard-to-test code | 5 Code that is hard to test |
| 07 Refactoring | 6 Clean code |
| 08 Measure | 7 Metrics |
| 09 Assignment 3 | 9 My own refactoring |
| Assignment 2 | 8 Teamwork in Assignment 2, and evidence for every concept chapter |

## Evidence

Every claim about your own work needs evidence that only you have, and that the reader can check:

- **A commit**, linked, with its short SHA: "the red test came first ([`3f2a9c1`](https://...))".
- **A line of code**, as a short excerpt or a link to the line on GitLab or GitHub.
- **A number you measured**, with the command and the version of the code (a commit or a tag).
- **A mistake you made**, and how you found it: a test that went red, a bug the coverage did not show.
- **Something your group discussed or decided**, with the merge request or the commit where it shows.

A general definition without an example of your own does not count. "Small functions are easier to test" is a
claim anyone can write; "`score_upper` went from 40 lines to 6, and its tests from none to twelve ([`a81c0d4`](...))"
is evidence. When you link to your group's repo from Assignment 2, make sure the teacher can read it.

## How the report is graded

The grade is U, 3, 4 or 5.

| Grade | Criteria |
|---|---|
| 3 | Every chapter has content, and the comments are gone. Each concept chapter (2 to 7) has at least one piece of evidence from your own work, an open question, and a position of your own on it. Version 1 and version 2 are there, the teamwork is described with evidence from the history, and your own refactoring is done and described. The text refers to at least one source from the course and one from outside it, and every source is in *12 References*. The code passes `uv run poe check`. |
| 4 | As for 3, plus one optional part. The chapters hang together: the text shows how one concept made another possible, for example how a seam you opened in *5 Code that is hard to test* made the unit tests possible, how those tests made the refactoring safe, and how the metrics did, or did not, show it. In *9 My own refactoring*, each step has its reason: the smell it removes, and what the tests showed. |
| 5 | As for 4, plus one more optional part, or one done in depth. The text is well written, and takes a position where your experience and the literature disagree. In *5 Code that is hard to test*, it weighs what the characterisation tests cost (they are brittle and tied to the output) against the unit tests, from your own evidence and a source. In *9 My own refactoring*, it weighs the numbers before and after against your own reading of the code: what got better, what only the numbers say, and what you would do next. |

The grade is U if something required for 3 is missing, or the work is not your own as the assignment in Canvas
describes. You then get feedback and can hand in again at a re-examination.

Grade 3 is within reach for everyone who does the exercises and writes the *Your findings* steps as they go: most of
the material is then already there.

## Who you write for

Write for a fellow student who knows Python and has taken a programming course, but has not seen your code or this
course. They should be able to follow what you did, check your evidence and judge your positions without asking you.
Explain the terms the course introduced (characterisation test, cyclomatic complexity, seam) the first time you use
them, show code rather than describe it, and give numbers rather than adjectives.

Write "I", since it is your view. Avoid filler such as "in today's society, code is everywhere", and avoid general
praise of good practice: the reader wants to know what *you* saw and what *you* think.

## The parts, one by one

The headings are fixed and numbered. The whole report is often 5 to 10 pages when printed, figures and tables included.

### The title, and name, email, program, group and video

At the top, where the reader looks first. Give the report a title of your own after the colon: a few words that say
what your view is, such as *Tests first, names second*. Make sure the links work for someone who is not logged in.

### 1 What I think clean code is, version 1 (one to three paragraphs)

Written at the end of exercise 03, before the course has said much about clean code, and committed then. The
text replaces the comment under the heading. You do not change it afterwards: there is no right answer, and its
point is to show where you started. The commit shows when it was written.

### 2 to 7: the concept chapters (about half a page to a page each)

*2 The project and its tools*, *3 Unit tests*, *4 TDD*, *5 Code that is hard to test*, *6 Clean code* and *7 Metrics*
have the same three parts:

- **What I did.** What you did with the concept, in the exercises and in Assignment 2, with evidence. Choose the one
  or two examples that say the most, rather than all of them.
- **An open question.** A question about the concept that the textbook does not settle, and that your work gave you
  reason to think about. Choose one of the questions below, or ask your own.
- **What I think now.** Your position on the question, argued from your evidence, with a source from the course (a
  lecture, a slide deck, an article in `doc/`) and preferably one from outside it.

Questions to start from:

| Chapter | Open questions |
|---|---|
| 2 The project and its tools | Which tool would you keep in your next project, and which would you swap for one of the alternatives we did not choose? Did a tool ever stop you from doing something you should have done, or let you get away with something you should not? |
| 3 Unit tests | How did you choose what to test, and which case did you find only when a test failed? What does 100 % coverage tell you, and what does it not? |
| 4 TDD | Was your red commit real test-first, or did you know the code already? When did writing the test first slow you down, and would you work that way in a hackathon? |
| 5 Code that is hard to test | Which tests found the bugs: the tests through the user interface, or the unit tests? Which characterisation tests would you keep once the unit tests exist, and which had to change in the refactoring? When is `monkeypatch` the right tool, and when is it a sign that the code should change? |
| 6 Clean code | Show a place where you broke a rule on purpose, and defend it. Would a new member of your group read your code after the refactoring faster than before? |
| 7 Metrics | Which number improved without the code getting better? Which metric would you drop, and which would you keep in a real project? |

### 8 Teamwork in Assignment 2 (about a page)

Your own observations of your work and your group's work in Assignment 2. Not a log of who did what, but what you
saw:

- **Your part,** and how the group split the work and worked in one repo: the branches, the merge requests and the
  reviews.
- **What was hard or a challenge,** in the code or between you: a merge conflict, a test that would not go green, a
  decision you disagreed on, a part that took longer than planned. What you did about it.
- **A part of your own work you are pleased with,** and why: a test, a seam, a review comment, a fix.
- **What you would do differently** in the next group project.

Write it from your diary, and back it with the history of the group's repo, with links to commits and merge
requests:

```bash
git shortlog -sn --no-merges
git log --oneline --graph
```

### 9 My own refactoring (half a page or more)

A small refactoring of your own, in this repo: a piece of code you put under test and made cleaner, for example a
part of the quiz from [09 Assignment 3](../exercise/09-assignment-3.md), one function or one path through the game.
Not large, but complete:

- The code before, and what made it hard to read, test or change, named with the code smells from 07.
- The tests you put around it first, and how you checked that they test something.
- The refactorings, in small steps with the tests green, named, a commit each.
- The code after, and the numbers before and after, measured as in 08, with the tags.

Link the commits and the tags. The chapter can be evidence in *5 Code that is hard to test*, *6 Clean code* and *7
Metrics* too: point to it from there rather than telling it twice.

### 10 Optional parts (for grade 4 and 5)

Each optional part is a piece of work of its own, with evidence, and a few paragraphs on what it showed you. Choose
from:

- **A larger refactoring**: the code in [09 Assignment 3](../exercise/09-assignment-3.md), all the way, measured
  before and after.
- **Try an alternative**: a tool we did not choose, against ours, on the same code: `unittest` against pytest, make
  against poe, pip and venv against uv, pylint against ruff.
- **A TDD kata**: a small problem solved test first, where the history shows red, green, refactor.
- **Your own code from another course**: the course's tools on it, and what they show.

If you do none, keep the heading and write "None." under it.

### 11 What I think clean code is, version 2 (half a page to a page)

Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point
to the chapters, and the evidence, that changed your mind. If nothing changed, say why your first view held up.

### 12 References

The sources you refer to in the text, in one consistent style. A simple author-year style works well:

```markdown
Refactoring is "a change made to the internal structure of software to make it easier to understand and cheaper
to modify without changing its observable behavior" (Fowler, 2018, ch. 2).

## 12 References

- Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.). Addison-Wesley.
- Campbell, G. A. (2017). *Cognitive Complexity*. SonarSource.
  https://www.sonarsource.com/docs/CognitiveComplexity.pdf
```

Each source in the list is referred to in the text, and each reference in the text is in the list. A web page needs
its author or organisation, title, year and address. The course's lectures, slide decks and articles in `doc/`
count as sources, and so does tool documentation when you use what it says.

## The video

The video is the oral part, 5 to 7 minutes. Follow this structure, so the teacher knows what each part is meant to
show:

| Part | Time | What you show |
|---|---|---|
| 1. Introduction | 0.5 min | Who you are, and the grade you aim for with your work. |
| 2. The requirements for grade 3 | 3-4 min | Start from your report: your view on clean code, your own refactoring, the code before and after, and the evidence behind it. Show code, tests and history on the screen. |
| 3. The requirements for grade 4 | 1 min | What you did for grade 4: the optional part, and how the chapters hang together. Show it in the report, and talk about the code. |
| 4. The requirements for grade 5 | 1 min | What you did for grade 5: the second optional part or the one done in depth, and the position you take. |
| 5. Summary | 0.5 min | Sum up: your main conclusions, and what you take with you. |

If you aim for grade 3, leave out parts 3 and 4; for grade 4, leave out part 4.

Record your screen and your voice, with your face if you like (OBS Studio is free, and so is the screen recording
built into Windows and macOS). Show code and history rather than slides full of text, and keep to the time. Upload it
where the teacher can watch it through the link, for example YouTube as *unlisted*.

## Markdown

The report is a Markdown file, which GitLab and GitHub show as a formatted page. Everything you need for it, from
headings and code to tables, images, captions, links to commits and references, is in
[Markdown: what you need](markdown.md), and you practise it in [03 Markdown](../exercise/03-markdown.md). Check the
report on your remote as well as in the editor, since that is where the teacher reads it.

## Before you hand in

- [ ] Every chapter has content, under the template's headings, and the comments are gone.
- [ ] Version 1 is as you committed it in exercise 03.
- [ ] Each concept chapter has evidence from your own work, an open question and your position on it.
- [ ] The links to commits, lines and your group's repo work for someone who is not logged in.
- [ ] Your own refactoring is committed, the tags `a3-before` and `a3-after` are pushed, and `uv run poe check`
      passes.
- [ ] Sources from the course and from outside it are referred to, and every one of them is in References, and the
      other way round.
- [ ] Your name, email, program, group and a link to the video are at the top, and the video plays for
      someone who is not logged in.
- [ ] The report looks right on GitLab or GitHub: tables, code, images and diagrams.
- [ ] Everything is committed and pushed, and the repo can be read through the link you hand in.

## Read more

- [Markdown: what you need](markdown.md), with links to the Markdown and Mermaid documentation.
- [Git: the commands we use, and working in a group](git.md), for the history you use as evidence.
- OBS Studio, screen recording: https://obsproject.com/
