with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

import re
matches = re.finditer(r'\.et_pb_group_2\{', text)
for match in matches:
    idx = match.start()
    print("------------------")
    print(text[idx-50:idx+200])
