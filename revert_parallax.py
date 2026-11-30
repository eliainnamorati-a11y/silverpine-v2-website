import re

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

with open('original_section.html.tmp', 'r', encoding='utf-8') as f:
    original_html = f.read()

# Replace https://silverpine.ch/wp-content/uploads/2026/xx/filename.ext with assets/images/filename.ext
original_html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:png|jpg|jpeg|webp|svg))', r'assets/images/\1', original_html)

parallax_match = re.search(r'<div id="custom-parallax-section".*?</p>\s*</div>\s*</div>\s*</div>', html, re.DOTALL)

if parallax_match:
    # We replace the parallax block with original_html
    html = html.replace(parallax_match.group(0), original_html)
    with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("Reverted Parallax")
else:
    print("Parallax section not found")
