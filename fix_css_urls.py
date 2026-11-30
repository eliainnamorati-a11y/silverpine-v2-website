import re
with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    html = f.read()

# Replace ANY background-image with 2.webp inside .et_pb_group_1 and .et_pb_group_2!
def replace_group(match):
    text = match.group(0)
    if '.et_pb_group_1' in text:
        return text.replace('2.webp', 'domaine-project-view.webp')
    elif '.et_pb_group_2' in text:
        return text.replace('2.webp', 'Villas-de-Vallon-project.webp')
    return text

html = re.sub(r'\.et_pb_group_carousel_0 \.et_pb_group_[12]\{[^}]*\}', replace_group, html)

with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'w') as f:
    f.write(html)
