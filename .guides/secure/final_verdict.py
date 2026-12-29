#!/usr/bin/env python
"""Autograde script: keeps the grade earned in the assessments, adds a speech."""
import json
import os
import sys

sys.path.append('/usr/share/codio/assessments')
sys.path.append('/home/codio/workspace/code_tests')
from lib.grade import send_grade_v2, FORMAT_V2_MD
from reactions import react


def main():
    stats = json.loads(os.environ['CODIO_AUTOGRADE_ENV'])['assessments']['stats']
    total = stats.get('totalPoints') or 0
    grade = int(round(100.0 * (stats.get('points') or 0) / total)) if total else 0
    feedback = '## THE FINAL VERDICT: %d%%\n\n**%s**\n\nThank you for your attention to this assignment!' % (grade, react(grade))
    res = send_grade_v2(grade, feedback, FORMAT_V2_MD)
    exit(0 if res else 1)


main()
