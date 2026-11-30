import re

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('et_pb_group_1')
print(text[idx:idx+800])
