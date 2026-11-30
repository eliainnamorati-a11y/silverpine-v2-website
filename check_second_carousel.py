import re

with open('index-live.html.tmp', 'r') as f:
    text = f.read()

idx = text.find('et_pb_group_carousel_1')
if idx != -1:
    carousel = text[idx:idx+4000]
    matches = re.findall(r'<div class="(et_pb_group_\d+ et_pb_group et_pb_module et_flex_group et_pb_css_mix_blend_mode_passthrough)">', carousel)
    for m in matches:
        print(m)
