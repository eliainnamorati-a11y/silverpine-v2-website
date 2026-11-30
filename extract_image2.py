import re

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('Shaping exceptional living')
if idx != -1:
    print(text[idx+1000:idx+2500])
