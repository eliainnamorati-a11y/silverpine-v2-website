import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    html = f.read()

idx = html.find('Shaping exceptional living')
if idx != -1:
    print(html[idx:idx+500])
else:
    print("Not found")
