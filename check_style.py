with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('et-core-unified-tb-97-tb-15-24-cached-inline-styles')
if idx != -1:
    print(text[idx-50:idx+200])
