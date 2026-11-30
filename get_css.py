import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

# Find the unified inline CSS block
css_match = re.search(r'<style id="et-core-unified[^>]*>(.*?)</style>', text, re.DOTALL)
if css_match:
    css = css_match.group(1)
    
    # Print CSS rules for et_pb_group_1 and et_pb_group_2
    rules = re.findall(r'(\.et_pb_group_[12][^{]*\{[^}]*\})', css)
    for rule in rules:
        print(rule)
