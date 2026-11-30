import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

matches = re.finditer(r'\.et_pb_group_carousel_0 \.et_pb_group_1', text)
for match in matches:
    idx = match.start()
    print(text[idx:idx+300])
