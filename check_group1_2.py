import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

matches = re.finditer(r'class="et_pb_group_1[^>]*', text)
for match in matches:
    idx = match.start()
    print("-----")
    print(text[idx:idx+800])
