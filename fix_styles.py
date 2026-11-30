import re

with open('/Users/eliainnamorati/Desktop/silverpine website/assets/css/styles.css', 'r') as f:
    css = f.read()

# Clean up any leftover hamburger CSS
css = re.sub(r'\.mobile_menu_bar:hover \.hmb-line.*', '', css, flags=re.DOTALL)
css = re.sub(r'/\* Hover Animation: lines slide out at different distances \*/.*', '', css, flags=re.DOTALL)

with open('/Users/eliainnamorati/Desktop/silverpine website/assets/css/styles.css', 'w') as f:
    f.write(css.strip())
