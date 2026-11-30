with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

import re
match = re.search(r'.{0,300}experiences across Switzerland.{0,500}', text, re.DOTALL)
if match:
    print(match.group(0))
