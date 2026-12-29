#!/usr/bin/env python
import os
import re
import sys

sys.path.append('/usr/share/codio/assessments')
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_tests'))
from lib.grade import send_partial_v2, FORMAT_V2_MD
from reactions import react

text = os.environ.get('CODIO_FREE_TEXT_ANSWER', '')

# Each rule gives 25 points
RULES = [
    ('a big word: great, huge, best, tremendous', re.search(r'\b(great|huge|yuge|best|tremendous)\b', text, re.I)),
    ('a word in CAPITALS, 4 letters or more', re.search(r'\b[A-Z]{4,}\b', text)),
    ('the words "believe me"', re.search(r'\bbelieve me\b', text, re.I)),
    ('an exclamation mark', '!' in text),
]


def main():
    grade = sum(25 for _, found in RULES if found)
    lines = ['- %s: %s' % ('YES' if found else '**MISSING**', name) for name, found in RULES]
    feedback = '## Speech score: %d\n\n**%s**\n\n%s' % (grade, react(grade), '\n'.join(lines))
    res = send_partial_v2(grade, feedback, FORMAT_V2_MD)
    exit(0 if res else 1)


main()
