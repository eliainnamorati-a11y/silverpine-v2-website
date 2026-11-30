import re

with open('contact-us.html.tmp', 'r') as f:
    content = f.read()

# Replace any https://silverpine.ch/wp-content/.../filename.ext with assets/...
# For images:
content = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:png|jpg|jpeg|webp|svg))', r'assets/images/\1', content)
content = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:css))', r'assets/css/\1', content)
content = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:js))', r'assets/js/\1', content)

# And fonts
content = re.sub(r'https://silverpine\.ch/wp-content/[^"\']+/([^"\']+\.(?:ttf|woff|woff2))', r'assets/fonts/modules/all/\1', content)

# Fix WP scripts
content = re.sub(r'https://silverpine\.ch/wp-includes/js/dist/([^"\']+)', r'assets/js/\1', content)
content = re.sub(r'https://silverpine\.ch/wp-includes/js/([^"\']+)', r'assets/js/\1', content)

# Replace links to https://silverpine.ch/something/ to something.html
content = re.sub(r'https://silverpine\.ch/([a-zA-Z0-9-]+)/', r'\1.html', content)
content = re.sub(r'https://silverpine\.ch/', r'index.html', content)

# Cache bust styles and tova-effects
content = content.replace('assets/css/styles.css', 'assets/css/styles.css?v=3')
content = content.replace('assets/js/tova-effects.js', 'assets/js/tova-effects.js?v=3')

# Remove Tova grid lines script (lines 2-11) by just making sure it's linked locally
with open('contact-us.html', 'w') as f:
    f.write(content)
