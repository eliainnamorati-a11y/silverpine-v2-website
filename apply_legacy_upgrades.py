import re
import os

pages = [
    'about-us.html',
    'our-projects.html',
    'contact-us.html',
    'land-acquisition.html',
    'domaine-de-bellevue.html',
    'villas-de-vallon.html',
    'privacy-policy.html',
    'terms-and-conditions.html'
]

# Springs Menu HTML
from build_legacy_v3 import springs_menu_html, original_footer_html

subpage_css_js = """
<style id="sp-v3-subpage-styles">
/* ==========================================================================
   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU (SILVERPINE PALETTE)
   ========================================================================== */
body.sp-menu-locked {
  overflow: hidden !important;
}

.sp-offscreen-menu:not(.is-open) {
  display: none !important;
  visibility: hidden !important;
  opacity: 0 !important;
  pointer-events: none !important;
}

.sp-offscreen-menu {
  position: fixed !important;
  inset: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 9999999 !important;
  background-color: #121316 !important;
  opacity: 0 !important;
  pointer-events: none !important;
  visibility: hidden !important;
  transition: opacity 0.45s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.45s !important;
  display: flex !important;
  flex-direction: column !important;
}

.sp-offscreen-menu.is-open {
  opacity: 1 !important;
  pointer-events: auto !important;
  visibility: visible !important;
}

.sp-menu-backdrop {
  position: absolute !important;
  inset: 0 !important;
  background: radial-gradient(circle at 80% 20%, rgba(197, 160, 89, 0.05) 0%, transparent 60%) !important;
  pointer-events: none !important;
}

.sp-menu-container {
  position: relative !important;
  width: 100% !important;
  height: 100% !important;
  display: flex !important;
  flex-direction: column !important;
  z-index: 2 !important;
}

.sp-menu-header {
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  padding: 24px clamp(24px, 5vw, 60px) !important;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
  box-sizing: border-box !important;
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
  transform: translateX(4px) !important;
}

.sp-menu-close-icon {
  width: 22px !important;
  height: 22px !important;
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
  height: 26px !important;
  width: auto !important;
  filter: brightness(1.2) !important;
  display: block !important;
}

.sp-menu-quick-contact {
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
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  border-radius: 2px !important;
  transition: all 0.3s ease !important;
}

.sp-menu-quick-contact:hover {
  color: #121316 !important;
  background-color: #ffffff !important;
  border-color: #ffffff !important;
}

.sp-menu-body {
  flex: 1 !important;
  display: flex !important;
  overflow: hidden !important;
  box-sizing: border-box !important;
}

.sp-menu-nav-col {
  width: 50% !important;
  height: 100% !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: space-between !important;
  padding: clamp(24px, 4vh, 48px) clamp(24px, 5vw, 70px) !important;
  overflow-y: auto !important;
  box-sizing: border-box !important;
  border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.sp-menu-nav-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: clamp(12px, 1.8vh, 22px) !important;
}

.sp-menu-nav-item {
  position: relative !important;
  transition: transform 0.35s cubic-bezier(0.2, 0, 0, 1) !important;
}

.sp-menu-nav-link {
  display: inline-flex !important;
  align-items: baseline !important;
  gap: 16px !important;
  text-decoration: none !important;
  color: #8c8983 !important;
  transition: color 0.3s ease, transform 0.35s cubic-bezier(0.2, 0, 0, 1) !important;
}

.sp-nav-index {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 11px !important;
  font-weight: 500 !important;
  letter-spacing: 0.15em !important;
  color: #63615b !important;
  transition: color 0.3s ease !important;
}

.sp-nav-title {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(26px, 3.2vw, 44px) !important;
  font-weight: 300 !important;
  letter-spacing: -0.01em !important;
  line-height: 1.15 !important;
  color: #b0ada7 !important;
  transition: color 0.3s ease, transform 0.35s cubic-bezier(0.2, 0, 0, 1) !important;
}

.sp-menu-nav-item:hover .sp-nav-title,
.sp-menu-nav-item.is-active .sp-nav-title {
  color: #ffffff !important;
  transform: translateX(8px) !important;
}

.sp-menu-nav-item:hover .sp-nav-index,
.sp-menu-nav-item.is-active .sp-nav-index {
  color: #c5a059 !important;
}

.sp-menu-footer-details {
  display: grid !important;
  grid-template-columns: 1.5fr 1.5fr 1fr !important;
  gap: 24px !important;
  padding-top: 32px !important;
  margin-top: 24px !important;
  border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.sp-menu-detail-label {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 9px !important;
  font-weight: 600 !important;
  letter-spacing: 0.22em !important;
  text-transform: uppercase !important;
  color: #c5a059 !important;
  margin-bottom: 8px !important;
}

.sp-menu-detail-text,
.sp-menu-detail-text a {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 12px !important;
  line-height: 1.6 !important;
  color: #8c8983 !important;
  text-decoration: none !important;
  margin: 0 !important;
  transition: color 0.25s ease !important;
}

.sp-menu-detail-text a:hover {
  color: #ffffff !important;
}

.sp-menu-lang-row {
  display: flex !important;
  align-items: center !important;
  gap: 8px !important;
  font-size: 12px !important;
}

.sp-menu-lang {
  color: #8c8983 !important;
  text-decoration: none !important;
  font-weight: 500 !important;
  transition: color 0.25s ease !important;
}

.sp-menu-lang.is-active {
  color: #ffffff !important;
  font-weight: 600 !important;
}

.sp-menu-lang:hover {
  color: #c5a059 !important;
}

.sp-menu-lang-divider {
  color: rgba(255, 255, 255, 0.2) !important;
}

.sp-menu-preview-col {
  width: 50% !important;
  height: 100% !important;
  padding: clamp(20px, 3vh, 36px) clamp(24px, 4vw, 50px) !important;
  box-sizing: border-box !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
}

.sp-menu-preview-stage {
  position: relative !important;
  width: 100% !important;
  height: 100% !important;
  max-height: 640px !important;
  border-radius: 4px !important;
  overflow: hidden !important;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.6) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.sp-preview-panel {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  opacity: 0 !important;
  visibility: hidden !important;
  clip-path: inset(0 0 100% 0) !important;
  transition: opacity 0.45s cubic-bezier(0.25, 1, 0.5, 1), clip-path 0.55s cubic-bezier(0.25, 1, 0.5, 1), visibility 0.45s !important;
  overflow: hidden !important;
}

.sp-preview-panel.is-active {
  opacity: 1 !important;
  visibility: visible !important;
  clip-path: inset(0 0 0% 0) !important;
  z-index: 2 !important;
}

.sp-preview-img-wrap {
  position: relative !important;
  width: 100% !important;
  height: 100% !important;
  overflow: hidden !important;
}

.sp-preview-img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  transform: scale(1.04) !important;
  transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1) !important;
  will-change: transform !important;
}

.sp-preview-panel.is-active .sp-preview-img {
  transform: scale(1.0) !important;
}

.sp-preview-overlay {
  position: absolute !important;
  inset: 0 !important;
  background: linear-gradient(0deg, rgba(18, 19, 22, 0.88) 0%, rgba(18, 19, 22, 0.2) 55%, rgba(18, 19, 22, 0.1) 100%) !important;
  pointer-events: none !important;
}

.sp-preview-caption {
  position: absolute !important;
  bottom: 0 !important;
  left: 0 !important;
  right: 0 !important;
  padding: 32px 36px !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 8px !important;
  z-index: 3 !important;
}

.sp-preview-badge {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  font-size: 10px !important;
  font-weight: 600 !important;
  letter-spacing: 0.22em !important;
  text-transform: uppercase !important;
  color: #c5a059 !important;
}

.sp-preview-title {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif !important;
  font-size: clamp(18px, 1.8vw, 24px) !important;
  font-weight: 300 !important;
  color: #ffffff !important;
  letter-spacing: -0.01em !important;
  line-height: 1.3 !important;
}

@media (max-width: 960px) {
  .sp-menu-preview-col {
    display: none !important;
  }
  .sp-menu-nav-col {
    width: 100% !important;
    border-right: none !important;
  }
  .sp-menu-footer-details {
    grid-template-columns: 1fr !important;
    gap: 16px !important;
  }
}

/* ==========================================================================
   ORIGINAL SILVERPINE WEBSITE FOOTER
   ========================================================================== */
.sp-original-footer {
  background-color: #121316 !important;
  color: #c2bfb9 !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
  padding: 80px 0 36px 0 !important;
  border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
  position: relative !important;
  z-index: 10 !important;
}

.sp-original-footer .sp-footer-container {
  max-width: 1400px !important;
  margin: 0 auto !important;
  padding: 0 clamp(24px, 5vw, 60px) !important;
  box-sizing: border-box !important;
}

.sp-original-footer .sp-footer-grid {
  display: grid !important;
  grid-template-columns: 2fr 1fr 1fr 1.5fr !important;
  gap: clamp(24px, 4vw, 60px) !important;
  padding-bottom: 60px !important;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.sp-footer-brand-col {
  display: flex !important;
  flex-direction: column !important;
  align-items: flex-start !important;
  gap: 24px !important;
}

.sp-footer-logo-img {
  width: 180px !important;
  height: auto !important;
  display: block !important;
  filter: brightness(1.2) !important;
}

.sp-footer-brand-desc {
  font-size: 14px !important;
  line-height: 1.7 !important;
  color: #8c8983 !important;
  max-width: 320px !important;
  margin: 0 !important;
}

.sp-footer-social-row {
  display: flex !important;
  gap: 12px !important;
}

.sp-footer-social-link {
  width: 40px !important;
  height: 40px !important;
  border-radius: 50% !important;
  border: 1px solid rgba(255, 255, 255, 0.15) !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  color: #e5e2dc !important;
  text-decoration: none !important;
  transition: all 0.3s ease !important;
}

.sp-footer-social-link:hover {
  background-color: #c5a059 !important;
  border-color: #c5a059 !important;
  color: #ffffff !important;
  transform: translateY(-2px) !important;
}

.sp-footer-col h3 {
  font-family: "Ivy Mode", "IvyMode-Light", Didot, Georgia, serif !important;
  font-size: 15px !important;
  font-weight: 400 !important;
  letter-spacing: 0.15em !important;
  text-transform: uppercase !important;
  color: #c5a059 !important;
  margin: 0 0 24px 0 !important;
}

.sp-footer-nav-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
}

.sp-footer-nav-list a {
  font-size: 14px !important;
  color: #a8a59f !important;
  text-decoration: none !important;
  transition: color 0.25s ease, transform 0.25s ease !important;
  display: inline-block !important;
}

.sp-footer-nav-list a:hover {
  color: #ffffff !important;
  transform: translateX(4px) !important;
}

.sp-footer-address-block p {
  font-size: 14px !important;
  line-height: 1.7 !important;
  color: #a8a59f !important;
  margin: 0 0 16px 0 !important;
}

.sp-footer-address-block a {
  color: #a8a59f !important;
  text-decoration: none !important;
  transition: color 0.25s ease !important;
}

.sp-footer-address-block a:hover {
  color: #c5a059 !important;
}

.sp-footer-bottom-bar {
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  padding-top: 32px !important;
  font-size: 13px !important;
  color: #6d6b66 !important;
}

.sp-footer-bottom-bar a {
  color: #8c8983 !important;
  text-decoration: none !important;
  transition: color 0.25s ease !important;
}

.sp-footer-bottom-bar a:hover {
  color: #ffffff !important;
}

.sp-footer-legal-links {
  display: flex !important;
  gap: 24px !important;
}

@media (max-width: 900px) {
  .sp-original-footer .sp-footer-grid {
    grid-template-columns: 1fr 1fr !important;
  }
}

@media (max-width: 600px) {
  .sp-original-footer .sp-footer-grid {
    grid-template-columns: 1fr !important;
    gap: 36px !important;
  }
  .sp-footer-bottom-bar {
    flex-direction: column !important;
    gap: 16px !important;
    text-align: center !important;
  }
}
</style>

<script id="sp-v3-menu-script">
document.addEventListener('DOMContentLoaded', function () {
  const menuModal = document.getElementById('sp-offscreen-menu');
  const closeBtn = document.getElementById('sp-menu-close-btn');
  const toggleBtns = document.querySelectorAll('.sp-menu-toggle, .menu-toggle, .menu-icon, .et_pb_code_0_tb_header');
  const navItems = document.querySelectorAll('.sp-menu-nav-item');
  const previewPanels = document.querySelectorAll('.sp-preview-panel');
  const previewStage = document.querySelector('.sp-menu-preview-stage');

  if (!menuModal) return;

  function openMenu() {
    menuModal.classList.add('is-open');
    menuModal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('sp-menu-locked');
  }

  function closeMenu() {
    menuModal.classList.remove('is-open');
    menuModal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('sp-menu-locked');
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

  const backdrop = menuModal.querySelector('.sp-menu-backdrop');
  if (backdrop) {
    backdrop.addEventListener('click', closeMenu);
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && menuModal.classList.contains('is-open')) {
      closeMenu();
    }
  });

  navItems.forEach(function (item) {
    item.addEventListener('mouseenter', function () {
      const idx = this.getAttribute('data-index');
      
      navItems.forEach(function (it) { it.classList.remove('is-active'); });
      this.classList.add('is-active');

      previewPanels.forEach(function (panel) {
        if (panel.getAttribute('data-index') === idx) {
          panel.classList.add('is-active');
        } else {
          panel.classList.remove('is-active');
        }
      });
    });
  });

  if (previewStage) {
    window.addEventListener('mousemove', function (e) {
      if (!menuModal.classList.contains('is-open')) return;
      const x = (e.clientX / window.innerWidth - 0.5) * 16;
      const y = (e.clientY / window.innerHeight - 0.5) * 16;
      const activeImg = menuModal.querySelector('.sp-preview-panel.is-active .sp-preview-img');
      if (activeImg) {
        activeImg.style.transform = 'scale(1.04) translate(' + x + 'px, ' + y + 'px)';
      }
    });
  }
});
</script>
"""

for page in pages:
    if not os.path.exists(page):
        continue
    with open(page, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Clean Abu Dhabi / Lenval
    html = html.replace('Abu Dhabi', 'Switzerland')
    html = html.replace('abu dhabi', 'switzerland')
    html = html.replace('Lenval Properties', 'Silverpine')
    html = html.replace('Lenval', 'Silverpine')

    # 2. Replace offcanvas menu in header
    m_menu = re.search(r'(<div class=\"et_pb_section_1_tb_header et_pb_section.*?)(</header>)', html, re.DOTALL)
    if m_menu:
        html = html[:m_menu.start(1)] + springs_menu_html + html[m_menu.start(2):]

    # 3. Replace footer
    m_foot = re.search(r'(<footer class=\"et-l et-l--footer sp-lenval-footer\".*?</footer>)', html, re.DOTALL)
    if m_foot:
        html = html[:m_foot.start(1)] + original_footer_html + html[m_foot.end(1):]

    # 4. Inject styles and scripts before </body> if not present
    if 'sp-v3-subpage-styles' not in html and 'sp-v3-custom-styles' not in html:
        html = html.replace('</body>', subpage_css_js + '\n</body>')

    with open(page, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Upgraded {page}')

print('All pages upgraded successfully.')
