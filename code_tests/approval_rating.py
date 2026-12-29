#!/usr/bin/env python

import sys
# import grade submit function
sys.path.append('/usr/share/codio/assessments')
from lib.grade import send_partial_v2, FORMAT_V2_MD
from reactions import react

# 100 = pass, 1-99 = partial, 0 = fail
GRADE = 50

feedback = "## Approval rating: %d%%\n\n**%s**\n\n*Source: many people, very smart people.*" % (GRADE, react(GRADE))

res = send_partial_v2(GRADE, feedback, FORMAT_V2_MD)
exit(0 if res else 1)
