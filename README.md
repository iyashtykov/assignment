# Codio assessment examples

One Codio assignment with an example of every assessment type below. Most assessments say in their instructions how to get a **pass**, **partial** or **fail** result.

## Setup

1. In a course: Add Assignment → Import → Git URL `https://github.com/iyashtykov/assignment.git`.
2. Choose the **Super Stack** stack. The Import tab selects Empty Stack by default, and code tests fail on it.
3. Publish the assignment and open it as a student.

On your own stack, install what you need:

| Assessments | Required |
|---|---|
| Standard and custom code tests, free text autograde, python unit test | `python` command |
| python style | `pycodestyle` |
| jslint, jshint | Node.js, `jslint`, `jshint` |
| ruby rspec, ruby style | Ruby, `rspec`, `rubocop` |
| java junit, java style | JDK (`java`, `javac`), version 8 or newer |
| LLM pages | LLM enabled for the organization |
| SPLICE | internet access in the browser, nothing in the stack |

## Pages

| Page | Graded by | How to answer |
|---|---|---|
| Standard code tests | Codio, by output | Check It as is: the first 3 pass, the last one is partial |
| Advanced code tests | script or checker | Check It as is: pass, or partial if partial points are on |
| Multi choices, Fill in the blanks, eFibs | Codio | answers are in the instructions |
| Free texts, Gradebooks | teacher | any text; nothing to do for Gradebooks |
| Free text auto | script | type a number from 0 to 100, or `correct` |
| LLM free texts, LLM rubrics | LLM, some need teacher approval | see below |
| LLM free text autograde | LLM | see below |
| Parsons | Codio | solutions are in the instructions |
| SPLICE | external page | press a score button |

### LLM answers

The LLM reads the instructions, so the sample answers are here and in the rationale. Verdicts can differ between runs.

| Result | Free text answer | `rubrics/rubrics.py` |
|---|---|---|
| Pass | Python uses 4 spaces per indentation level (PEP 8). Indentation is required: it defines code blocks, and wrong indentation raises IndentationError. | as is |
| Partial | The default is 4 spaces. | delete the comment |
| Fail | Python uses tabs and indentation is optional. | replace the code with `x=1;print( "wrong" )` |

## Make all code tests fail

Before publishing, run `bash code_tests_to_fails.sh` in the terminal of the author's project (or Run menu → "change code tests to fails"). It replaces `code_tests` with failing versions, so "as is" in the instructions no longer applies. To undo, create the assignment again.

## Autograde scripts

Examples for the assignment setting that runs a script on completion. The grades are random, except for the `fail` scripts. To try one without publishing: Education → Test Autograde Script.

| Path | What it sends |
|---|---|
| `.guides/scripts` | grade only (v1) |
| `.guides/scripts_v2` | grade and feedback in txt, md or html |
| `.guides/scripts_v2/*_penalty.*` | the same and a penalty |
| `.guides/scripts_v2_credit` | the same and extra credit |
| `.guides/scripts_v2/grade_fail_example.py`, `.guides/scripts_v2_credit/grade_fail_example.py` | a grade above 100, to see the error |
| `.guides/scripts_v2/script_fail_example.py` | no grade, the script fails |
| `.guides/secure` | the same examples in the folder hidden from students |

## Other files

- `splice/index.html`: the page for "SPLICE score buttons", served by GitHub Pages at https://iyashtykov.github.io/assignment/splice/
- `codio_freeze_code_example_files`, `codio_solution_example_files`: examples of freeze code and solution comments for different languages
- `ignore` and the `.*ignore` files: check which files are left out on publish
