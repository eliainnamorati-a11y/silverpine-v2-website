with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('et_pb_group_carousel_1')
if idx != -1:
    carousel = text[idx:idx+2000]
    import re
    print(re.findall(r'src="[^"]+"', carousel))
