with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('.et_pb_text_2')
while idx != -1:
    print("MATCH: " + text[max(0, idx-100):idx+200])
    idx = text.find('.et_pb_text_2', idx + 1)
