with open('index-live.html.tmp', 'r') as f:
    text = f.read()

idx5 = text.find('et_pb_row_5_tb_header')
idx6 = text.find('et_pb_row_6_tb_header')
if idx5 != -1 and idx6 != -1:
    print(text[idx5:idx5+200])
    print("...")
    print(text[idx6-200:idx6+200])
