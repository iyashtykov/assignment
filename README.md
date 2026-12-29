# Make Assessments Great Again

A joke version of the [assessment examples](https://github.com/iyashtykov/assignment). It lives only in the `trump-style` branch: **do not merge it into `master`**.

This is a parody. All lines are made up, they are not real quotes. The trivia facts are real.

## Setup

1. Download the branch as a zip: `git archive --format=zip -o trump-style.zip trump-style`.
2. In a course: Add Assignment -> Import -> Source "Zip File". The Git source has no branch field and is for the default branch, `master`.
3. Choose the **Super Stack** stack. The code tests need `python`, `pycodestyle` and a JDK.
4. Publish. The LLM page needs LLM enabled for the organization.

## Pages

| Page | Assessments | Check It as is |
|---|---|---|
| Welcome | none | |
| Tremendous output | 2 standard code tests | pass, partial (40%) |
| The art of the code | 3 custom scripts, Python unit tests, pycodestyle, JUnit | pass, 50%, 50%, 75%, pass, pass |
| Very smart questions | 2 multiple choice | |
| Fill the blanks | 2 fill in the blanks, eFib | |
| Speeches and the boardroom | free text autograde, free text, gradebook | |
| Artificial genius | LLM free text, LLM free text autograde, LLM rubric autograde | the rubric passes |
| We will build it | 2 Parsons puzzles | |
| Name your price | SPLICE, the page is served from `master` | |

The instructions say how to get a pass, partial or fail. For the LLM assessments this is in the rationale, shown after the answer.

## Reactions

`code_tests/reactions.py` has the lines for 100, 1-99 and 0 points. The approval rating, the gold plaque, the speech and the autograde script use it. Add your own, the best ones.

The autograde script is `.guides/secure/final_verdict.py`: it keeps the grade earned in the assessments and adds a final speech. Set it in the assignment settings (Script Grading), or try it in Education -> Test Autograde Script.
