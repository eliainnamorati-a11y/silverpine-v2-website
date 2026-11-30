import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

css_match = re.search(r'<style id="et-core-unified[^>]*>(.*?)</style>', text, re.DOTALL)
if css_match:
    css = css_match.group(1)
    
    rules = re.findall(r'[^}]*\.et_pb_text_2[^}]*\{[^}]*\}', css)
    for rule in rules:
        print(rule)
