with open('index-live.html.tmp', 'r') as f:
    text = f.read()

idx = text.find('<div id="et-main-area">')
if idx != -1:
    print(text[idx:idx+1500])
