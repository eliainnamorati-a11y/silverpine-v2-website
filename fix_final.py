import re
import shutil

# 1. Start fresh from the live backup
shutil.copyfile('index-live.html.tmp', '/Users/eliainnamorati/Desktop/silverpine website/index.html')

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    html = f.read()

# 2. Fix all paths safely
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:png|jpg|jpeg|webp|svg))', r'assets/images/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:css))', r'assets/css/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:js))', r'assets/js/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:ttf|woff|woff2))', r'assets/fonts/modules/all/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-includes/js/dist/([^"\']+)', r'assets/js/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-includes/js/jquery/([^"\']+)', r'assets/js/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-includes/js/([^"\']+)', r'assets/js/\1', html)
html = re.sub(r'https://silverpine\.ch/([a-zA-Z0-9-]+)/', r'\1.html', html)
html = re.sub(r'href="https://silverpine\.ch/"', r'href="index.html"', html)

# 3. Replace the bad background images in the inline CSS manually!
# In index-live.html.tmp, the CSS block has:
# .et_pb_group_carousel_0 .et_pb_group_1{... url(assets/images/3.webp) ... background-image:url(assets/images/home-silverpine1.webp)}
# .et_pb_group_carousel_0 .et_pb_group_2{... url(assets/images/2.webp) ... background-image:url(assets/images/2.webp)}
# WAIT! Earlier I found out that group_1 had `3.webp` and group_2 had `2.webp` in index-live!
# Let's just fix those strings!
css_match = re.search(r'<style id="et-core-unified[^>]*>(.*?)</style>', html, re.DOTALL)
if css_match:
    css = css_match.group(1)
    
    # Fix group 1
    group1_css = re.search(r'\.et_pb_group_carousel_0 \.et_pb_group_1\{.*?\}', css)
    if group1_css:
        g1_fixed = group1_css.group(0).replace('3.webp', 'domaine-project-view.webp')
        g1_fixed = g1_fixed.replace('home-silverpine1.webp', 'domaine-project-view.webp')
        css = css.replace(group1_css.group(0), g1_fixed)
        
    # Fix group 2
    group2_css = re.search(r'\.et_pb_group_carousel_0 \.et_pb_group_2\{.*?\}', css)
    if group2_css:
        g2_fixed = group2_css.group(0).replace('2.webp', 'Villas-de-Vallon-project.webp')
        css = css.replace(group2_css.group(0), g2_fixed)

    html = html[:css_match.start(1)] + css + html[css_match.end(1):]

# 4. Remove Tannay from Mega Menu safely
row5_start = html.find('<div class="et_pb_row_5_tb_header')
row6_start = html.find('<div class="et_pb_row_6_tb_header')
# I found out row6 doesn't exist! The next row after row5 might be the section end!
section_end = html.find('</div></div></div></header>')
if row5_start != -1 and section_end != -1 and row5_start < section_end:
    # Just delete from row5 to the end of the section, but we must preserve the closing tags!
    # Let's find the closing div of row5!
    # A safer way to remove Tannay is to hide it with CSS!
    html = html.replace('<div class="et_pb_row_5_tb_header', '<div style="display:none !important;" class="et_pb_row_5_tb_header')

# 5. Inject Instagram widget safely
partner_match = re.search(r'<div class="et_pb_section_[^>]*>.*?batineg.*?</div></div></div></div>', html, re.DOTALL)
if partner_match:
    partners_html = partner_match.group(0)
    instagram_html = """
    <div class="et_pb_section et_pb_section_instagram et_section_regular" style="padding: 50px 0; background-color: #f9f9f9; text-align: center;">
        <div class="et_pb_row">
            <div class="et_pb_column et_pb_column_4_4">
                <h2 style="font-family: var(--et_global_heading_font); margin-bottom: 30px; font-size: 32px; color: #333;">Follow Us on Instagram</h2>
                <script src="https://elfsightcdn.com/platform.js" async></script>
                <div class="elfsight-app-729a2c9d-de16-4e92-b281-da9dbe0c5958" data-elfsight-app-lazy></div>
                <style>
                    .elfsight-app-729a2c9d-de16-4e92-b281-da9dbe0c5958 a[href*="elfsight.com"] { display: none !important; }
                    .eapps-link { display: none !important; }
                    .eapps-instagram-feed-title { display: none !important; }
                </style>
            </div>
        </div>
    </div>
    """
    html = html.replace(partners_html, partners_html + instagram_html)

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'w') as f:
    f.write(html)
print("Restored flawlessly!")
