import re

with open('index-live.html.tmp', 'r') as f:
    live = f.read()

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    local = f.read()

styles = [
    'et-core-unified-tb-97-tb-15-24-cached-inline-styles',
    'et-core-unified-tb-97-tb-15-24-cached-inline-styles-2',
    'et-core-unified-tb-97-tb-15-deferred-24-cached-inline-styles-2'
]

for style_id in styles:
    pattern = r'<style id="' + style_id + r'".*?</style>'
    css_match = re.search(pattern, live, re.DOTALL)
    if css_match:
        live_css = css_match.group(0)
        # Fix paths
        live_css = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:png|jpg|jpeg|webp|svg))', r'assets/images/\1', live_css)
        local = re.sub(pattern, live_css, local, flags=re.DOTALL)
        print(f"Replaced {style_id}")

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'w') as f:
    f.write(local)
