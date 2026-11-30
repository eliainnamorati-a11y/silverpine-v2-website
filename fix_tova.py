import re

with open('/Users/eliainnamorati/Desktop/silverpine website/assets/js/tova-effects.js', 'r') as f:
    js = f.read()

# Just remove everything after `observer.observe(el);\n        }\n    });\n});`
# Because I added everything at the bottom of the file
idx = js.find('observer.observe(el);\n        }\n    });\n});')
if idx != -1:
    js = js[:idx + len('observer.observe(el);\n        }\n    });\n});')]

with open('/Users/eliainnamorati/Desktop/silverpine website/assets/js/tova-effects.js', 'w') as f:
    f.write(js.strip())
