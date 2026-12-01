import re
import os
import subprocess

# =============================================================================
# 1. UPDATE build_legacy_v3.py
#    - Remove "SWISS ARCHITECTURAL RESIDENCES" from Home Hero
#    - Make Home Hero buttons match [Explore Domaine de Bellevue] (.sp-proj-btn)
#    - Make Showcase Image under "Shaping exceptional living" exact same size
#      as original silverpine.ch (80% width, max-width 1152px, 16:9 ratio)
#    - Unify ALL buttons across website to match [Explore Domaine de Bellevue]
# =============================================================================

with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    code = f.read()

# --- A. Update Hero HTML: remove eyebrow, use unified .sp-proj-btn light variant ---
new_hero_html = """hero_video_html = \"\"\"
<!-- SPRINGS.ESTATE-STYLE LUXURY HERO (EXACT TEXT POSITIONING & VIDEO BACKGROUND) -->
<section class="sp-springs-hero" id="sp-hero-section">
  <!-- Looping Background Video -->
  <div class="sp-springs-hero-media">
    <video autoplay muted loop playsinline poster="assets/images/silverpine-s1.webp" class="sp-springs-hero-video" preload="auto">
      <source src="assets/images/domaine-de-bellevue-project.mp4" type="video/mp4">
    </video>
    <div class="sp-springs-hero-vignette"></div>
  </div>

  <!-- Springs Caption Stage (100vh) -->
  <div class="sp-springs-hero-caption">
    
    <!-- Middle-Left: Narrative text (Springs text-t1 positioning, clean without eyebrow) -->
    <div class="sp-springs-hero-narrative">
      <p class="sp-springs-hero-desc">
        We are a real estate developer in Switzerland, creating homes defined by quality, design, and a thoughtful approach to modern living.
      </p>
      <div class="sp-springs-hero-links">
        <a href="our-projects.html" class="sp-proj-btn sp-proj-btn--light">
          <span>Our Projects</span>
          <span class="arr">&rarr;</span>
        </a>
        <a href="about-us.html" class="sp-proj-btn sp-proj-btn--light">
          <span>About Us</span>
          <span class="arr">&rarr;</span>
        </a>
      </div>
    </div>

    <!-- Bottom-Right: Large Editorial Headline (Springs h0 text-right positioning) -->
    <div class="sp-springs-hero-title-col">
      <h1 class="sp-springs-hero-heading">
        Building quality.<br />
        Designing life.
      </h1>
    </div>

    <!-- Bottom-Left: Minimal Arrow Down Button (Springs l-gallery-next positioning) -->
    <a href="#sp-showcase-anchor" class="sp-springs-hero-scroll-btn" aria-label="Scroll to explore">
      <span class="sp-springs-scroll-arrow">
        <svg width="14" height="16" viewBox="0 0 14 16" fill="none">
          <path d="M7 1v14M1 9l6 6 6-6" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </span>
    </a>

  </div>
</section>
<div id="sp-showcase-anchor"></div>
\"\"\""""

s_hero = code.find('hero_video_html = """')
e_hero = code.find('\nm_sec0 = re.search', s_hero)
if s_hero != -1 and e_hero != -1:
    code = code[:s_hero] + new_hero_html + "\n" + code[e_hero:]
    print("Updated hero_video_html (removed eyebrow, unified hero buttons)")
else:
    raise RuntimeError("Could not locate hero_video_html block in build_legacy_v3.py")

# --- B. Update Off-Screen Menu top-right button HTML to match [Explore Domaine de Bellevue] ---
old_menu_contact = """      <a href="contact-us.html" class="sp-menu-top-contact">
        <span>GET IN TOUCH</span>
        <svg width="11" height="11" viewBox="0 0 12 12" fill="none">
          <path d="M1 11L11 1M11 1H3M11 1V9" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </a>"""
new_menu_contact = """      <a href="contact-us.html" class="sp-proj-btn sp-proj-btn--light sp-menu-top-contact">
        <span>Get in Touch</span>
        <span class="arr">&rarr;</span>
      </a>"""
if old_menu_contact in code:
    code = code.replace(old_menu_contact, new_menu_contact)
    print("Updated off-screen menu top-right button to unified editorial style")

# --- C. Inject Showcase Image exact silverpine.ch sizing + Unified Editorial Button CSS ---
unified_btn_and_showcase_css = """
/* ==========================================================================
   SHOWCASE IMAGE UNDER "SHAPING EXCEPTIONAL LIVING"
   Exact same size & proportions as original silverpine.ch:
   80% viewport width (1152px at 1440px), 16:9 natural ratio (1152x648)
   ========================================================================== */
.sp-scroll-showcase-section .sp-intro-row {
  width: 80% !important;
  max-width: 1152px !important;
  margin: 0 auto clamp(32px, 4vw, 64px) !important;
  padding: 0 !important;
  box-sizing: border-box !important;
}

.sp-showcase-image-row {
  width: 80% !important;
  max-width: 1152px !important;
  margin: 0 auto 70px !important;
  padding: 0 !important;
  box-sizing: border-box !important;
}

.sp-showcase-image-wrap {
  width: 100% !important;
  aspect-ratio: 16 / 9 !important;
  height: auto !important;
  overflow: hidden !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  position: relative !important;
  background-color: #ebe8e2 !important;
}

.sp-showcase-image {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  display: block !important;
  transition: transform 0.9s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-showcase-image-wrap:hover .sp-showcase-image {
  transform: scale(1.02) !important;
}

@media (max-width: 980px) {
  .sp-scroll-showcase-section .sp-intro-row,
  .sp-showcase-image-row {
    width: 88% !important;
  }
}

@media (max-width: 768px) {
  .sp-scroll-showcase-section .sp-intro-row,
  .sp-showcase-image-row {
    width: 90% !important;
    padding: 0 !important;
  }
  .sp-showcase-image-row {
    margin-bottom: 44px !important;
  }
}

/* ==========================================================================
   UNIFIED EDITORIAL BUTTON SYSTEM — MATCHING [Explore Domaine de Bellevue]
   Ultra-delicate hairline underline + animated full hover sweep + arrow glide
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
  gap: 16px !important;
  padding: 8px 0 10px 0 !important;
  border: none !important;
  border-bottom: 1px solid #ded9d0 !important;
  border-radius: 0 !important;
  background: transparent !important;
  background-color: transparent !important;
  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
  box-shadow: none !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11.5px !important;
  font-weight: 500 !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
  color: #1c1c1a !important;
  text-decoration: none !important;
  line-height: 1.3 !important;
  position: relative !important;
  cursor: pointer !important;
  transition: color 0.35s ease !important;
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
  height: 1px !important;
  margin: 0 !important;
  padding: 0 !important;
  opacity: 1 !important;
  background-color: #1c1c1a !important;
  transition: width 0.35s cubic-bezier(0.25, 1, 0.5, 1) !important;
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
  color: #1c1c1a !important;
  transform: none !important;
  box-shadow: none !important;
  padding: 8px 0 10px 0 !important;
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
  font-size: 15px !important;
  font-weight: 300 !important;
  color: #8e877e !important;
  line-height: 1 !important;
  transition: transform 0.35s cubic-bezier(0.25, 1, 0.5, 1), color 0.35s ease !important;
}

.sp-proj-btn:hover span.arr,
.sp-tova-btn:hover span.arr,
.sp-insta-cta-btn:hover span.arr,
.sp-btn-gold:hover span.arr,
.sp-btn-outline-light:hover span.arr,
.sp-btn-submit-land:hover span.arr,
a.et_pb_button:hover span.arr {
  transform: translateX(8px) !important;
  color: #1c1c1a !important;
}

/* Light-on-Dark variant (Home Hero, Off-Screen Menu, Dark Sections, Land Hero) */
.sp-proj-btn--light,
.sp-menu-top-contact,
.sp-springs-hero .sp-proj-btn,
.sp-land-hero .sp-btn-gold,
.sp-land-hero .sp-btn-outline-light,
.sp-dark-section .sp-proj-btn {
  color: #f7f6f4 !important;
  border-bottom-color: rgba(255, 255, 255, 0.36) !important;
  margin-bottom: 0 !important;
}

.sp-proj-btn--light::after,
.sp-menu-top-contact::after,
.sp-springs-hero .sp-proj-btn::after,
.sp-land-hero .sp-btn-gold::after,
.sp-land-hero .sp-btn-outline-light::after,
.sp-dark-section .sp-proj-btn::after {
  background-color: #ffffff !important;
}

.sp-proj-btn--light:hover,
.sp-menu-top-contact:hover,
.sp-springs-hero .sp-proj-btn:hover,
.sp-land-hero .sp-btn-gold:hover,
.sp-land-hero .sp-btn-outline-light:hover,
.sp-dark-section .sp-proj-btn:hover {
  color: #ffffff !important;
  background: transparent !important;
  background-color: transparent !important;
  border-color: rgba(255, 255, 255, 0.36) !important;
}

.sp-proj-btn--light span.arr,
.sp-menu-top-contact span.arr,
.sp-springs-hero .sp-proj-btn span.arr,
.sp-land-hero .sp-btn-gold span.arr,
.sp-land-hero .sp-btn-outline-light span.arr,
.sp-dark-section .sp-proj-btn span.arr {
  color: rgba(255, 255, 255, 0.65) !important;
}

.sp-proj-btn--light:hover span.arr,
.sp-menu-top-contact:hover span.arr,
.sp-springs-hero .sp-proj-btn:hover span.arr,
.sp-land-hero .sp-btn-gold:hover span.arr,
.sp-land-hero .sp-btn-outline-light:hover span.arr,
.sp-dark-section .sp-proj-btn:hover span.arr {
  color: #ffffff !important;
  transform: translateX(8px) !important;
}

/* Contact Form 7 Submit Inputs — same ultra-delicate editorial hairline aesthetic */
input.wpcf7-submit,
input[type="submit"].wpcf7-form-control {
  display: inline-flex !important;
  align-items: center !important;
  padding: 8px 0 10px 0 !important;
  border: none !important;
  border-bottom: 1px solid #ded9d0 !important;
  border-radius: 0 !important;
  background: transparent !important;
  background-color: transparent !important;
  box-shadow: none !important;
  font-family: 'Montserrat', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 11.5px !important;
  font-weight: 500 !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
  color: #1c1c1a !important;
  cursor: pointer !important;
  transition: border-color 0.35s ease, color 0.35s ease, letter-spacing 0.35s ease !important;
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

# Insert this CSS right before /* Biskoui Cookie Consent or SPRINGS.ESTATE-STYLE OFF-SCREEN MENU
marker_insert = "/* Biskoui Cookie Consent"
if marker_insert not in code:
    marker_insert = "/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU"

# Remove any prior unified button block if re-run
code = re.sub(
    r'/\* ==========================================================================\n   SHOWCASE IMAGE UNDER "SHAPING EXCEPTIONAL LIVING".*?\.sp-springs-hero-links \{[^}]*\}\n',
    '',
    code,
    flags=re.DOTALL
)

idx_ins = code.find(marker_insert)
if idx_ins != -1:
    code = code[:idx_ins] + unified_btn_and_showcase_css + "\n" + code[idx_ins:]
    print("Injected exact silverpine.ch showcase image CSS & unified button system into build_legacy_v3.py")

# Also ensure Tova About Us button & Instagram button in build_legacy_v3.py have the → arrow!
extra_replacements = """
# Ensure Tova About Us & Instagram buttons have exact [Explore Domaine de Bellevue] arrow span
html = html.replace('<a href="about-us.html" class="sp-tova-btn">About Us</a>', '<a href="about-us.html" class="sp-tova-btn"><span>About Us</span><span class="arr">&rarr;</span></a>')
html = re.sub(
    r'(<a[^>]*class="sp-insta-cta-btn"[^>]*>)(.*?)(</a>)',
    lambda m: m.group(1) + '<span>' + re.sub(r'<svg.*?</svg>', '', m.group(2), flags=re.DOTALL).strip() + '</span><span class="arr">&rarr;</span>' + m.group(3) if 'class="arr"' not in m.group(2) else m.group(0),
    html,
    flags=re.DOTALL
)
"""

if "Ensure Tova About Us & Instagram buttons" not in code:
    target_write = "with open('index.html', 'w', encoding='utf-8') as f:"
    code = code.replace(target_write, extra_replacements + "\n" + target_write)

with open('build_legacy_v3.py', 'w', encoding='utf-8') as f:
    f.write(code)

# Rebuild index.html
subprocess.run(['python3', 'build_legacy_v3.py'], check=True)

# =============================================================================
# 2. SYNC UNIFIED BUTTON SYSTEM & SPRINGS MENU ACROSS ALL SUBPAGES
#    (Except about-us.html which will be freshly built by build_hybrid_about.py)
# =============================================================================
from build_legacy_v3 import springs_menu_html, original_footer_html

# Extract menu CSS, footer CSS, and menu JS cleanly from build_legacy_v3.py
menu_css_start = code.find("/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU")
footer_css_end = code.find("</style>", menu_css_start)
shared_css = code[menu_css_start:footer_css_end]

# Extract unified button CSS portion (without showcase-specific rules)
btn_css_start = unified_btn_and_showcase_css.find("/* ==========================================================================\n   UNIFIED EDITORIAL BUTTON SYSTEM")
btn_css = unified_btn_and_showcase_css[btn_css_start:]

# Extract biskoui CSS
biskoui_start = code.find("/* Biskoui Cookie Consent")
biskoui_end = menu_css_start
biskoui_css = code[biskoui_start:biskoui_end] if biskoui_start != -1 else ""

js_start = code.find('<script id="sp-v3-menu-script">')
js_end = code.find('</script>', js_start) + len('</script>')
shared_js = code[js_start:js_end]

subpage_bundle = f"""
<style id="sp-v3-subpage-styles">
{btn_css}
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

    # Strip fluid cursor
    html = re.sub(r'<canvas[^>]*fluid-cur[^>]*>.*?</canvas>|<canvas[^>]*fluid-cur[^>]*>', '', html)
    html = re.sub(r'<script[^>]*fluid-cursor\.js[^>]*></script>', '', html)

    # Clean Abu Dhabi / Lenval
    html = html.replace('Abu Dhabi', 'Switzerland')
    html = html.replace('abu dhabi', 'switzerland')
    html = html.replace('Lenval Properties', 'Silverpine')
    html = html.replace('Lenval', 'Silverpine')

    # Update off-screen menu HTML so its top-right button is also unified
    m_old_menu = re.search(r'(<!-- SPRINGS\.ESTATE-STYLE.*?-->\s*<div id="sp-offscreen-menu".*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
    if not m_old_menu:
        m_old_menu = re.search(r'(<div id="sp-offscreen-menu".*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
    if m_old_menu:
        html = html[:m_old_menu.start(1)] + springs_menu_html + html[m_old_menu.end(1):]

    # Add arrow span to land-acquisition & subpage buttons if missing
    for cls_name in ['sp-btn-gold', 'sp-btn-outline-light', 'sp-btn-submit-land']:
        html = re.sub(
            r'(<(?:a|button)[^>]*class="[^"]*' + cls_name + r'[^"]*"[^>]*>)(.*?)(</(?:a|button)>)',
            lambda m: m.group(1) + '<span>' + re.sub(r'<svg.*?</svg>', '', m.group(2), flags=re.DOTALL).strip() + '</span><span class="arr">&rarr;</span>' + m.group(3) if 'class="arr"' not in m.group(2) else m.group(0),
            html,
            flags=re.DOTALL
        )

    # Enhance CF7 submit button value with subtle arrow
    html = html.replace('value="SUBMIT FORM"', 'value="SUBMIT FORM  →"')

    # Replace subpage styles & scripts before </body>
    html = re.sub(r'<style id="sp-v3-subpage-styles">.*?</style>', '', html, flags=re.DOTALL)
    html = re.sub(r'<script id="sp-v3-menu-script">.*?</script>', '', html, flags=re.DOTALL)
    html = html.replace('</body>', subpage_bundle + '\n</body>')

    with open(page, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Unified buttons & Springs menu on {page}")

print("SUCCESS: Home updates & site-wide button unification complete!")
