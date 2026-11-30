import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

div_open = len(re.findall(r'<div\b[^>]*>', text))
div_close = len(re.findall(r'</div>', text))

print(f"Open divs: {div_open}")
print(f"Close divs: {div_close}")
