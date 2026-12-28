#!/usr/bin/env python

import sys
# import grade submit function
sys.path.append('/usr/share/codio/assessments')
from lib.grade import send_partial_v2, FORMAT_V2_TXT

# 100 = pass, 1-99 = partial, 0 = fail
GRADE = 50

with open('/home/codio/workspace/code_tests/read.txt') as f:
    feedback = f.read() + '\npoints = ' + str(GRADE)

res = send_partial_v2(GRADE, feedback, FORMAT_V2_TXT)
# a non-zero exit code always gives 0 points
exit(1)
