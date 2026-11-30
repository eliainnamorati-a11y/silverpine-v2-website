with open('/Users/eliainnamorati/Desktop/silverpine website/index.html', 'r') as f:
    text = f.read()

idx = text.find('Building quality')
hero_section = text[idx-1000:idx+4000]
import re
print(re.findall(r'src="[^"]+"', hero_section))
