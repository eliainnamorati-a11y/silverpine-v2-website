import re

# 1. Clean tova-effects.js
with open('/Users/eliainnamorati/Desktop/silverpine website/assets/js/tova-effects.js', 'r') as f:
    js = f.read()

# Remove the parallax script
js = re.sub(r'// Custom Full-Screen Reveal Parallax.*?\}\);', '', js, flags=re.DOTALL)

with open('/Users/eliainnamorati/Desktop/silverpine website/assets/js/tova-effects.js', 'w') as f:
    f.write(js.strip())

# 2. Clean styles.css
with open('/Users/eliainnamorati/Desktop/silverpine website/assets/css/styles.css', 'r') as f:
    css = f.read()

# Remove parallax CSS
css = re.sub(r'/\* Force Parallax Carousel to fill screen \*/.*', '', css, flags=re.DOTALL)

# Remove the pure CSS hamburger
css = re.sub(r'/\* Pure CSS Thin Hamburger Menu overriding Divi \*/.*?transform: translateX\(-4px\) !important;\n\}', '', css, flags=re.DOTALL)

with open('/Users/eliainnamorati/Desktop/silverpine website/assets/css/styles.css', 'w') as f:
    f.write(css.strip())

