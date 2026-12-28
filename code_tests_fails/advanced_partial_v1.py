#!/usr/bin/env python

import sys
# import grade submit function
sys.path.append('/usr/share/codio/assessments')
from lib.grade import send_partial

# 100 = pass, 1-99 = partial, 0 = fail
GRADE = 50

print(GRADE)
res = send_partial(GRADE)
# a non-zero exit code always gives 0 points
exit(1)
