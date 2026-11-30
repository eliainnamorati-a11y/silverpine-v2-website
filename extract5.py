with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

import re
matches = list(re.finditer(r'.{0,100}Our family-owned company.{0,100}', text, re.DOTALL))
for i, match in enumerate(matches):
    print(f"MATCH {i}: {match.group(0)}")
