import re
import os
import subprocess

# =============================================================================
# 1. UPDATE build_legacy_v3.py
#    - Unify ALL buttons site-wide to exact Image 3 style:
#      LABEL            ↗
#      ──────────────────
#      (min-width: 170px, justify-content: space-between, diagonal ↗ arrow,
#       crisp full bottom hairline, subtle diagonal hover glide)
# =============================================================================

with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace arrows in build_legacy_v3.py hero, menu, and dream CTA to diagonal up-right ↗ (&#8599;)
code = code.replace('<span class="arr">&rarr;</span>', '<span class="arr">&#8599;</span>')
code = code.replace('<span class="arr">→</span>', '<span class="arr">&#8599;</span>')

# New Unified Image-3 Button CSS
image3_btn_css = """/* ==========================================================================
   UNIFIED EDITORIAL BUTTON SYSTEM — EXACT IMAGE 3 STYLE (LABEL     ↗ / LINE)
   ========================================================================== */
.sp-proj-btn,
.sp-tova-btn,
.sp-insta-cta-btn,
.sp-btn-gold,
.sp-btn-outline-light,
.sp-btn-submit-land,
a.et_pb_button,
.et_pb_button_module_wrapper a.et_pb_button {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  min-width: 175px !important;
  gap: 36px !important;
  padding: 8px 0 9px 0 !important;
  border: none !important;
  border-bottom: 1px solid rgba(28, 28, 26, 0.35) !important;
  border-radius: 0 !important;
  background: transparent !important;
  background-color: transparent !important;
  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
  box-shadow: none !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  color: #1c1c1a !important;
  text-decoration: none !important;
  line-height: 1.25 !important;
  position: relative !important;
  cursor: pointer !important;
  transition: color 0.35s ease, border-color 0.35s ease !important;
  margin-top: 0 !important;
}

.sp-proj-btn::before,
.sp-tova-btn::before,
.sp-insta-cta-btn::before,
a.et_pb_button::before {
  display: none !important;
  content: none !important;
}

.sp-proj-btn::after,
.sp-tova-btn::after,
.sp-insta-cta-btn::after,
.sp-btn-gold::after,
.sp-btn-outline-light::after,
.sp-btn-submit-land::after,
a.et_pb_button::after {
  content: '' !important;
  display: block !important;
  position: absolute !important;
  bottom: -1px !important;
  left: 0 !important;
  right: auto !important;
  top: auto !important;
  width: 0 !important;
  height: 1.5px !important;
  margin: 0 !important;
  padding: 0 !important;
  opacity: 1 !important;
  background-color: #1c1c1a !important;
  transition: width 0.38s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-proj-btn:hover,
.sp-tova-btn:hover,
.sp-insta-cta-btn:hover,
.sp-btn-gold:hover,
.sp-btn-outline-light:hover,
.sp-btn-submit-land:hover,
a.et_pb_button:hover {
  background: transparent !important;
  background-color: transparent !important;
  color: #000000 !important;
  transform: none !important;
  box-shadow: none !important;
  padding: 8px 0 9px 0 !important;
}

.sp-proj-btn:hover::after,
.sp-tova-btn:hover::after,
.sp-insta-cta-btn:hover::after,
.sp-btn-gold:hover::after,
.sp-btn-outline-light:hover::after,
.sp-btn-submit-land:hover::after,
a.et_pb_button:hover::after {
  width: 100% !important;
}

.sp-proj-btn span.arr,
.sp-tova-btn span.arr,
.sp-insta-cta-btn span.arr,
.sp-btn-gold span.arr,
.sp-btn-outline-light span.arr,
.sp-btn-submit-land span.arr,
a.et_pb_button span.arr {
  display: inline-block !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  color: #1c1c1a !important;
  line-height: 1 !important;
  transition: transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99), color 0.35s ease !important;
}

.sp-proj-btn:hover span.arr,
.sp-tova-btn:hover span.arr,
.sp-insta-cta-btn:hover span.arr,
.sp-btn-gold:hover span.arr,
.sp-btn-outline-light:hover span.arr,
.sp-btn-submit-land:hover span.arr,
a.et_pb_button:hover span.arr {
  transform: translate(3px, -3px) !important;
  color: #000000 !important;
}

/* Light-on-Dark variant (Home Hero, Dream Section, Off-Screen Menu, Dark Sections) */
.sp-proj-btn--light,
.sp-menu-top-contact,
.sp-springs-hero .sp-proj-btn,
.sp-dream-cta-section .sp-proj-btn,
.sp-land-hero .sp-btn-gold,
.sp-land-hero .sp-btn-outline-light,
.sp-dark-section .sp-proj-btn {
  color: #f7f6f4 !important;
  border-bottom-color: rgba(255, 255, 255, 0.45) !important;
  margin-bottom: 0 !important;
}

.sp-proj-btn--light::after,
.sp-menu-top-contact::after,
.sp-springs-hero .sp-proj-btn::after,
.sp-dream-cta-section .sp-proj-btn::after,
.sp-land-hero .sp-btn-gold::after,
.sp-land-hero .sp-btn-outline-light::after,
.sp-dark-section .sp-proj-btn::after {
  background-color: #ffffff !important;
}

.sp-proj-btn--light:hover,
.sp-menu-top-contact:hover,
.sp-springs-hero .sp-proj-btn:hover,
.sp-dream-cta-section .sp-proj-btn:hover,
.sp-land-hero .sp-btn-gold:hover,
.sp-land-hero .sp-btn-outline-light:hover,
.sp-dark-section .sp-proj-btn:hover {
  color: #ffffff !important;
  background: transparent !important;
  background-color: transparent !important;
  border-color: rgba(255, 255, 255, 0.45) !important;
}

.sp-proj-btn--light span.arr,
.sp-menu-top-contact span.arr,
.sp-springs-hero .sp-proj-btn span.arr,
.sp-dream-cta-section .sp-proj-btn span.arr,
.sp-land-hero .sp-btn-gold span.arr,
.sp-land-hero .sp-btn-outline-light span.arr,
.sp-dark-section .sp-proj-btn span.arr {
  color: #ffffff !important;
}

.sp-proj-btn--light:hover span.arr,
.sp-menu-top-contact:hover span.arr,
.sp-springs-hero .sp-proj-btn:hover span.arr,
.sp-dream-cta-section .sp-proj-btn:hover span.arr,
.sp-land-hero .sp-btn-gold:hover span.arr,
.sp-land-hero .sp-btn-outline-light:hover span.arr,
.sp-dark-section .sp-proj-btn:hover span.arr {
  color: #ffffff !important;
  transform: translate(3px, -3px) !important;
}

/* Contact Form 7 Submit Inputs — same Image 3 crisp bottom-line aesthetic */
input.wpcf7-submit,
input[type="submit"].wpcf7-form-control {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  min-width: 185px !important;
  padding: 8px 0 9px 0 !important;
  border: none !important;
  border-bottom: 1px solid rgba(28, 28, 26, 0.45) !important;
  border-radius: 0 !important;
  background: transparent !important;
  background-color: transparent !important;
  box-shadow: none !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.14em !important;
  text-transform: uppercase !important;
  color: #1c1c1a !important;
  cursor: pointer !important;
  transition: border-color 0.35s ease, color 0.35s ease !important;
  width: auto !important;
}

input.wpcf7-submit:hover,
input[type="submit"].wpcf7-form-control:hover {
  border-bottom-color: #1c1c1a !important;
  color: #000000 !important;
  background: transparent !important;
  background-color: transparent !important;
}

/* Spacing between hero editorial links */
.sp-springs-hero-links {
  display: flex !important;
  align-items: center !important;
  gap: 32px !important;
  flex-wrap: wrap !important;
}
"""

# Replace existing UNIFIED EDITORIAL BUTTON SYSTEM block in build_legacy_v3.py
btn_start = code.find("/* ==========================================================================\n   UNIFIED EDITORIAL BUTTON SYSTEM")
btn_end = code.find("/* ==========================================================================\n   HOME FULL-BLEED ARCHITECTURAL STATEMENT", btn_start)
if btn_end == -1:
    btn_end = code.find("/* Biskoui Cookie Consent", btn_start)

if btn_start != -1 and btn_end != -1:
    code = code[:btn_start] + image3_btn_css + "\n" + code[btn_end:]
    print("Replaced unified button CSS with exact Image 3 (LABEL   ↗) style in build_legacy_v3.py")
else:
    raise RuntimeError("Could not locate UNIFIED EDITORIAL BUTTON SYSTEM block in build_legacy_v3.py")

# Also ensure existing → arrows on index.html (.sp-proj-btn) convert to ↗ on build
if "html = html.replace('<span class=\"arr\">→</span>', '<span class=\"arr\">&#8599;</span>')" not in code:
    target_write = "with open('index.html', 'w', encoding='utf-8') as f:"
    code = code.replace(
        target_write,
        "html = html.replace('<span class=\"arr\">→</span>', '<span class=\"arr\">&#8599;</span>')\nhtml = html.replace('<span class=\"arr\">&rarr;</span>', '<span class=\"arr\">&#8599;</span>')\n" + target_write
    )

with open('build_legacy_v3.py', 'w', encoding='utf-8') as f:
    f.write(code)

# Rebuild index.html
subprocess.run(['python3', 'build_legacy_v3.py'], check=True)

# =============================================================================
# 2. SYNC IMAGE 3 BUTTON SYSTEM & SPRINGS MENU ACROSS ALL SUBPAGES
# =============================================================================
from build_legacy_v3 import springs_menu_html, original_footer_html

menu_css_start = code.find("/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU")
footer_css_end = code.find("</style>", menu_css_start)
shared_css = code[menu_css_start:footer_css_end]

biskoui_start = code.find("/* Biskoui Cookie Consent")
biskoui_css = code[biskoui_start:menu_css_start] if biskoui_start != -1 else ""

js_start = code.find('<script id="sp-v3-menu-script">')
js_end = code.find('</script>', js_start) + len('</script>')
shared_js = code[js_start:js_end]

subpage_bundle = f"""
<style id="sp-v3-subpage-styles">
{image3_btn_css}
{biskoui_css}
{shared_css}
</style>
{shared_js}
"""

subpages = [
    'our-projects.html',
    'contact-us.html',
    'land-acquisition.html',
    'domaine-de-bellevue.html',
    'villas-de-vallon.html',
    'privacy-policy.html',
    'terms-and-conditions.html'
]

for page in subpages:
    if not os.path.exists(page):
        continue
    with open(page, 'r', encoding='utf-8') as f:
        html = f.read()

    # Convert all → arrow spans in buttons to ↗ (Image 3 style)
    html = html.replace('<span class="arr">→</span>', '<span class="arr">&#8599;</span>')
    html = html.replace('<span class="arr">&rarr;</span>', '<span class="arr">&#8599;</span>')
    html = html.replace('value="SUBMIT FORM  →"', 'value="SUBMIT FORM      ↗"')
    html = html.replace('value="SUBMIT FORM"', 'value="SUBMIT FORM      ↗"')

    # Update off-screen menu HTML
    m_old_menu = re.search(r'(<!-- SPRINGS\.ESTATE-STYLE.*?-->\s*<div id="sp-offscreen-menu".*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
    if not m_old_menu:
        m_old_menu = re.search(r'(<div id="sp-offscreen-menu".*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
    if m_old_menu:
        html = html[:m_old_menu.start(1)] + springs_menu_html + html[m_old_menu.end(1):]

    # Replace subpage styles & scripts before </body>
    html = re.sub(r'<style id="sp-v3-subpage-styles">.*?</style>', '', html, flags=re.DOTALL)
    html = re.sub(r'<script id="sp-v3-menu-script">.*?</script>', '', html, flags=re.DOTALL)
    html = html.replace('</body>', subpage_bundle + '\n</body>')

    with open(page, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Applied Image 3 button system on {page}")

print("SUCCESS: All buttons across website updated to exact Image 3 style!")
