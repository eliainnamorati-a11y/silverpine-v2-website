import re

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# We need to find `et_pb_text_8` and `et_pb_row_2`
text8_match = re.search(r'<div class="et_pb_text_8[^>]*>.*?Our family-owned company.*?</div></div>', html, re.DOTALL)
row2_match = re.search(r'<div class="et_pb_row_2 et_pb_row et_flex_row">.*?</div></div></div></div></div></div></div>', html, re.DOTALL) # The carousel row

if not text8_match or not row2_match:
    print("Could not find the elements!")
    exit(1)

# Extract the carousel HTML
carousel_html = row2_match.group(0)

# The new Parallax HTML
parallax_html = f"""
<div id="custom-parallax-section" style="position: relative; width: 100%; height: 250vh; margin-top: 50px;">
    <div id="custom-parallax-sticky" style="position: sticky; top: 0; width: 100%; height: 100vh; overflow: hidden; display: flex; align-items: center; justify-content: center; background-color: #fff;">
        
        <div id="custom-parallax-img" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; clip-path: inset(10% 10% 10% 10% round 20px); will-change: clip-path;">
            {carousel_html.replace('et_pb_row_2 ', 'et_pb_row_2_parallax ')}
        </div>
        
        <div id="parallax-overlay" style="position: absolute; top:0; left:0; width:100%; height:100%; background: rgba(0,0,0,0); z-index: 5; pointer-events: none; will-change: background;"></div>

        <div id="custom-parallax-txt" style="position: relative; z-index: 10; opacity: 0; transform: translateY(50px); text-align: center; max-width: 900px; padding: 20px; will-change: transform, opacity;">
            <p style="font-family: var(--et_global_body_font); font-size: clamp(24px, 3vw, 36px); line-height: 1.4; color: #fff; text-shadow: 0 4px 20px rgba(0,0,0,0.6);">
                Our family-owned company, based in Nidwalden, brings a personal approach to real estate development, guided by innovation, precision, and an understanding of lifestyle.
            </p>
        </div>

    </div>
</div>
"""

# Remove text8 from html
html = html.replace(text8_match.group(0), '')
# Replace row2 with parallax_html
html = html.replace(row2_match.group(0), parallax_html)

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Successfully injected parallax HTML")

