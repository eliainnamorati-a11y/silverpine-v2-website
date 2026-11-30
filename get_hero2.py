with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('Building quality')
print(text[idx-2500:idx+500])
