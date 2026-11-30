import os
from datetime import datetime

BASE_DIR = "/Users/eliainnamorati/Desktop/silverpine website"
BASE_URL = "https://silverpine.ch"

# Page mapping: (en_rel, fr_rel, de_rel, priority, changefreq)
PAGES = [
    ("index.html", "fr/index.html", "de/index.html", "1.0", "weekly"),
    ("land-acquisition.html", "fr/acquisition-de-terrains.html", "de/bauland-verkaufen.html", "0.95", "weekly"),
    ("our-projects.html", "fr/our-projects.html", "de/our-projects.html", "0.9", "weekly"),
    ("domaine-de-bellevue.html", "fr/domaine-de-bellevue.html", "de/domaine-de-bellevue.html", "0.85", "monthly"),
    ("villas-de-vallon.html", "fr/villas-de-vallon.html", "de/villas-de-vallon.html", "0.85", "monthly"),
    ("about-us.html", "fr/about-us.html", "de/about-us.html", "0.7", "monthly"),
    ("contact-us.html", "fr/contact-us.html", "de/contact-us.html", "0.7", "monthly"),
]

today = datetime.now().strftime("%Y-%m-%d")

xml_lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
    '        xmlns:xhtml="http://www.w3.org/1999/xhtml">'
]

for en_p, fr_p, de_p, priority, changefreq in PAGES:
    # 1. EN entry
    xml_lines.append('  <url>')
    xml_lines.append(f'    <loc>{BASE_URL}/{en_p}</loc>')
    xml_lines.append(f'    <lastmod>{today}</lastmod>')
    xml_lines.append(f'    <changefreq>{changefreq}</changefreq>')
    xml_lines.append(f'    <priority>{priority}</priority>')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/{en_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="fr" href="{BASE_URL}/{fr_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="de" href="{BASE_URL}/{de_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}/{en_p}" />')
    xml_lines.append('  </url>')

    # 2. FR entry
    xml_lines.append('  <url>')
    xml_lines.append(f'    <loc>{BASE_URL}/{fr_p}</loc>')
    xml_lines.append(f'    <lastmod>{today}</lastmod>')
    xml_lines.append(f'    <changefreq>{changefreq}</changefreq>')
    xml_lines.append(f'    <priority>{priority}</priority>')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/{en_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="fr" href="{BASE_URL}/{fr_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="de" href="{BASE_URL}/{de_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}/{en_p}" />')
    xml_lines.append('  </url>')

    # 3. DE entry
    xml_lines.append('  <url>')
    xml_lines.append(f'    <loc>{BASE_URL}/{de_p}</loc>')
    xml_lines.append(f'    <lastmod>{today}</lastmod>')
    xml_lines.append(f'    <changefreq>{changefreq}</changefreq>')
    xml_lines.append(f'    <priority>{priority}</priority>')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/{en_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="fr" href="{BASE_URL}/{fr_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="de" href="{BASE_URL}/{de_p}" />')
    xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}/{en_p}" />')
    xml_lines.append('  </url>')

xml_lines.append('</urlset>')

sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
with open(sitemap_path, "w", encoding="utf-8") as f:
    f.write("\n".join(xml_lines) + "\n")

print(f"Generated {sitemap_path}")

robots_content = f"""User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
"""

robots_path = os.path.join(BASE_DIR, "robots.txt")
with open(robots_path, "w", encoding="utf-8") as f:
    f.write(robots_content)

print(f"Generated {robots_path}")
