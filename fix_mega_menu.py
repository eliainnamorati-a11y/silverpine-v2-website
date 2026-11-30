import re

with open('index-live.html.tmp', 'r') as f:
    live_html = f.read()

# Extract header
header_match = re.search(r'<header.*?</header>', live_html, re.DOTALL)
header_html = header_match.group(0)

# Fix paths in header_html
header_html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:png|jpg|jpeg|webp|svg))', r'assets/images/\1', header_html)
header_html = re.sub(r'https://silverpine\.ch/([a-zA-Z0-9-]+)/', r'\1.html', header_html)
header_html = re.sub(r'href="https://silverpine\.ch/"', r'href="index.html"', header_html)

# Now carefully remove the Clos de Tannay column
# Clos de Tannay is inside `et_pb_row_5_tb_header`
# Let's just find that specific row and remove it safely.
# Wait! In the live site, what is the exact string?
row5_start = header_html.find('<div class="et_pb_row_5_tb_header')
row6_start = header_html.find('<div class="et_pb_row_6_tb_header')

if row5_start != -1 and row6_start != -1:
    # Delete everything from row5_start to row6_start
    header_html = header_html[:row5_start] + header_html[row6_start:]

import os
for file in os.listdir('/Users/eliainnamorati/Desktop/silverpine website'):
    if file.endswith('.html') and file not in ['contact-us.html.tmp', 'index-live.html.tmp', 'original_section.html.tmp']:
        filepath = os.path.join('/Users/eliainnamorati/Desktop/silverpine website', file)
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Replace header
        content = re.sub(r'<header.*?</header>', header_html, content, flags=re.DOTALL)
        
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed header in {filepath}")
