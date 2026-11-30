import re

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    html = f.read()

idx = html.find('et_pb_group_1')
print(html[idx:idx+1500])
