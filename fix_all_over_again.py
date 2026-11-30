import re
import shutil

# 1. Overwrite index.html with index-live.html.tmp completely
shutil.copyfile('index-live.html.tmp', '/Users/eliainnamorati/Desktop/silverpine website/index.html')

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    html = f.read()

# 2. Fix all paths to be local
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:png|jpg|jpeg|webp|svg))', r'assets/images/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:css))', r'assets/css/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:js))', r'assets/js/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:ttf|woff|woff2))', r'assets/fonts/modules/all/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-includes/js/dist/([^"\']+)', r'assets/js/\1', html)
html = re.sub(r'https://silverpine\.ch/wp-includes/js/([^"\']+)', r'assets/js/\1', html)
html = re.sub(r'https://silverpine\.ch/([a-zA-Z0-9-]+)/', r'\1.html', html)
html = re.sub(r'href="https://silverpine\.ch/"', r'href="index.html"', html)

# Fix jQuery specifically
html = html.replace('assets/js/jquery/jquery.min.js', 'assets/js/jquery.min.js')
html = html.replace('assets/js/jquery/jquery-migrate.min.js', 'assets/js/jquery-migrate.min.js')

# 3. Safely remove "Clos de Tannay" from the header mega menu
row5_start = html.find('<div class="et_pb_row_5_tb_header')
row6_start = html.find('<div class="et_pb_row_6_tb_header')
if row5_start != -1 and row6_start != -1:
    html = html[:row5_start] + html[row6_start:]

# 4. Inject Elfsight widget below partners
partner_match = re.search(r'<div class="et_pb_section_[^>]*>.*?batineg.*?</div></div></div></div>', html, re.DOTALL)
if partner_match:
    partners_html = partner_match.group(0)
    instagram_html = """
    <div class="et_pb_section et_pb_section_instagram et_section_regular" style="padding: 50px 0; background-color: #f9f9f9; text-align: center;">
        <div class="et_pb_row">
            <div class="et_pb_column et_pb_column_4_4">
                <h2 style="font-family: var(--et_global_heading_font); margin-bottom: 30px; font-size: 32px; color: #333;">Follow Us on Instagram</h2>
                <!-- Elfsight Instagram Feed | Untitled Instagram Feed -->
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

# Add cache buster
html = html.replace('assets/css/styles.css', 'assets/css/styles.css?v=7')

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'w') as f:
    f.write(html)
print("Restored back to pristine state without broken slider!")
