with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('et_pb_group_carousel_0')
if idx != -1:
    carousel = text[idx:idx+4000]
    import re
    matches = re.findall(r'<div class="(et_pb_group_\d+[^"]*)">', carousel)
    for m in matches:
        print(m)
