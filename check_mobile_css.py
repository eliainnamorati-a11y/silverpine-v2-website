import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

# Look for media queries affecting text_2 or group_1
css_match = re.search(r'<style id="et-core-unified[^>]*>(.*?)</style>', text, re.DOTALL)
if css_match:
    css = css_match.group(1)
    
    queries = re.findall(r'@media[^{]+\{[^@]+\}', css)
    for q in queries:
        if 'et_pb_group_1' in q or 'et_pb_text_2' in q:
            print("=================")
            print(q[:100] + " ... " + q[-50:])
