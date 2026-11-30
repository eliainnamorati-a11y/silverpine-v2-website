import re

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

# Find the hero carousel slides
matches = re.findall(r'<div class="(et_pb_group_\d+ et_pb_group et_pb_module et_flex_group et_pb_css_mix_blend_mode_passthrough)">', text)
for i, match in enumerate(matches):
    print(f"Slide {i}: {match}")
