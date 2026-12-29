#!/usr/bin/env python

import sys
# import grade submit function
sys.path.append('/usr/share/codio/assessments')
from lib.grade import send_partial_v2, FORMAT_V2_HTML
from reactions import react

# 100 = pass, 1-99 = partial, 0 = fail
GRADE = 50

feedback = """
<div style="background: #d4af37; color: #1a1a1a; border: 6px double #7a5c00; padding: 16px; text-align: center">
  <h2 style="color: #1a1a1a">THE %d%% PLAQUE</h2>
  <p>%s</p>
  <small>Solid gold. Well, solid HTML.</small>
</div>
""" % (GRADE, react(GRADE))

res = send_partial_v2(GRADE, feedback, FORMAT_V2_HTML)
exit(0 if res else 1)
