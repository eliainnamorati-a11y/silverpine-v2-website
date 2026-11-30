with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('Building quality')
if idx != -1:
    print(text[idx-500:idx+1500])
