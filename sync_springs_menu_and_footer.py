import re
import os

# 1. Update build_legacy_v3.py
with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Ensure menu HTML starts with style="display: none;"
code = code.replace(
    '<div id="sp-offscreen-menu" class="sp-offscreen-menu" aria-hidden="true" role="dialog" aria-label="Navigation Menu">',
    '<div id="sp-offscreen-menu" class="sp-offscreen-menu" style="display: none;" aria-hidden="true" role="dialog" aria-label="Navigation Menu">'
)

# Refined springs animation CSS with ultra-high z-index, closed-state safety, and cookie banner suppression
old_css_anchor = "/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU (EXACT ANIMATIONS & TIMING)\n   ========================================================================== */"
new_springs_menu_css = """/* ==========================================================================
   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU (EXACT ANIMATIONS & TIMING)
   ========================================================================== */
body.sp-menu-locked {
  overflow: hidden !important;
}

/* Hide any cookie banner or third-party floating widget while menu is open */
body.sp-menu-locked .cmplz-cookiebanner,
body.sp-menu-locked #cookie-law-info-bar,
body.sp-menu-locked #wt-cli-cookie-banner,
body.sp-menu-locked [id*="cookie"],
body.sp-menu-locked [class*="cookie"] {
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
  display: none !important;
}

.sp-offscreen-menu {
  position: fixed !important;
  inset: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 1000000000 !important;
  background-color: #121316 !important;
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
  overflow: hidden !important;
  display: flex !important;
  flex-direction: column !important;
  transition: opacity 0.65s cubic-bezier(0.25, 0.74, 0.22, 0.99), visibility 0.65s !important;
}

.sp-offscreen-menu.is-open {
  opacity: 1 !important;
  visibility: visible !important;
  pointer-events: auto !important;
}

.sp-offscreen-menu:not(.is-open) {
  opacity: 0 !important;
  visibility: hidden !important;
  pointer-events: none !important;
}

.sp-offscreen-menu:not(.is-open) * {
  visibility: hidden !important;
  opacity: 0 !important;
}

/* Floating Top Bar */
.sp-menu-top-bar {
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  width: 100% !important;
  z-index: 20 !important;
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  padding: 30px clamp(24px, 4vw, 60px) !important;
  box-sizing: border-box !important;
  pointer-events: none !important;
  opacity: 0 !important;
  transform: translateY(-10px) !important;
  transition: opacity 0.6s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.2s,
              transform 0.6s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.2s !important;
}

.sp-offscreen-menu.is-open .sp-menu-top-bar {
  opacity: 1 !important;
  transform: translateY(0) !important;
}

.sp-menu-top-bar > * {
  pointer-events: auto !important;
}

.sp-menu-close-btn {
  background: transparent !important;
  border: none !important;
  cursor: pointer !important;
  display: inline-flex !important;
  align-items: center !important;
  gap: 10px !important;
  color: #f7f6f4 !important;
  padding: 8px 0 !important;
  transition: color 0.3s ease, transform 0.3s ease !important;
}

.sp-menu-close-btn:hover {
  color: #c5a059 !important;
  transform: translateX(3px) !important;
}

.sp-menu-close-icon {
  width: 20px !important;
  height: 20px !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
}

.sp-menu-close-icon svg {
  width: 100% !important;
  height: 100% !important;
}

.sp-menu-close-label {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
}

.sp-menu-brand-logo {
  height: 24px !important;
  width: auto !important;
  filter: brightness(1.2) !important;
  display: block !important;
}

.sp-menu-top-contact {
  display: inline-flex !important;
  align-items: center !important;
  gap: 8px !important;
  color: #e5e2dc !important;
  text-decoration: none !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.16em !important;
  text-transform: uppercase !important;
  padding: 8px 16px !important;
  border: 1px solid rgba(255, 255, 255, 0.18) !important;
  border-radius: 2px !important;
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  transition: all 0.3s ease !important;
}

.sp-menu-top-contact:hover {
  color: #121316 !important;
  background-color: #ffffff !important;
  border-color: #ffffff !important;
}

/* Split View: Left List, Right Edge-to-Edge Full Screen Image */
.sp-menu-split {
  width: 100% !important;
  height: 100vh !important;
  display: flex !important;
  position: relative !important;
  overflow: hidden !important;
  box-sizing: border-box !important;
}

/* Left Column: List with Curtain & Stagger Reveal */
.sp-menu-list-col {
  width: 50% !important;
  height: 100% !important;
  display: flex !important;
  align-items: center !important;
  justify-content: flex-start !important;
  padding: 100px clamp(32px, 6vw, 100px) 40px !important;
  box-sizing: border-box !important;
  z-index: 5 !important;
  background-color: #121316 !important;
  clip-path: polygon(0 0, 0 0, 0 100%, 0 100%) !important;
  transform: translateX(-4%) !important;
  opacity: 0 !important;
  transition: clip-path 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              opacity 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-offscreen-menu.is-open .sp-menu-list-col {
  clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%) !important;
  transform: translateX(0) !important;
  opacity: 1 !important;
}

.sp-menu-nav {
  width: 100% !important;
  max-width: 520px !important;
}

.sp-menu-nav-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
}

/* Staggered entrance of links */
.sp-menu-nav-item {
  position: relative !important;
  margin: 0 !important;
  padding: 0 !important;
  transform: translateY(22px) !important;
  opacity: 0 !important;
  transition: transform 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              opacity 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-offscreen-menu.is-open .sp-menu-nav-item {
  transform: translateY(0) !important;
  opacity: 1 !important;
}

.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(1) { transition-delay: 0.10s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(2) { transition-delay: 0.16s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(3) { transition-delay: 0.22s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(4) { transition-delay: 0.28s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(5) { transition-delay: 0.34s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(6) { transition-delay: 0.40s !important; }
.sp-offscreen-menu.is-open .sp-menu-nav-item:nth-child(7) { transition-delay: 0.46s !important; }

/* Springs hover dimming interaction */
.sp-menu-nav-list:hover .sp-menu-nav-link {
  opacity: 0.22 !important;
}

.sp-menu-nav-item:hover .sp-menu-nav-link {
  opacity: 1 !important;
  color: #ffffff !important;
  transform: translateX(8px) !important;
}

.sp-menu-nav-link {
  display: inline-block !important;
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(22px, 2.2vw, 30px) !important;
  font-weight: 300 !important;
  letter-spacing: -0.01em !important;
  line-height: 1.12 !important;
  color: #e5e2dc !important;
  text-decoration: none !important;
  padding: 4px 0 !important;
  opacity: 1 !important;
  transition: opacity 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99),
              color 0.25s ease,
              transform 0.3s cubic-bezier(0.2, 0, 0, 1) !important;
}

/* Right Column: Full-Bleed Top-to-Bottom Screen Image */
.sp-menu-images-col {
  width: 50% !important;
  height: 100vh !important;
  position: absolute !important;
  top: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  overflow: hidden !important;
  z-index: 4 !important;
  margin: 0 !important;
  padding: 0 !important;
  opacity: 0 !important;
  transform: translateX(4%) !important;
  transition: opacity 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.15s,
              transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99) 0.15s !important;
}

.sp-offscreen-menu.is-open .sp-menu-images-col {
  opacity: 1 !important;
  transform: translateX(0) !important;
}

/* Individual Image Panels (Springs imageClipIn mechanics) */
.sp-menu-img-item {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  overflow: hidden !important;
  visibility: hidden !important;
  z-index: 1 !important;
  clip-path: polygon(0 100%, 100% 100%, 100% 100%, 0% 100%) !important;
}

.sp-menu-full-img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  transform: scale(1.13) !important;
  will-change: transform, clip-path !important;
}

/* Active panel during and after imageClipIn */
.sp-menu-img-item.is-active {
  visibility: visible !important;
  z-index: 3 !important;
  clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%) !important;
  transition: clip-path 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

.sp-menu-img-item.is-active .sp-menu-full-img {
  transform: scale(1.0) !important;
  transition: transform 0.75s cubic-bezier(0.25, 0.74, 0.22, 0.99) !important;
}

/* Previous panel remains underneath smoothly until covered */
.sp-menu-img-item.was-active {
  visibility: visible !important;
  z-index: 2 !important;
  clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%) !important;
}

.sp-menu-img-overlay {
  position: absolute !important;
  inset: 0 !important;
  background: linear-gradient(90deg, rgba(18, 19, 22, 0.35) 0%, rgba(18, 19, 22, 0.05) 50%, rgba(18, 19, 22, 0.2) 100%),
              linear-gradient(180deg, rgba(18, 19, 22, 0.25) 0%, transparent 40%, rgba(18, 19, 22, 0.35) 100%) !important;
  pointer-events: none !important;
}

@media (max-width: 960px) {
  .sp-menu-images-col {
    display: none !important;
  }
  .sp-menu-list-col {
    width: 100% !important;
    padding-top: 120px !important;
  }
  .sp-menu-nav-link {
    font-size: 26px !important;
  }
}
"""

end_css_anchor = "/* ==========================================================================\n   ORIGINAL SILVERPINE WEBSITE FOOTER\n   ========================================================================== */"

s_idx = code.find(old_css_anchor)
e_idx = code.find(end_css_anchor)
if s_idx != -1 and e_idx != -1:
    code = code[:s_idx] + new_springs_menu_css + "\n" + code[e_idx:]

# Refined JS with display: none / flex lifecycle
new_menu_js = """<script id="sp-v3-menu-script">
document.addEventListener('DOMContentLoaded', function () {
  const menuModal = document.getElementById('sp-offscreen-menu');
  const closeBtn = document.getElementById('sp-menu-close-btn');
  const toggleBtns = document.querySelectorAll('.sp-menu-toggle, .menu-toggle, .menu-icon, .et_pb_code_0_tb_header');
  const navItems = document.querySelectorAll('.sp-menu-nav-item');
  const imgItems = document.querySelectorAll('.sp-menu-img-item');

  if (!menuModal) return;

  function openMenu() {
    menuModal.style.display = 'flex';
    void menuModal.offsetHeight; // Force reflow
    requestAnimationFrame(function () {
      menuModal.classList.add('is-open');
      menuModal.setAttribute('aria-hidden', 'false');
      document.body.classList.add('sp-menu-locked');
    });
  }

  function closeMenu() {
    menuModal.classList.remove('is-open');
    menuModal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('sp-menu-locked');
    setTimeout(function () {
      if (!menuModal.classList.contains('is-open')) {
        menuModal.style.display = 'none';
      }
    }, 700);
  }

  toggleBtns.forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      openMenu();
    });
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', function (e) {
      e.preventDefault();
      closeMenu();
    });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && menuModal.classList.contains('is-open')) {
      closeMenu();
    }
  });

  // Springs.estate Exact Hover Image Animation (imageClipIn: bottom-up reveal + scale 1.13 to 1.0)
  let currentIndex = 0;
  navItems.forEach(function (item) {
    item.addEventListener('mouseenter', function () {
      const newIdx = parseInt(this.getAttribute('data-index'), 10);
      if (newIdx === currentIndex) return;

      navItems.forEach(function (it) { it.classList.remove('is-active'); });
      this.classList.add('is-active');

      const prevPanel = imgItems[currentIndex];
      const nextPanel = imgItems[newIdx];

      imgItems.forEach(function(p) { p.classList.remove('was-active'); });
      if (prevPanel) {
        prevPanel.classList.remove('is-active');
        prevPanel.classList.add('was-active');
      }

      if (nextPanel) {
        nextPanel.style.transition = 'none';
        nextPanel.style.clipPath = 'polygon(0 100%, 100% 100%, 100% 100%, 0% 100%)';
        const img = nextPanel.querySelector('.sp-menu-full-img');
        if (img) {
          img.style.transition = 'none';
          img.style.transform = 'scale(1.13)';
        }

        void nextPanel.offsetHeight; // Force reflow

        nextPanel.style.transition = '';
        nextPanel.style.clipPath = '';
        if (img) {
          img.style.transition = '';
          img.style.transform = '';
        }
        nextPanel.classList.add('is-active');
      }

      currentIndex = newIdx;
    });
  });
});
</script>"""

s_js = code.find('<script id="sp-v3-menu-script">')
e_js = code.find('</script>', s_js)
if s_js != -1 and e_js != -1:
    code = code[:s_js] + new_menu_js + code[e_js + len('</script>'):]

with open('build_legacy_v3.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Updated build_legacy_v3.py with refined lifecycle and styling.")

# Execute build_legacy_v3.py to rebuild index.html
import subprocess
subprocess.run(['python3', 'build_legacy_v3.py'], check=True)

# Now import springs_menu_html and original_footer_html and footer css from build_legacy_v3
from build_legacy_v3 import springs_menu_html, original_footer_html

# Extract the full footer CSS from build_legacy_v3.py
footer_css_start = code.find("/* ==========================================================================\n   ORIGINAL SILVERPINE WEBSITE FOOTER\n   ========================================================================== */")
footer_css_end = code.find("</style>", footer_css_start)
footer_css = code[footer_css_start:footer_css_end]

subpage_combined_css_js = f"""
<style id="sp-v3-subpage-styles">
{new_springs_menu_css}
{footer_css}
</style>
{new_menu_js}
"""

subpages = [
    'about-us.html',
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

    # 1. Strip any fluid cursor
    html = re.sub(r'<canvas[^>]*fluid-cur[^>]*>.*?</canvas>|<canvas[^>]*fluid-cur[^>]*>', '', html)
    html = re.sub(r'<script[^>]*fluid-cursor\.js[^>]*></script>', '', html)

    # 2. Clean Abu Dhabi / Lenval references
    html = html.replace('Abu Dhabi', 'Switzerland')
    html = html.replace('abu dhabi', 'switzerland')
    html = html.replace('Lenval Properties', 'Silverpine')
    html = html.replace('Lenval', 'Silverpine')

    # 3. Replace or inject Springs Offscreen Menu
    # If sp-offscreen-menu already exists, replace it
    m_old_menu = re.search(r'(<!-- SPRINGS\.ESTATE-STYLE.*?-->\s*<div id=\"sp-offscreen-menu\".*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
    if not m_old_menu:
        m_old_menu = re.search(r'(<div id=\"sp-offscreen-menu\".*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
    
    if m_old_menu:
        html = html[:m_old_menu.start(1)] + springs_menu_html + html[m_old_menu.end(1):]
    else:
        # Replace legacy header menu container
        m_hdr = re.search(r'(<div class=\"et_pb_section_1_tb_header et_pb_section.*?)(</header>)', html, re.DOTALL)
        if m_hdr:
            html = html[:m_hdr.start(1)] + springs_menu_html + html[m_hdr.start(2):]

    # 4. Replace or inject Original Footer
    m_foot = re.search(r'(<!-- AUTHENTIC ORIGINAL SILVERPINE WEBSITE FOOTER -->\s*<footer class=\"sp-original-footer\".*?</footer>)', html, re.DOTALL)
    if not m_foot:
        m_foot = re.search(r'(<footer class=\"sp-original-footer\".*?</footer>)', html, re.DOTALL)
    if not m_foot:
        m_foot = re.search(r'(<footer class=\"et-l et-l--footer sp-lenval-footer\".*?</footer>)', html, re.DOTALL)
    
    if m_foot:
        html = html[:m_foot.start(1)] + original_footer_html + html[m_foot.end(1):]

    # 5. Replace subpage styles & scripts before </body>
    # Remove existing sp-v3-subpage-styles or old menu scripts
    html = re.sub(r'<style id=\"sp-v3-subpage-styles\">.*?</style>', '', html, flags=re.DOTALL)
    html = re.sub(r'<script id=\"sp-v3-menu-script\">.*?</script>', '', html, flags=re.DOTALL)
    html = html.replace('</body>', subpage_combined_css_js + '\n</body>')

    with open(page, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Synchronized {page}")

print("All pages fully synchronized with Springs animation engine & authentic footer.")
