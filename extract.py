with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

import re
match = re.search(r'.{0,300}Shaping exceptional living.{0,300}', text, re.DOTALL)
if match:
    print(match.group(0))
else:
    print("Not found")
