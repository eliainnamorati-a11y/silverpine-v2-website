with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

import re
for match in re.finditer(r'.{0,50}Our family-owned company.{0,50}', text, re.DOTALL):
    print("MATCH:", match.group(0))
