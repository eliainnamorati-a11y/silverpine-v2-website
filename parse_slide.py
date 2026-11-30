with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx_start = text.find('<div class="et_pb_group_carousel_slide"><div class="et_pb_group_1')
if idx_start != -1:
    idx_next_slide = text.find('<div class="et_pb_group_carousel_slide"><div class="et_pb_group_3')
    slide1_html = text[idx_start:idx_next_slide]
    print(slide1_html)
