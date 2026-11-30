import os
import shutil

src_dir = '/Users/eliainnamorati/Desktop/silverpine website/images'
dst_dir = '/Users/eliainnamorati/Desktop/silverpine website/assets/images'

if os.path.exists(src_dir):
    for f in os.listdir(src_dir):
        if os.path.isfile(os.path.join(src_dir, f)):
            if not os.path.exists(os.path.join(dst_dir, f)):
                shutil.copy(os.path.join(src_dir, f), os.path.join(dst_dir, f))

# Now replace any `url(filename)` or `src="filename"` or `src="images/filename"` 
# with `assets/images/filename` across all HTML files.
import re
root_dir = '/Users/eliainnamorati/Desktop/silverpine website'

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            orig = content
            
            # Replace things like url(Generated-Image-...) with url(assets/images/Generated-Image-...)
            # Only if it's not already assets/images/
            content = re.sub(r'url\((?![\'\"]?(?:assets/images/|../assets/images/|http|data:))([^\)]+)\)', lambda m: 'url(assets/images/' + m.group(1).strip('\'"') + ')', content)
            
            # Also replace `src="Generated...` if it's not already prefixed
            content = re.sub(r'src=["\'](?!assets/images/|../assets/images/|http|data:)([^"\']+)["\']', lambda m: 'src="assets/images/' + m.group(1) + '"', content)
            
            if content != orig:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
