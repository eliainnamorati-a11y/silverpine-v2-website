import re

with open('index-live.html.tmp', 'r', encoding='utf-8') as f:
    html = f.read()

text8_match = re.search(r'<div class="et_pb_text_8[^>]*>.*?Our family-owned company.*?</div></div>', html, re.DOTALL)
row2_match = re.search(r'<div class="et_pb_row_2 et_pb_row et_flex_row">.*?</div></div></div></div></div></div></div>', html, re.DOTALL)

if text8_match and row2_match:
    with open('original_section.html.tmp', 'w', encoding='utf-8') as f:
        f.write(text8_match.group(0) + row2_match.group(0))
    print("Extracted!")
else:
    print("Not found")
