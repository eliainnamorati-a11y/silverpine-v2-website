import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

css_match = re.search(r'<style id="et-core-unified[^>]*>(.*?)</style>', text, re.DOTALL)
if css_match:
    css = css_match.group(1)
    
    # Just print the whole background-image declarations
    rules = re.findall(r'[^}]*background-image:[^}]*\}', css)
    for rule in rules:
        if '2.webp' in rule or 'domaine' in rule or 'magnifics' in rule:
            print(rule)
