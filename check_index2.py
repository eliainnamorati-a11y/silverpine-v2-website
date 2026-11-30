import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    html = f.read()

idx = html.find('Shaping exceptional living')
print(html[idx+500:idx+2000])
