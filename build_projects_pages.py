import re
import os

# Import shared Springs 5-item Off-Screen Menu, authentic Silverpine Footer, and shared CSS/JS
with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    v3_code = f.read()

from build_legacy_v3 import springs_menu_html, original_footer_html

menu_css_start = v3_code.find("/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU")
footer_css_end = v3_code.find("</style>", menu_css_start)
shared_menu_footer_css = v3_code[menu_css_start:footer_css_end]

js_start = v3_code.find('<script id="sp-v3-menu-script">')
js_end = v3_code.find('</script>', js_start) + len('</script>')
shared_menu_js = v3_code[js_start:js_end]

# =============================================================================
# SHARED ARCHITECTURAL DESIGN SYSTEM CSS (Matching about-us.html exactly)
# =============================================================================
BASE_SYSTEM_CSS = f"""
    @font-face {{
      font-family: 'Ivy Mode';
      src: url('assets/fonts/ivymode.woff2') format('woff2');
      font-weight: 100 900;
      font-style: normal;
      font-display: swap;
    }}

    :root {{
      --sp-white: #ffffff;
      --sp-ivory: #f6f4ee;
      --sp-offwhite: #f7f6f2;
      --sp-charcoal: #141518;
      --sp-ink: #1c1c1a;
      --sp-muted: #4b4944;
      --sp-subtle: #8a847b;
      --sp-hairline: #ded9d0;
      --sp-gold: #c5a059;
      --font-display: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif;
      --font-body: "Montserrat", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }}

    *, *::before, *::after {{ box-sizing: border-box; }}

    html {{
      scroll-behavior: smooth;
      background-color: var(--sp-white);
      color: var(--sp-ink);
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
    }}

    body {{
      margin: 0;
      padding: 0;
      font-family: var(--font-body);
      font-weight: 300;
      color: var(--sp-ink);
      background-color: var(--sp-white);
      overflow-x: hidden;
    }}

    img {{ max-width: 100%; display: block; }}

    /* Floating Adaptive Header (Identical to about-us.html) */
    .sp-site-header {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      z-index: 9000;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 24px clamp(24px, 4vw, 56px);
      transition: background-color 0.4s ease, padding 0.4s ease, border-color 0.4s ease;
      border-bottom: 1px solid transparent;
    }}

    .sp-site-header.is-scrolled {{
      background-color: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      padding: 16px clamp(24px, 4vw, 56px);
      border-bottom-color: rgba(28, 28, 26, 0.08);
    }}

    .sp-site-header.is-on-dark {{
      background-color: transparent;
      backdrop-filter: none;
      -webkit-backdrop-filter: none;
      border-bottom-color: transparent;
    }}

    .sp-site-header.is-scrolled.is-on-dark {{
      background-color: rgba(20, 21, 24, 0.86);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border-bottom-color: rgba(255, 255, 255, 0.08);
    }}

    .sp-header-logo {{ display: inline-flex; align-items: center; text-decoration: none; }}
    .sp-header-logo img {{ height: 23px; width: auto; filter: brightness(0); transition: filter 0.35s ease; }}
    .sp-site-header.is-on-dark .sp-header-logo img {{ filter: brightness(1.15); }}

    .sp-header-right {{ display: flex; align-items: center; gap: 28px; }}
    .sp-lang-switcher {{ display: inline-flex; align-items: center; gap: 8px; user-select: none; }}
    .sp-lang-link {{
      font-family: var(--font-body);
      font-size: 12px;
      font-weight: 500;
      letter-spacing: 0.14em;
      text-decoration: none;
      color: var(--sp-ink);
      opacity: 0.48;
      transition: opacity 0.25s ease, color 0.35s ease;
    }}
    .sp-lang-link:hover, .sp-lang-link.is-active {{ opacity: 1; font-weight: 600; }}
    .sp-lang-divider {{ font-size: 11px; color: var(--sp-ink); opacity: 0.28; transition: color 0.35s ease; }}
    .sp-site-header.is-on-dark .sp-lang-link,
    .sp-site-header.is-on-dark .sp-lang-divider {{ color: #ffffff; }}

    .sp-menu-toggle {{
      background: transparent;
      border: none;
      padding: 6px 0;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      color: var(--sp-ink);
      transition: color 0.35s ease, opacity 0.25s ease;
    }}
    .sp-menu-toggle:hover {{ opacity: 0.65; }}
    .sp-site-header.is-on-dark .sp-menu-toggle {{ color: #ffffff; }}
    .sp-menu-toggle svg {{ width: 32px; height: 12px; display: block; }}

    /* Unified Image 3 Editorial Button System (LABEL     ↗ / LINE) */
    .sp-proj-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: space-between;
      min-width: 175px;
      gap: 36px;
      padding: 8px 0 9px 0;
      border: none;
      border-bottom: 1px solid rgba(28, 28, 26, 0.38);
      border-radius: 0;
      background: transparent;
      font-family: var(--font-body);
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #1c1c1a;
      text-decoration: none;
      line-height: 1.25;
      position: relative;
      cursor: pointer;
      transition: color 0.35s ease, border-color 0.35s ease;
    }}
    .sp-proj-btn::after {{
      content: '';
      position: absolute;
      bottom: -1px;
      left: 0;
      width: 0;
      height: 1.5px;
      background-color: #1c1c1a;
      transition: width 0.38s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}
    .sp-proj-btn:hover::after {{ width: 100%; }}
    .sp-proj-btn span.arr {{
      display: inline-block;
      font-size: 13px;
      font-weight: 400;
      color: #1c1c1a;
      line-height: 1;
      transition: transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99), color 0.35s ease;
    }}
    .sp-proj-btn:hover span.arr {{ transform: translate(3px, -3px); color: #000000; }}

    .sp-proj-btn--light,
    .sp-menu-top-contact {{
      color: #f7f6f4 !important;
      border-bottom: 1px solid rgba(255, 255, 255, 0.45) !important;
      background: transparent !important;
      border-top: none !important;
      border-left: none !important;
      border-right: none !important;
      border-radius: 0 !important;
      padding: 8px 0 9px 0 !important;
      backdrop-filter: none !important;
      -webkit-backdrop-filter: none !important;
    }}
    .sp-proj-btn--light::after, .sp-menu-top-contact::after {{ background-color: #ffffff !important; }}
    .sp-proj-btn--light:hover, .sp-menu-top-contact:hover {{ color: #ffffff !important; background: transparent !important; }}
    .sp-proj-btn--light span.arr, .sp-menu-top-contact span.arr {{ color: #ffffff !important; }}
    .sp-proj-btn--light:hover span.arr, .sp-menu-top-contact:hover span.arr {{ color: #ffffff !important; transform: translate(3px, -3px) !important; }}

    .sp-reveal {{
      opacity: 0;
      transform: translateY(22px);
      transition: opacity 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99),
                  transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}
    .sp-reveal.is-visible {{ opacity: 1; transform: translateY(0); }}

    .sp-container {{
      width: 100%;
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 clamp(24px, 4vw, 56px);
    }}

    .sp-eyebrow {{
      display: inline-block;
      font-family: var(--font-body);
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    /* Shared Architectural Editorial Hero (Matching about-us.html) */
    .sp-page-hero {{
      position: relative;
      width: 100%;
      height: 100vh;
      min-height: 700px;
      background-color: var(--sp-charcoal);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 108px clamp(24px, 3.8vw, 52px) 28px;
      overflow: hidden;
      color: #ffffff;
    }}

    .sp-hero-media-bg {{
      position: absolute;
      inset: 0;
      z-index: 1;
      overflow: hidden;
    }}

    .sp-hero-media-bg img,
    .sp-hero-media-bg video {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
    }}

    .sp-hero-media-scrim {{
      position: absolute;
      inset: 0;
      background:
        linear-gradient(180deg, rgba(16, 18, 22, 0.54) 0%, rgba(16, 18, 22, 0.26) 45%, rgba(16, 18, 22, 0.64) 100%),
        radial-gradient(ellipse at center, rgba(16, 18, 22, 0.22) 0%, rgba(16, 18, 22, 0.05) 70%);
    }}

    .sp-hero-geo-lines {{
      position: absolute;
      inset: 0;
      z-index: 2;
      pointer-events: none;
    }}
    .sp-hero-geo-lines svg {{ width: 100%; height: 100%; display: block; }}

    .sp-hero-top-row {{
      position: relative;
      z-index: 5;
      width: 100%;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 32px;
    }}

    .sp-hero-breadcrumb {{
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.85);
      display: inline-flex;
      align-items: center;
      gap: 10px;
    }}
    .sp-hero-breadcrumb a {{
      color: rgba(255, 255, 255, 0.65);
      text-decoration: none;
      transition: color 0.25s ease;
    }}
    .sp-hero-breadcrumb a:hover {{ color: #ffffff; }}

    .sp-hero-top-copy {{
      font-size: clamp(12.5px, 0.95vw, 14px);
      line-height: 1.62;
      color: rgba(255, 255, 255, 0.92);
      margin: 0;
      max-width: 360px;
      margin-right: clamp(0px, 5vw, 70px);
      font-weight: 400;
      text-shadow: 0 1px 12px rgba(0, 0, 0, 0.3);
    }}

    .sp-hero-status-pill {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-size: 10.5px;
      font-weight: 600;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: #ffffff;
      padding: 8px 16px;
      border: 1px solid rgba(255, 255, 255, 0.34);
      background: rgba(18, 19, 22, 0.32);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
    }}

    .sp-status-dot {{
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background-color: var(--sp-gold);
      display: inline-block;
    }}
    .sp-status-dot--sold {{ background-color: rgba(255, 255, 255, 0.55); }}

    .sp-hero-center-block {{
      position: relative;
      z-index: 5;
      margin: auto;
      text-align: center;
      max-width: 980px;
    }}

    .sp-hero-center-kicker {{
      display: block;
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.82);
      margin-bottom: 18px;
      text-shadow: 0 1px 10px rgba(0, 0, 0, 0.3);
    }}

    .sp-hero-center-title {{
      font-family: var(--font-display);
      font-size: clamp(46px, 6.2vw, 92px);
      font-weight: 300;
      line-height: 0.94;
      letter-spacing: -0.02em;
      color: #ffffff;
      margin: 0;
      text-shadow: 0 4px 32px rgba(0, 0, 0, 0.34);
    }}

    .sp-hero-bottom-row {{
      position: relative;
      z-index: 5;
      width: 100%;
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 24px;
    }}

    .sp-scroll-explore-link {{
      font-size: 10.5px;
      font-weight: 600;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.9);
      text-decoration: none;
      transition: opacity 0.25s ease;
    }}
    .sp-scroll-explore-link:hover {{ opacity: 0.6; }}

    /* Full-Bleed Inquiry / Register Your Interest Closer */
    .sp-inquiry-closer {{
      position: relative;
      width: 100%;
      padding: clamp(92px, 11vh, 144px) 0;
      background-color: var(--sp-charcoal);
      color: #ffffff;
      overflow: hidden;
    }}
    .sp-inquiry-bg {{
      position: absolute;
      inset: 0;
      z-index: 1;
    }}
    .sp-inquiry-bg img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}
    .sp-inquiry-scrim {{
      position: absolute;
      inset: 0;
      z-index: 2;
      background: linear-gradient(180deg, rgba(18, 19, 22, 0.72) 0%, rgba(18, 19, 22, 0.66) 50%, rgba(18, 19, 22, 0.86) 100%);
    }}
    .sp-inquiry-grid {{
      position: relative;
      z-index: 5;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: clamp(40px, 6vw, 96px);
      align-items: start;
    }}
    .sp-inquiry-title {{
      font-family: var(--font-display);
      font-size: clamp(34px, 4vw, 56px);
      font-weight: 300;
      line-height: 1.08;
      letter-spacing: -0.015em;
      color: #ffffff;
      margin: 16px 0 24px 0;
    }}
    .sp-inquiry-copy {{
      font-size: 14.5px;
      line-height: 1.8;
      color: rgba(247, 246, 244, 0.82);
      max-width: 440px;
      margin: 0;
    }}
    .sp-inquiry-form {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 22px 24px;
    }}
    .sp-field-full {{ grid-column: 1 / -1; }}
    .sp-field label {{
      display: block;
      font-size: 10px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.62);
      margin-bottom: 8px;
    }}
    .sp-field input,
    .sp-field textarea {{
      width: 100%;
      background: transparent;
      border: none;
      border-bottom: 1px solid rgba(255, 255, 255, 0.28);
      padding: 10px 0;
      color: #ffffff;
      font-family: var(--font-body);
      font-size: 14px;
      font-weight: 300;
      outline: none;
      transition: border-color 0.3s ease;
    }}
    .sp-field input:focus,
    .sp-field textarea:focus {{
      border-bottom-color: #ffffff;
    }}
    .sp-field textarea {{ resize: vertical; min-height: 76px; }}
    .sp-consent-row {{
      grid-column: 1 / -1;
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 12px;
      color: rgba(255, 255, 255, 0.72);
    }}
    .sp-consent-row a {{ color: #ffffff; text-decoration: underline; }}
    .sp-form-success {{
      display: none;
      grid-column: 1 / -1;
      padding: 18px 22px;
      border: 1px solid rgba(197, 160, 89, 0.55);
      background: rgba(18, 19, 22, 0.65);
      color: #f7f6f4;
      font-size: 13.5px;
      line-height: 1.65;
    }}
    .sp-form-success.is-shown {{ display: block; }}

    @media (max-width: 900px) {{
      .sp-hero-top-row {{ flex-direction: column; gap: 16px; }}
      .sp-hero-top-copy {{ margin-right: 0; }}
      .sp-inquiry-grid, .sp-inquiry-form {{ grid-template-columns: 1fr; }}
    }}

    {shared_menu_footer_css}
"""

def make_header(lang_path):
    return f"""
  <header class="sp-site-header is-on-dark" id="spSiteHeader">
    <a href="index.html" class="sp-header-logo" aria-label="Silverpine Home">
      <img src="assets/images/Silverpine-logo.webp" alt="Silverpine Logo" />
    </a>
    <div class="sp-header-right">
      <div class="sp-lang-switcher" aria-label="Language selection">
        <span class="sp-lang-link is-active">EN</span>
        <span class="sp-lang-divider">|</span>
        <a href="fr/{lang_path}" class="sp-lang-link" title="Français">FR</a>
        <span class="sp-lang-divider">|</span>
        <a href="de/{lang_path}" class="sp-lang-link" title="Deutsch">DE</a>
      </div>
      <button class="sp-menu-toggle" aria-label="Open menu">
        <svg viewBox="0 0 32 12" fill="none" stroke="currentColor" stroke-width="1.35">
          <line x1="1" y1="2" x2="31" y2="2" />
          <line x1="1" y1="10" x2="31" y2="10" />
        </svg>
      </button>
    </div>
  </header>
  {springs_menu_html}
"""

SHARED_PAGE_JS = f"""
  {shared_menu_js}
  <script>
    document.addEventListener('DOMContentLoaded', function () {{
      // Scroll reveal
      const revealEls = document.querySelectorAll('.sp-reveal');
      if ('IntersectionObserver' in window) {{
        const obs = new IntersectionObserver(function (entries) {{
          entries.forEach(function (entry) {{
            if (entry.isIntersecting) {{
              entry.target.classList.add('is-visible');
              obs.unobserve(entry.target);
            }}
          }});
        }}, {{ threshold: 0.08, rootMargin: '0px 0px -24px 0px' }});
        revealEls.forEach(function (el) {{ obs.observe(el); }});
      }} else {{
        revealEls.forEach(function (el) {{ el.classList.add('is-visible'); }});
      }}

      // Adaptive Header
      const header = document.getElementById('spSiteHeader');
      const darkSections = document.querySelectorAll('[data-header-theme="dark"]');
      function updateHeader() {{
        if (!header) return;
        header.classList.toggle('is-scrolled', window.scrollY > 40);
        let onDark = false;
        darkSections.forEach(function (sec) {{
          const r = sec.getBoundingClientRect();
          if (r.top <= 48 && r.bottom >= 48) onDark = true;
        }});
        header.classList.toggle('is-on-dark', onDark);
      }}
      window.addEventListener('scroll', updateHeader, {{ passive: true }});
      updateHeader();

      // Inquiry form interactive feedback
      const form = document.getElementById('spInquiryForm');
      const successBox = document.getElementById('spFormSuccess');
      if (form && successBox) {{
        form.addEventListener('submit', function (e) {{
          e.preventDefault();
          successBox.classList.add('is-shown');
          form.reset();
        }});
      }}
    }});
  </script>
"""


# =============================================================================
# 1. BUILD our-projects.html (SORTED BY STATUS: IN PROGRESS -> COMING SOON -> COMPLETED)
# =============================================================================
our_projects_css = """
    /* Sticky Status Filter Bar */
    .sp-status-bar-wrap {
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
      position: sticky;
      top: 56px;
      z-index: 40;
    }

    .sp-status-bar {
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 clamp(24px, 4vw, 56px);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
      flex-wrap: wrap;
    }

    .sp-status-tabs {
      display: flex;
      align-items: center;
      gap: clamp(18px, 3vw, 42px);
      overflow-x: auto;
    }

    .sp-status-tab {
      background: transparent;
      border: none;
      border-bottom: 2px solid transparent;
      padding: 20px 0;
      font-family: var(--font-body);
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      cursor: pointer;
      white-space: nowrap;
      transition: color 0.3s ease, border-color 0.3s ease;
    }

    .sp-status-tab:hover { color: var(--sp-ink); }
    .sp-status-tab.is-active {
      color: var(--sp-ink);
      border-bottom-color: var(--sp-ink);
    }

    .sp-status-count {
      font-size: 10px;
      opacity: 0.55;
      margin-left: 6px;
    }

    /* Status-Grouped Project Sections with Zero-Gap Continuous Vertical Hairlines */
    .sp-status-group {
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
      transition: opacity 0.35s ease;
    }
    .sp-status-group:nth-of-type(even) {
      background-color: var(--sp-ivory);
    }
    .sp-status-group.is-hidden { display: none; }

    .sp-status-group-frame {
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 clamp(24px, 4vw, 56px);
    }

    .sp-status-group-inner {
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
    }

    .sp-status-group-head {
      display: grid;
      grid-template-columns: 1fr 1fr;
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-status-group-head-left {
      padding: clamp(48px, 6vh, 72px) clamp(24px, 3.2vw, 44px) clamp(28px, 3.5vh, 40px);
      border-right: 1px solid var(--sp-hairline);
    }

    .sp-status-group-head-right {
      padding: clamp(48px, 6vh, 72px) clamp(24px, 3.2vw, 44px) clamp(28px, 3.5vh, 40px);
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
    }

    .sp-status-group-title {
      font-family: var(--font-display);
      font-size: clamp(32px, 3.6vw, 52px);
      font-weight: 300;
      line-height: 1.04;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 10px 0 0 0;
    }

    .sp-status-group-note {
      font-size: 13.5px;
      line-height: 1.7;
      color: var(--sp-muted);
      max-width: 380px;
      margin: 0;
    }

    /* Individual Project Architectural Split Row (Continuous center vertical line, zero gaps!) */
    .sp-project-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      border-bottom: 1px solid var(--sp-hairline);
    }
    .sp-project-row:last-child { border-bottom: none; }

    .sp-project-row-media {
      padding: clamp(32px, 4vw, 52px) clamp(24px, 3.2vw, 44px);
      border-right: 1px solid var(--sp-hairline);
    }

    .sp-project-row-info {
      padding: clamp(32px, 4vw, 52px) clamp(24px, 3.2vw, 44px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .sp-project-img-box {
      display: block;
      position: relative;
      width: 100%;
      aspect-ratio: 16 / 11;
      overflow: hidden;
      background-color: #e9e6df;
    }

    .sp-project-img-box img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.9s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }

    .sp-project-row:hover .sp-project-img-box img {
      transform: scale(1.04);
    }

    .sp-project-meta-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 24px;
      flex-wrap: wrap;
    }

    .sp-project-loc {
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }

    .sp-project-badge {
      font-size: 10px;
      font-weight: 600;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      padding: 6px 12px;
      border: 1px solid var(--sp-hairline);
      color: var(--sp-ink);
      background-color: rgba(255, 255, 255, 0.7);
    }
    .sp-project-badge--active {
      border-color: var(--sp-gold);
      color: #8c6d32;
    }

    .sp-project-name {
      font-family: var(--font-display);
      font-size: clamp(30px, 3.1vw, 46px);
      font-weight: 300;
      line-height: 1.08;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 0 0 18px 0;
    }

    .sp-project-name a {
      color: inherit;
      text-decoration: none;
    }

    .sp-project-desc {
      font-size: 14.5px;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0 0 28px 0;
      max-width: 490px;
    }

    .sp-project-specs {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
      padding: 20px 0;
      border-top: 1px solid var(--sp-hairline);
      border-bottom: 1px solid var(--sp-hairline);
      margin-bottom: 30px;
    }

    .sp-spec-lbl {
      display: block;
      font-size: 9.5px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 6px;
    }

    .sp-spec-val {
      font-family: var(--font-display);
      font-size: 19px;
      font-weight: 300;
      color: var(--sp-ink);
    }

    /* "Our Projects Reflect" — 4-Column Unbroken Edge-to-Edge Vertical Line Grid */
    .sp-reflect-section {
      background-color: var(--sp-white);
      padding: 0;
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-reflect-head-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-reflect-head-cell {
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(64px, 8vh, 96px) clamp(20px, 2.4vw, 32px) clamp(32px, 4vh, 48px);
    }
    .sp-reflect-head-cell:last-child { border-right: 1px solid var(--sp-hairline); }

    .sp-reflect-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
    }

    .sp-reflect-card {
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(32px, 4vh, 48px) clamp(20px, 2.4vw, 32px) clamp(64px, 8vh, 96px);
      display: flex;
      flex-direction: column;
      gap: 16px;
      transition: background-color 0.35s ease;
    }
    .sp-reflect-card:last-child { border-right: 1px solid var(--sp-hairline); }
    .sp-reflect-card:hover { background-color: rgba(246, 244, 238, 0.7); }

    .sp-reflect-num {
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.22em;
      color: var(--sp-gold);
    }

    .sp-reflect-name {
      font-family: var(--font-display);
      font-size: 25px;
      font-weight: 300;
      line-height: 1.15;
      color: var(--sp-ink);
      margin: 0;
    }

    .sp-reflect-desc {
      font-size: 13.5px;
      line-height: 1.78;
      color: var(--sp-muted);
      margin: 0;
    }

    @media (max-width: 1024px) {
      .sp-status-group-head,
      .sp-project-row {
        grid-template-columns: 1fr;
      }
      .sp-status-group-head-left,
      .sp-project-row-media {
        border-right: none;
        border-bottom: 1px solid var(--sp-hairline);
      }
      .sp-reflect-head-grid,
      .sp-reflect-grid {
        grid-template-columns: repeat(2, 1fr);
      }
      .sp-reflect-head-cell:nth-child(2),
      .sp-reflect-card:nth-child(2) { border-right: 1px solid var(--sp-hairline); }
      .sp-reflect-card:nth-child(1),
      .sp-reflect-card:nth-child(2) { border-bottom: 1px solid var(--sp-hairline); }
    }

    @media (max-width: 680px) {
      .sp-project-specs,
      .sp-reflect-head-grid,
      .sp-reflect-grid {
        grid-template-columns: 1fr;
      }
      .sp-reflect-head-cell:nth-child(n+2) { display: none; }
      .sp-reflect-head-cell:first-child { border-right: 1px solid var(--sp-hairline); }
      .sp-reflect-card {
        border-right: 1px solid var(--sp-hairline);
        border-bottom: 1px solid var(--sp-hairline);
      }
      .sp-reflect-card:last-child { border-bottom: none; }
    }
"""

our_projects_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Our Projects | Silverpine — Swiss Architectural Residences</title>
  <meta name="description" content="Explore Silverpine's portfolio of luxury residential developments across Canton de Vaud and Switzerland — sorted by status: In Progress, Coming Soon, and Completed." />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="https://silverpine.ch/our-projects.html" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Our Projects | Silverpine" />
  <meta property="og:description" content="Prestigious Swiss residential developments in Trélex, Nyon, Givrins, Tannay, and Coinsins." />
  <meta property="og:image" content="assets/images/silverpine-open-graph.jpg" />
  <link rel="icon" type="image/jpeg" sizes="32x32" href="assets/images/cropped-silverpine-favicon-32x32.jpg" />
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/cropped-silverpine-favicon-180x180.jpg" />
  <link rel="stylesheet" href="https://use.typekit.net/ocw6jkq.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet" />
  <style>
    {BASE_SYSTEM_CSS}
    {our_projects_css}
  </style>
</head>
<body>
  {make_header("our-projects.html")}

  <main>
    <!-- SECTION 1: ORIGINAL SILVERPINE.CH HERO IMAGE + ABOUT-US ARCHITECTURAL FRAMING -->
    <section class="sp-page-hero" id="projects-hero" data-header-theme="dark">
      <div class="sp-hero-media-bg" aria-hidden="true">
        <img src="assets/images/projects-img.webp" alt="Silverpine Swiss Architectural Interior" fetchpriority="high" />
        <div class="sp-hero-media-scrim"></div>
      </div>
      <div class="sp-hero-geo-lines" aria-hidden="true">
        <svg viewBox="0 0 1440 900" preserveAspectRatio="none" fill="none">
          <line x1="720" y1="0" x2="720" y2="900" stroke="rgba(255,255,255,0.16)" stroke-width="1" />
          <line x1="0" y1="900" x2="680" y2="0" stroke="rgba(255,255,255,0.12)" stroke-width="1" />
          <line x1="720" y1="900" x2="1440" y2="0" stroke="rgba(255,255,255,0.12)" stroke-width="1" />
        </svg>
      </div>

      <div class="sp-hero-top-row">
        <div class="sp-hero-breadcrumb">
          <a href="index.html">Home</a>
          <span>/</span>
          <span>Our Projects</span>
        </div>
        <p class="sp-hero-top-copy">
          Each property is designed with a unique resident in mind, ensuring a refined fit for modern Swiss living across Canton de Vaud and Central Switzerland.
        </p>
      </div>

      <div class="sp-hero-center-block">
        <span class="sp-hero-center-kicker">Silverpine Portfolio</span>
        <h1 class="sp-hero-center-title">Our Projects</h1>
      </div>

      <div class="sp-hero-bottom-row">
        <a href="#portfolio-status" class="sp-scroll-explore-link">Scroll to explore</a>
        <a href="#register-interest" class="sp-proj-btn sp-proj-btn--light">
          <span>Private Inquiry</span>
          <span class="arr">&#8599;</span>
        </a>
      </div>
    </section>

    <!-- STATUS FILTER NAVIGATION BAR -->
    <div class="sp-status-bar-wrap" id="portfolio-status">
      <div class="sp-status-bar">
        <div class="sp-status-tabs" role="tablist" aria-label="Filter projects by status">
          <button class="sp-status-tab is-active" data-status-filter="all" role="tab" aria-selected="true">All Projects <span class="sp-status-count">05</span></button>
          <button class="sp-status-tab" data-status-filter="in-progress" role="tab" aria-selected="false">In Progress <span class="sp-status-count">03</span></button>
          <button class="sp-status-tab" data-status-filter="coming-soon" role="tab" aria-selected="false">Coming Soon <span class="sp-status-count">01</span></button>
          <button class="sp-status-tab" data-status-filter="completed" role="tab" aria-selected="false">Completed <span class="sp-status-count">01</span></button>
        </div>
        <span class="sp-eyebrow">Sorted by Development Status</span>
      </div>
    </div>

    <!-- ==================================================================
         STATUS GROUP 01: IN PROGRESS (3 PROJECTS)
         ================================================================== -->
    <section class="sp-status-group" data-status-group="in-progress">
      <div class="sp-status-group-frame">
        <div class="sp-status-group-inner">
          <div class="sp-status-group-head sp-reveal">
            <div class="sp-status-group-head-left">
              <span class="sp-eyebrow">Status 01 &middot; Active Developments</span>
              <h2 class="sp-status-group-title">In Progress</h2>
            </div>
            <div class="sp-status-group-head-right">
              <p class="sp-status-group-note">Active Swiss residential developments currently under construction or available for private acquisition along Lake Geneva and La C&ocirc;te.</p>
            </div>
          </div>

          <!-- Project 1: Domaine de Bellevue -->
          <article class="sp-project-row sp-reveal">
            <div class="sp-project-row-media">
              <a href="domaine-de-bellevue.html" class="sp-project-img-box">
                <img src="assets/images/Domaine-de-Bellevue-Project.webp" alt="Domaine de Bellevue — Trélex, Switzerland" loading="lazy" />
              </a>
            </div>
            <div class="sp-project-row-info">
              <div>
                <div class="sp-project-meta-top">
                  <span class="sp-project-loc">Tr&eacute;lex (VD) &middot; Switzerland</span>
                  <span class="sp-project-badge sp-project-badge--active">In Progress &middot; 5 Villas Remaining</span>
                </div>
                <h3 class="sp-project-name"><a href="domaine-de-bellevue.html">Domaine de Bellevue</a></h3>
                <p class="sp-project-desc">
                  A collection of eight luxury villas set within an exclusive residential estate in Tr&eacute;lex, each with its own private garden in a lush, peaceful setting close to Geneva.
                </p>
                <div class="sp-project-specs">
                  <div>
                    <span class="sp-spec-lbl">Residences</span>
                    <span class="sp-spec-val">8 Villas</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Living Area</span>
                    <span class="sp-spec-val">From 275 m&sup2;</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Pricing</span>
                    <span class="sp-spec-val">From CHF 2.59M</span>
                  </div>
                </div>
              </div>
              <div>
                <a href="domaine-de-bellevue.html" class="sp-proj-btn">
                  <span>Explore Project</span>
                  <span class="arr">&#8599;</span>
                </a>
              </div>
            </div>
          </article>

          <!-- Project 2: Villas du Vallon -->
          <article class="sp-project-row sp-reveal">
            <div class="sp-project-row-media">
              <a href="villas-de-vallon.html" class="sp-project-img-box">
                <img src="assets/images/Villas-de-Vallon-project.webp" alt="Villas du Vallon — Nyon, Switzerland" loading="lazy" />
              </a>
            </div>
            <div class="sp-project-row-info">
              <div>
                <div class="sp-project-meta-top">
                  <span class="sp-project-loc">Nyon (VD) &middot; Switzerland</span>
                  <span class="sp-project-badge">In Progress &middot; All Villas Sold</span>
                </div>
                <h3 class="sp-project-name"><a href="villas-de-vallon.html">Villas du Vallon</a></h3>
                <p class="sp-project-desc">
                  Blending tranquility with convenience, this project features two luxury villas in the heart of Nyon, set in a beautiful natural setting overlooking a stream within walking distance of Lake Geneva.
                </p>
                <div class="sp-project-specs">
                  <div>
                    <span class="sp-spec-lbl">Residences</span>
                    <span class="sp-spec-val">2 Villas</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Living Area</span>
                    <span class="sp-spec-val">From 265 m&sup2;</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Handover</span>
                    <span class="sp-spec-val">Delivery 2026</span>
                  </div>
                </div>
              </div>
              <div>
                <a href="villas-de-vallon.html" class="sp-proj-btn">
                  <span>Explore Project</span>
                  <span class="arr">&#8599;</span>
                </a>
              </div>
            </div>
          </article>

          <!-- Project 3: Panorama House -->
          <article class="sp-project-row sp-reveal">
            <div class="sp-project-row-media">
              <a href="#register-interest" class="sp-project-img-box">
                <img src="assets/images/Copy-of-Copy-of-Copy-of-Brand-Proposal-3_cropped_processed_by_imagy.png" alt="Panorama House — Givrins, Switzerland" loading="lazy" />
              </a>
            </div>
            <div class="sp-project-row-info">
              <div>
                <div class="sp-project-meta-top">
                  <span class="sp-project-loc">Givrins (VD) &middot; Switzerland</span>
                  <span class="sp-project-badge sp-project-badge--active">In Progress</span>
                </div>
                <h3 class="sp-project-name">Panorama House</h3>
                <p class="sp-project-desc">
                  A thoughtfully reimagined contemporary residence overlooking the tranquil alpine and countryside landscape of Givrins, designed for openness, light, and enduring privacy.
                </p>
                <div class="sp-project-specs">
                  <div>
                    <span class="sp-spec-lbl">Typology</span>
                    <span class="sp-spec-val">Private Villa</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Region</span>
                    <span class="sp-spec-val">La C&ocirc;te, Vaud</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Status</span>
                    <span class="sp-spec-val">In Progress</span>
                  </div>
                </div>
              </div>
              <div>
                <a href="#register-interest" class="sp-proj-btn">
                  <span>Inquire Privately</span>
                  <span class="arr">&#8599;</span>
                </a>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- ==================================================================
         STATUS GROUP 02: COMING SOON (1 PROJECT)
         ================================================================== -->
    <section class="sp-status-group" data-status-group="coming-soon">
      <div class="sp-status-group-frame">
        <div class="sp-status-group-inner">
          <div class="sp-status-group-head sp-reveal">
            <div class="sp-status-group-head-left">
              <span class="sp-eyebrow">Status 02 &middot; Upcoming Releases</span>
              <h2 class="sp-status-group-title">Coming Soon</h2>
            </div>
            <div class="sp-status-group-head-right">
              <p class="sp-status-group-note">Future architectural releases in prime Swiss locations currently in planning and private pre-registration.</p>
            </div>
          </div>

          <!-- Project 4: Clos de Tannay -->
          <article class="sp-project-row sp-reveal">
            <div class="sp-project-row-media">
              <a href="#register-interest" class="sp-project-img-box">
                <img src="assets/images/Clos-de-Tannay-thumb.webp" alt="Clos de Tannay — Tannay, Switzerland" loading="lazy" />
              </a>
            </div>
            <div class="sp-project-row-info">
              <div>
                <div class="sp-project-meta-top">
                  <span class="sp-project-loc">Tannay (VD) &middot; Switzerland</span>
                  <span class="sp-project-badge">Coming Soon</span>
                </div>
                <h3 class="sp-project-name">Clos de Tannay</h3>
                <p class="sp-project-desc">
                  An upcoming boutique residential development nestled in the coveted lakeside village of Tannay, minutes from Geneva and Lake Geneva. Private dossier available upon early registration.
                </p>
                <div class="sp-project-specs">
                  <div>
                    <span class="sp-spec-lbl">Location</span>
                    <span class="sp-spec-val">Tannay, Vaud</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Phase</span>
                    <span class="sp-spec-val">Pre-Launch</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Access</span>
                    <span class="sp-spec-val">Private List</span>
                  </div>
                </div>
              </div>
              <div>
                <a href="#register-interest" class="sp-proj-btn">
                  <span>Register Interest</span>
                  <span class="arr">&#8599;</span>
                </a>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- ==================================================================
         STATUS GROUP 03: COMPLETED (1 PROJECT)
         ================================================================== -->
    <section class="sp-status-group" data-status-group="completed">
      <div class="sp-status-group-frame">
        <div class="sp-status-group-inner">
          <div class="sp-status-group-head sp-reveal">
            <div class="sp-status-group-head-left">
              <span class="sp-eyebrow">Status 03 &middot; Delivered Landmarks</span>
              <h2 class="sp-status-group-title">Completed</h2>
            </div>
            <div class="sp-status-group-head-right">
              <p class="sp-status-group-note">Completed Swiss properties demonstrating our long-term dedication to craftsmanship, restoration, and enduring value.</p>
            </div>
          </div>

          <!-- Project 5: The Manor of Coinsins -->
          <article class="sp-project-row sp-reveal">
            <div class="sp-project-row-media">
              <div class="sp-project-img-box">
                <img src="assets/images/Untitled-design-69.png" alt="The Manor of Coinsins — Coinsins, Switzerland" loading="lazy" />
              </div>
            </div>
            <div class="sp-project-row-info">
              <div>
                <div class="sp-project-meta-top">
                  <span class="sp-project-loc">Coinsins (VD) &middot; Switzerland</span>
                  <span class="sp-project-badge">Completed</span>
                </div>
                <h3 class="sp-project-name">The Manor of Coinsins</h3>
                <p class="sp-project-desc">
                  A beautifully transformed manor surrounded by nearly 30,000 m&sup2; of private parkland, uniting historic Swiss estate character with refined contemporary living.
                </p>
                <div class="sp-project-specs">
                  <div>
                    <span class="sp-spec-lbl">Estate Grounds</span>
                    <span class="sp-spec-val">~30,000 m&sup2;</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Location</span>
                    <span class="sp-spec-val">Coinsins, Vaud</span>
                  </div>
                  <div>
                    <span class="sp-spec-lbl">Status</span>
                    <span class="sp-spec-val">Completed</span>
                  </div>
                </div>
              </div>
              <div>
                <a href="contact-us.html" class="sp-proj-btn">
                  <span>Contact Us</span>
                  <span class="arr">&#8599;</span>
                </a>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- ==================================================================
         SECTION 3: "OUR PROJECTS REFLECT" — 4-COLUMN CONTINUOUS LINE GRID
         ================================================================== -->
    <section class="sp-reflect-section">
      <div class="sp-container">
        <div class="sp-reflect-head-grid sp-reveal">
          <div class="sp-reflect-head-cell" style="grid-column: span 2;">
            <span class="sp-eyebrow">Architectural Standard</span>
            <h2 class="sp-status-group-title" style="margin-top: 12px;">Our Projects Reflect</h2>
          </div>
          <div class="sp-reflect-head-cell" style="grid-column: span 2; display: flex; align-items: flex-end;">
            <p class="sp-status-group-note" style="max-width: 460px;">Every Silverpine residence is conceived around enduring Swiss materials, generous natural light, and direct personal stewardship.</p>
          </div>
        </div>

        <div class="sp-reflect-grid sp-reveal">
          <div class="sp-reflect-card">
            <span class="sp-reflect-num">01</span>
            <h3 class="sp-reflect-name">Collaborative Process</h3>
            <p class="sp-reflect-desc">We work closely with architects, partners, and future owners to shape each project together with clarity and mutual trust.</p>
          </div>
          <div class="sp-reflect-card">
            <span class="sp-reflect-num">02</span>
            <h3 class="sp-reflect-name">Crafted for Modern Living</h3>
            <p class="sp-reflect-desc">Spaces are designed around how families live today, balancing generous light, intuitive flow, and lasting flexibility.</p>
          </div>
          <div class="sp-reflect-card">
            <span class="sp-reflect-num">03</span>
            <h3 class="sp-reflect-name">Quality Materials</h3>
            <p class="sp-reflect-desc">Natural stone, fine timber, and Swiss-engineered glazing are chosen for their durability, performance, and understated character.</p>
          </div>
          <div class="sp-reflect-card">
            <span class="sp-reflect-num">04</span>
            <h3 class="sp-reflect-name">Intentional Design</h3>
            <p class="sp-reflect-desc">Every architectural decision is deliberate, harmonising contemporary form, everyday function, and the surrounding Swiss landscape.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: FULL-BLEED PRIVATE INQUIRY / REGISTER YOUR INTEREST -->
    <section class="sp-inquiry-closer" id="register-interest" data-header-theme="dark">
      <div class="sp-inquiry-bg" aria-hidden="true">
        <img src="assets/images/form-bg.webp" alt="Silverpine Residence Architecture" loading="lazy" />
      </div>
      <div class="sp-inquiry-scrim" aria-hidden="true"></div>
      <div class="sp-container">
        <div class="sp-inquiry-grid sp-reveal">
          <div>
            <span class="sp-eyebrow" style="color: rgba(255,255,255,0.65);">Private Inquiries</span>
            <h2 class="sp-inquiry-title">Register Your<br />Interest</h2>
            <p class="sp-inquiry-copy">
              Receive private dossiers, floor plans, and early access to upcoming Swiss developments. Every inquiry is handled directly and confidentially by our team in Ennetb&uuml;rgen.
            </p>
          </div>
          <form class="sp-inquiry-form" id="spInquiryForm">
            <div class="sp-field">
              <label for="p-fname">First Name</label>
              <input id="p-fname" type="text" required placeholder="Your first name" />
            </div>
            <div class="sp-field">
              <label for="p-lname">Last Name</label>
              <input id="p-lname" type="text" required placeholder="Your last name" />
            </div>
            <div class="sp-field">
              <label for="p-email">Email Address</label>
              <input id="p-email" type="email" required placeholder="name@example.ch" />
            </div>
            <div class="sp-field">
              <label for="p-phone">Telephone</label>
              <input id="p-phone" type="tel" placeholder="+41 ..." />
            </div>
            <div class="sp-field sp-field-full">
              <label for="p-msg">Project of Interest / Message</label>
              <textarea id="p-msg" placeholder="Domaine de Bellevue, Clos de Tannay, or general inquiry..."></textarea>
            </div>
            <div class="sp-consent-row">
              <input type="checkbox" id="p-consent" required />
              <label for="p-consent" style="margin:0; text-transform:none; letter-spacing:0; font-size:12px;">I agree to the <a href="privacy-policy.html">Privacy Policy</a></label>
            </div>
            <div class="sp-field-full">
              <button type="submit" class="sp-proj-btn sp-proj-btn--light">
                <span>Submit Inquiry</span>
                <span class="arr">&#8599;</span>
              </button>
            </div>
            <div class="sp-form-success" id="spFormSuccess">
              Thank you. Your private inquiry has been received &mdash; a member of the Silverpine leadership team will respond directly.
            </div>
          </form>
        </div>
      </div>
    </section>
  </main>

  {original_footer_html}
  {SHARED_PAGE_JS}

  <script>
    document.addEventListener('DOMContentLoaded', function () {{
      const tabs = document.querySelectorAll('.sp-status-tab');
      const groups = document.querySelectorAll('.sp-status-group');
      tabs.forEach(function (tab) {{
        tab.addEventListener('click', function () {{
          const filter = this.getAttribute('data-status-filter');
          tabs.forEach(function (t) {{
            const active = t === tab;
            t.classList.toggle('is-active', active);
            t.setAttribute('aria-selected', active ? 'true' : 'false');
          }});
          groups.forEach(function (g) {{
            if (filter === 'all' || g.getAttribute('data-status-group') === filter) {{
              g.classList.remove('is-hidden');
            }} else {{
              g.classList.add('is-hidden');
            }}
          }});
        }});
      }});
    }});
  </script>
</body>
</html>
"""

with open('our-projects.html', 'w', encoding='utf-8') as f:
    f.write(our_projects_html)
print(f"SUCCESS: Built our-projects.html ({len(our_projects_html)} bytes)")


# =============================================================================
# 2. SHARED PROJECT DETAIL BUILDER (domaine-de-bellevue.html & villas-de-vallon.html)
# =============================================================================
project_detail_css = """
    /* 4-Column Continuous Edge-to-Edge Key Figures Bar */
    .sp-stats-strip {
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-stats-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
    }

    .sp-stat-cell {
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(28px, 3.8vh, 42px) clamp(20px, 2.5vw, 34px);
    }
    .sp-stat-cell:last-child { border-right: 1px solid var(--sp-hairline); }

    .sp-stat-cell-lbl {
      display: block;
      font-size: 10px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 10px;
    }

    .sp-stat-cell-val {
      font-family: var(--font-display);
      font-size: clamp(22px, 2.2vw, 32px);
      font-weight: 300;
      color: var(--sp-ink);
      line-height: 1.1;
    }

    /* Editorial Overview Split (Continuous Center Vertical Hairline, Zero Gaps) */
    .sp-overview-section {
      background-color: var(--sp-ivory);
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-overview-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
    }

    .sp-overview-left {
      padding: clamp(64px, 8vh, 108px) clamp(24px, 3.5vw, 48px);
      border-right: 1px solid var(--sp-hairline);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 32px;
    }

    .sp-overview-right {
      padding: clamp(64px, 8vh, 108px) clamp(24px, 3.5vw, 48px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 36px;
    }

    .sp-overview-title {
      font-family: var(--font-display);
      font-size: clamp(34px, 4vw, 56px);
      font-weight: 300;
      line-height: 1.06;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 14px 0 0 0;
    }

    .sp-overview-copy {
      font-size: 15px;
      line-height: 1.85;
      color: var(--sp-muted);
      margin: 0;
    }

    .sp-overview-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 24px 36px;
      padding-top: 28px;
      border-top: 1px solid var(--sp-hairline);
    }

    /* Curated Architectural Gallery (Click to open Lightbox) */
    .sp-gallery-section {
      background-color: var(--sp-white);
      padding: clamp(80px, 10vh, 128px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-section-head-row {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 24px;
      margin-bottom: clamp(36px, 5vh, 56px);
      flex-wrap: wrap;
    }

    .sp-section-h2 {
      font-family: var(--font-display);
      font-size: clamp(32px, 3.6vw, 50px);
      font-weight: 300;
      line-height: 1.08;
      color: var(--sp-ink);
      margin: 10px 0 0 0;
    }

    .sp-gallery-mosaic {
      display: grid;
      grid-template-columns: repeat(12, 1fr);
      gap: 20px;
    }

    .sp-gal-item {
      position: relative;
      overflow: hidden;
      background-color: #efece6;
      cursor: pointer;
    }

    .sp-gal-item img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }

    .sp-gal-item:hover img { transform: scale(1.035); }

    .sp-gallery-mosaic { grid-auto-rows: clamp(300px, 34vw, 480px); }
    .sp-gal-span-8 { grid-column: span 8; height: 100%; }
    .sp-gal-span-4 { grid-column: span 4; height: 100%; }
    .sp-gal-span-6 { grid-column: span 6; height: 100%; }

    /* 4-Column Continuous Vertical Line Highlights Grid (Zero Gaps!) */
    .sp-highlights-section {
      background-color: var(--sp-ivory);
      border-bottom: 1px solid var(--sp-hairline);
      padding: 0;
    }

    .sp-highlights-section--white {
      background-color: var(--sp-white);
    }

    .sp-hl-head-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-hl-head-cell {
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(64px, 8vh, 96px) clamp(18px, 2.2vw, 30px) clamp(28px, 3.5vh, 42px);
    }
    .sp-hl-head-cell:last-child { border-right: 1px solid var(--sp-hairline); }

    .sp-hl-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
    }

    .sp-hl-card {
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(24px, 3vh, 36px) clamp(18px, 2.2vw, 30px) clamp(64px, 8vh, 96px);
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    .sp-hl-card:last-child { border-right: 1px solid var(--sp-hairline); }

    .sp-hl-img {
      width: 100%;
      aspect-ratio: 4 / 4.8;
      overflow: hidden;
      background-color: #e6e2da;
      margin-bottom: 6px;
    }
    .sp-hl-img img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }
    .sp-hl-card:hover .sp-hl-img img { transform: scale(1.04); }

    .sp-hl-num {
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.22em;
      color: var(--sp-gold);
    }

    .sp-hl-title {
      font-family: var(--font-display);
      font-size: 24px;
      font-weight: 300;
      line-height: 1.16;
      color: var(--sp-ink);
      margin: 0;
    }

    .sp-hl-desc {
      font-size: 13.5px;
      line-height: 1.75;
      color: var(--sp-muted);
      margin: 0;
    }

    /* Location Split & Embedded Interactive Map */
    .sp-location-section {
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
    }

    .sp-location-grid {
      display: grid;
      grid-template-columns: 1fr 1.25fr;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
    }

    .sp-location-info {
      padding: clamp(64px, 8vh, 100px) clamp(24px, 3.2vw, 48px);
      border-right: 1px solid var(--sp-hairline);
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 20px;
    }

    .sp-location-map-wrap {
      min-height: 460px;
      position: relative;
      background-color: #ece9e2;
    }

    .sp-location-map-wrap iframe {
      width: 100%;
      height: 100%;
      min-height: 460px;
      border: 0;
      display: block;
      filter: grayscale(25%) contrast(1.02);
    }

    /* Next Project Band */
    .sp-next-project-bar {
      background-color: var(--sp-ivory);
      border-bottom: 1px solid var(--sp-hairline);
    }
    .sp-next-project-inner {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
      padding: 48px clamp(24px, 4vw, 56px);
      max-width: 1360px;
      margin: 0 auto;
      flex-wrap: wrap;
    }

    /* Lightbox Overlay */
    .sp-lightbox {
      position: fixed;
      inset: 0;
      z-index: 9999999;
      background: rgba(14, 15, 18, 0.95);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 40px;
    }
    .sp-lightbox.is-open { display: flex; }
    .sp-lightbox img {
      max-width: 90vw;
      max-height: 84vh;
      object-fit: contain;
    }
    .sp-lb-close, .sp-lb-nav {
      position: absolute;
      background: transparent;
      border: 1px solid rgba(255, 255, 255, 0.28);
      color: #ffffff;
      cursor: pointer;
      font-family: var(--font-body);
      font-size: 11px;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      padding: 10px 18px;
      transition: border-color 0.25s ease, background-color 0.25s ease;
    }
    .sp-lb-close:hover, .sp-lb-nav:hover {
      border-color: #ffffff;
      background: rgba(255, 255, 255, 0.12);
    }
    .sp-lb-close { top: 28px; right: 32px; }
    .sp-lb-prev { left: 28px; top: 50%; transform: translateY(-50%); }
    .sp-lb-next { right: 28px; top: 50%; transform: translateY(-50%); }

    @media (max-width: 1024px) {
      .sp-stats-grid, .sp-hl-head-grid, .sp-hl-grid { grid-template-columns: repeat(2, 1fr); }
      .sp-overview-grid, .sp-location-grid { grid-template-columns: 1fr; }
      .sp-overview-left, .sp-location-info { border-right: none; border-bottom: 1px solid var(--sp-hairline); }
      .sp-gal-span-8, .sp-gal-span-4, .sp-gal-span-6 { grid-column: span 6; aspect-ratio: 4 / 3; }
    }
    @media (max-width: 680px) {
      .sp-stats-grid, .sp-hl-head-grid, .sp-hl-grid { grid-template-columns: 1fr; }
      .sp-gal-span-8, .sp-gal-span-4, .sp-gal-span-6 { grid-column: span 12; }
      .sp-stat-cell, .sp-hl-card { border-right: 1px solid var(--sp-hairline); border-bottom: 1px solid var(--sp-hairline); }
    }
"""

def build_project_page(cfg):
    stats_html = "".join([
        f'<div class="sp-stat-cell"><span class="sp-stat-cell-lbl">{lbl}</span><div class="sp-stat-cell-val">{val}</div></div>'
        for lbl, val in cfg['stats']
    ])

    actions_html = "".join([
        '<a href="' + href + ('" target="_blank" rel="noopener"' if ext else '"') + ' class="sp-proj-btn"><span>' + label + '</span><span class="arr">&#8599;</span></a>'
        for label, href, ext in cfg['actions']
    ])

    gallery_html = "".join([
        f'<div class="sp-gal-item {span}" data-lb-src="{src}"><img src="{src}" alt="{alt}" loading="lazy" /></div>'
        for src, alt, span in cfg['gallery']
    ])

    proj_hl_html = "".join([
        f'''<div class="sp-hl-card">
            <span class="sp-hl-num">0{i+1}</span>
            <div class="sp-hl-img"><img src="{img}" alt="{title}" loading="lazy" /></div>
            <h3 class="sp-hl-title">{title}</h3>
            <p class="sp-hl-desc">{desc}</p>
          </div>'''
        for i, (img, title, desc) in enumerate(cfg['project_highlights'])
    ])

    loc_hl_html = "".join([
        f'''<div class="sp-hl-card">
            <span class="sp-hl-num">0{i+1}</span>
            <div class="sp-hl-img"><img src="{img}" alt="{title}" loading="lazy" /></div>
            <h3 class="sp-hl-title">{title}</h3>
            <p class="sp-hl-desc">{desc}</p>
          </div>'''
        for i, (img, title, desc) in enumerate(cfg['location_highlights'])
    ])

    dot_cls = "sp-status-dot sp-status-dot--sold" if cfg.get('sold') else "sp-status-dot"
    hero_media_tag = f'<video autoplay muted loop playsinline poster="{cfg["poster"]}" preload="auto"><source src="{cfg["video"]}" type="video/mp4" /></video>' if cfg.get("video") else f'<img src="{cfg["poster"]}" alt="{cfg["title"]}" fetchpriority="high" />'

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{cfg['title']} | Silverpine — {cfg['location_short']}</title>
  <meta name="description" content="{cfg['meta_desc']}" />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="https://silverpine.ch/{cfg['filename']}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{cfg['title']} | Silverpine" />
  <meta property="og:description" content="{cfg['meta_desc']}" />
  <meta property="og:image" content="{cfg['poster']}" />
  <link rel="icon" type="image/jpeg" sizes="32x32" href="assets/images/cropped-silverpine-favicon-32x32.jpg" />
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/cropped-silverpine-favicon-180x180.jpg" />
  <link rel="stylesheet" href="https://use.typekit.net/ocw6jkq.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet" />
  <style>
    {BASE_SYSTEM_CSS}
    {project_detail_css}
  </style>
</head>
<body>
  {make_header(cfg['filename'])}

  <main>
    <!-- SECTION 1: ORIGINAL PROJECT VIDEO HERO WITH ABOUT-US EDITORIAL FRAMING -->
    <section class="sp-page-hero" id="project-hero" data-header-theme="dark">
      <div class="sp-hero-media-bg" aria-hidden="true">
        {hero_media_tag}
        <div class="sp-hero-media-scrim"></div>
      </div>
      <div class="sp-hero-geo-lines" aria-hidden="true">
        <svg viewBox="0 0 1440 900" preserveAspectRatio="none" fill="none">
          <line x1="720" y1="0" x2="720" y2="900" stroke="rgba(255,255,255,0.16)" stroke-width="1" />
          <line x1="0" y1="900" x2="680" y2="0" stroke="rgba(255,255,255,0.12)" stroke-width="1" />
          <line x1="720" y1="900" x2="1440" y2="0" stroke="rgba(255,255,255,0.12)" stroke-width="1" />
        </svg>
      </div>

      <div class="sp-hero-top-row">
        <div class="sp-hero-breadcrumb">
          <a href="index.html">Home</a>
          <span>/</span>
          <a href="our-projects.html">Projects</a>
          <span>/</span>
          <span>{cfg['title']}</span>
        </div>
        <div class="sp-hero-status-pill">
          <span class="{dot_cls}"></span>
          <span>{cfg['status_badge']}</span>
        </div>
      </div>

      <div class="sp-hero-center-block">
        <span class="sp-hero-center-kicker">{cfg['location_full']}</span>
        <h1 class="sp-hero-center-title">{cfg['title']}</h1>
      </div>

      <div class="sp-hero-bottom-row">
        <a href="#project-overview" class="sp-scroll-explore-link">Scroll to explore</a>
        <a href="#register-interest" class="sp-proj-btn sp-proj-btn--light">
          <span>Register Interest</span>
          <span class="arr">&#8599;</span>
        </a>
      </div>
    </section>

    <!-- SECTION 2: 4-COLUMN CONTINUOUS KEY FIGURES BAR -->
    <section class="sp-stats-strip" id="project-overview">
      <div class="sp-container">
        <div class="sp-stats-grid sp-reveal">
          {stats_html}
        </div>
      </div>
    </section>

    <!-- SECTION 3: ARCHITECTURAL OVERVIEW (CONTINUOUS CENTER LINE) -->
    <section class="sp-overview-section">
      <div class="sp-container">
        <div class="sp-overview-grid sp-reveal">
          <div class="sp-overview-left">
            <div>
              <span class="sp-eyebrow">Project Overview</span>
              <h2 class="sp-overview-title">{cfg['overview_heading']}</h2>
            </div>
            <span class="sp-eyebrow">{cfg['location_full']}</span>
          </div>
          <div class="sp-overview-right">
            <p class="sp-overview-copy">{cfg['overview_copy']}</p>
            <div class="sp-overview-actions">
              {actions_html}
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: CURATED ARCHITECTURAL GALLERY -->
    <section class="sp-gallery-section" id="gallery">
      <div class="sp-container">
        <div class="sp-section-head-row sp-reveal">
          <div>
            <span class="sp-eyebrow">Visual Archive</span>
            <h2 class="sp-section-h2">Gallery</h2>
          </div>
          <span class="sp-eyebrow">Select any image to expand</span>
        </div>
        <div class="sp-gallery-mosaic sp-reveal">
          {gallery_html}
        </div>
      </div>
    </section>

    <!-- SECTION 5: PROJECT HIGHLIGHTS (4-COLUMN CONTINUOUS EDGE-TO-EDGE HAIRLINES) -->
    <section class="sp-highlights-section">
      <div class="sp-container">
        <div class="sp-hl-head-grid sp-reveal">
          <div class="sp-hl-head-cell" style="grid-column: span 2;">
            <span class="sp-eyebrow">Craftsmanship &amp; Architecture</span>
            <h2 class="sp-section-h2">Project Highlights</h2>
          </div>
          <div class="sp-hl-head-cell" style="grid-column: span 2; display: flex; align-items: flex-end;">
            <p class="sp-hl-desc" style="max-width: 440px;">{cfg['highlights_intro']}</p>
          </div>
        </div>
        <div class="sp-hl-grid sp-reveal">
          {proj_hl_html}
        </div>
      </div>
    </section>

    <!-- SECTION 6: LOCATION & INTERACTIVE MAP -->
    <section class="sp-location-section" id="location">
      <div class="sp-container">
        <div class="sp-location-grid sp-reveal">
          <div class="sp-location-info">
            <span class="sp-eyebrow">Setting &amp; Connectivity</span>
            <h2 class="sp-section-h2">Location</h2>
            <p class="sp-overview-copy" style="font-size: 14.5px;">{cfg['location_copy']}</p>
            <div style="margin-top: 12px;">
              <a href="contact-us.html" class="sp-proj-btn">
                <span>Arrange a Private Site Visit</span>
                <span class="arr">&#8599;</span>
              </a>
            </div>
          </div>
          <div class="sp-location-map-wrap">
            <iframe src="{cfg['map_embed']}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="{cfg['title']} Location Map"></iframe>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 7: LOCATION HIGHLIGHTS (4-COLUMN CONTINUOUS EDGE-TO-EDGE HAIRLINES) -->
    <section class="sp-highlights-section sp-highlights-section--white">
      <div class="sp-container">
        <div class="sp-hl-head-grid sp-reveal">
          <div class="sp-hl-head-cell" style="grid-column: span 2;">
            <span class="sp-eyebrow">Lifestyle &amp; Surroundings</span>
            <h2 class="sp-section-h2">Location Highlights</h2>
          </div>
          <div class="sp-hl-head-cell" style="grid-column: span 2; display: flex; align-items: flex-end;">
            <p class="sp-hl-desc" style="max-width: 440px;">Immediate access to Lake Geneva, international schools, alpine escapes, and everyday Swiss serenity.</p>
          </div>
        </div>
        <div class="sp-hl-grid sp-reveal">
          {loc_hl_html}
        </div>
      </div>
    </section>

    <!-- SECTION 8: REGISTER YOUR INTEREST -->
    <section class="sp-inquiry-closer" id="register-interest" data-header-theme="dark">
      <div class="sp-inquiry-bg" aria-hidden="true">
        <img src="assets/images/form-bg.webp" alt="{cfg['title']} Private Inquiry" loading="lazy" />
      </div>
      <div class="sp-inquiry-scrim" aria-hidden="true"></div>
      <div class="sp-container">
        <div class="sp-inquiry-grid sp-reveal">
          <div>
            <span class="sp-eyebrow" style="color: rgba(255,255,255,0.65);">{cfg['title']}</span>
            <h2 class="sp-inquiry-title">Register Your<br />Interest</h2>
            <p class="sp-inquiry-copy">
              Request the private brochure, architectural plans, or arrange a personal consultation with our development team regarding {cfg['title']}.
            </p>
          </div>
          <form class="sp-inquiry-form" id="spInquiryForm">
            <div class="sp-field">
              <label for="d-fname">First Name</label>
              <input id="d-fname" type="text" required placeholder="Your first name" />
            </div>
            <div class="sp-field">
              <label for="d-lname">Last Name</label>
              <input id="d-lname" type="text" required placeholder="Your last name" />
            </div>
            <div class="sp-field">
              <label for="d-email">Email Address</label>
              <input id="d-email" type="email" required placeholder="name@example.ch" />
            </div>
            <div class="sp-field">
              <label for="d-phone">Telephone</label>
              <input id="d-phone" type="tel" placeholder="+41 ..." />
            </div>
            <div class="sp-field sp-field-full">
              <label for="d-msg">Message</label>
              <textarea id="d-msg" placeholder="Please share any questions regarding {cfg['title']}..."></textarea>
            </div>
            <div class="sp-consent-row">
              <input type="checkbox" id="d-consent" required />
              <label for="d-consent" style="margin:0; text-transform:none; letter-spacing:0; font-size:12px;">I agree to the <a href="privacy-policy.html">Privacy Policy</a></label>
            </div>
            <div class="sp-field-full">
              <button type="submit" class="sp-proj-btn sp-proj-btn--light">
                <span>Submit Inquiry</span>
                <span class="arr">&#8599;</span>
              </button>
            </div>
            <div class="sp-form-success" id="spFormSuccess">
              Thank you for your interest in {cfg['title']}. Our team will contact you personally in complete Swiss confidentiality.
            </div>
          </form>
        </div>
      </div>
    </section>

    <!-- NEXT PROJECT BAR -->
    <div class="sp-next-project-bar">
      <div class="sp-next-project-inner">
        <div>
          <span class="sp-eyebrow">Continue Exploring</span>
          <h3 class="sp-section-h2" style="font-size: clamp(26px, 2.8vw, 38px); margin-top: 8px;">{cfg['next_title']}</h3>
        </div>
        <div style="display: flex; gap: 32px; flex-wrap: wrap;">
          <a href="{cfg['next_href']}" class="sp-proj-btn">
            <span>Explore {cfg['next_title']}</span>
            <span class="arr">&#8599;</span>
          </a>
          <a href="our-projects.html" class="sp-proj-btn">
            <span>All Projects</span>
            <span class="arr">&#8599;</span>
          </a>
        </div>
      </div>
    </div>
  </main>

  <!-- Lightbox Modal -->
  <div class="sp-lightbox" id="spLightbox" aria-hidden="true">
    <button class="sp-lb-close" id="spLbClose">Close &times;</button>
    <button class="sp-lb-nav sp-lb-prev" id="spLbPrev">&larr; Prev</button>
    <img src="" alt="Expanded architectural view" id="spLbImg" />
    <button class="sp-lb-nav sp-lb-next" id="spLbNext">Next &rarr;</button>
  </div>

  {original_footer_html}
  {SHARED_PAGE_JS}

  <script>
    document.addEventListener('DOMContentLoaded', function () {{
      const items = Array.from(document.querySelectorAll('.sp-gal-item'));
      const lb = document.getElementById('spLightbox');
      const lbImg = document.getElementById('spLbImg');
      const lbClose = document.getElementById('spLbClose');
      const lbPrev = document.getElementById('spLbPrev');
      const lbNext = document.getElementById('spLbNext');
      if (!lb || !items.length) return;
      let idx = 0;

      function openLb(i) {{
        idx = (i + items.length) % items.length;
        lbImg.src = items[idx].getAttribute('data-lb-src');
        lb.classList.add('is-open');
        lb.setAttribute('aria-hidden', 'false');
        document.body.style.overflow = 'hidden';
      }}
      function closeLb() {{
        lb.classList.remove('is-open');
        lb.setAttribute('aria-hidden', 'true');
        document.body.style.overflow = '';
      }}
      items.forEach(function (el, i) {{
        el.addEventListener('click', function () {{ openLb(i); }});
      }});
      lbClose.addEventListener('click', closeLb);
      lbPrev.addEventListener('click', function () {{ openLb(idx - 1); }});
      lbNext.addEventListener('click', function () {{ openLb(idx + 1); }});
      lb.addEventListener('click', function (e) {{ if (e.target === lb) closeLb(); }});
      document.addEventListener('keydown', function (e) {{
        if (!lb.classList.contains('is-open')) return;
        if (e.key === 'Escape') closeLb();
        if (e.key === 'ArrowLeft') openLb(idx - 1);
        if (e.key === 'ArrowRight') openLb(idx + 1);
      }});
    }});
  </script>
</body>
</html>
"""
    with open(cfg['filename'], 'w', encoding='utf-8') as f:
        f.write(page_html)
    print(f"SUCCESS: Built {cfg['filename']} ({len(page_html)} bytes)")


# Build Domaine de Bellevue
build_project_page({
    'filename': 'domaine-de-bellevue.html',
    'title': 'Domaine de Bellevue',
    'location_short': 'Trélex, Vaud, Switzerland',
    'location_full': 'Trélex · Canton de Vaud · Switzerland',
    'meta_desc': 'Domaine de Bellevue in Trélex: an exclusive private estate of eight contemporary luxury villas in Switzerland with private gardens from 300 to 940 m².',
    'status_badge': 'In Progress · Five Villas Remaining',
    'sold': False,
    'video': 'assets/video/domaine-de-bellevue-project.mp4',
    'poster': 'assets/images/Domaine-de-Bellevue-Project.webp',
    'stats': [
        ('Status', '5 Villas Remaining'),
        ('Villas From', '275 m&sup2;'),
        ('Prices From', 'CHF 2.59 million'),
        ('Private Gardens', '300 &ndash; 940 m&sup2;'),
    ],
    'overview_heading': 'A Serene Oasis in Tr&eacute;lex',
    'overview_copy': 'Located in the peaceful hills of Tr&eacute;lex, Domaine de Bellevue is an exclusive collection of eight luxury villas in Switzerland. Designed as a private residential estate, the project blends contemporary architecture, generous living spaces, and a strong connection to the surrounding landscape.',
    'actions': [
        ('Download Brochure', 'assets/images/DOMAINE-DE-BELLEVUE-2026_compressed.pdf', True),
        ('Download Plans', 'assets/images/Domaine-de-Bellevue-Plans.pdf', True),
        ('Visit Project Website', 'https://domaine-de-bellevue.ch/', True),
    ],
    'gallery': [
        ('assets/images/Domaine-de-Bellevue-Project.webp', 'Domaine de Bellevue Exterior', 'sp-gal-span-8'),
        ('assets/images/image05_sejour-2_final_cropped_processed_by_imagy-1-scaled.webp', 'Living Salon Interior', 'sp-gal-span-4'),
        ('assets/images/domaine-project-view.webp', 'Domaine de Bellevue Estate View', 'sp-gal-span-6'),
        ('assets/images/image05_sejour_final_cropped_processed_by_imagy-1-scaled.webp', 'Dining and Kitchen Space', 'sp-gal-span-6'),
        ('assets/images/image07_salle-de-bain_cropped_processed_by_imagy-1-scaled.webp', 'Master Bath Suite', 'sp-gal-span-4'),
        ('assets/images/3.webp', 'Contemporary Villa Facade', 'sp-gal-span-8'),
    ],
    'highlights_intro': 'Each residence combines clean contemporary Swiss lines, natural limestone and timber, and expansive south-facing private gardens.',
    'project_highlights': [
        ('assets/images/High-end.webp', 'High-End Finishes', 'A considered palette of materials and precise detailing defines the high level of finish throughout each villa.'),
        ('assets/images/Private-outdoor.webp', 'Private Outdoor Space', 'Each villa features a private garden ranging from approximately 300 m&sup2; to 940 m&sup2;, offering generous outdoor space.'),
        ('assets/images/Interiors.webp', 'Customizable Interiors', 'Thoughtfully designed layouts allow interiors to be adapted to individual lifestyles and personal preferences.'),
        ('assets/images/PR4.jpg', 'Modern Architecture', 'Contemporary architecture blends clean lines and natural materials to integrate seamlessly into the surrounding landscape.'),
    ],
    'location_copy': 'Ideally located in Tr&eacute;lex, the domain offers a quiet residential setting with easy access to the region&rsquo;s key destinations. Family life is supported by nearby international schools, green spaces, and effortless connectivity to Nyon, Geneva Airport, and Lausanne.',
    'map_embed': 'https://maps.google.com/maps?q=Trelex,Vaud,Switzerland&t=&z=13&ie=UTF8&iwloc=&output=embed',
    'location_highlights': [
        ('assets/images/family-friendly.webp', 'Family Friendly Living', 'High-quality schools, green spaces, and a wide range of activities create a safe and supportive environment for families.'),
        ('assets/images/Vibrant-Surroundings.webp', 'Vibrant Surroundings', 'Close to Tr&eacute;lex, residents enjoy easy access to restaurants, caf&eacute;s, shops, and the cultural offerings of nearby Nyon, Geneva, and Lausanne.'),
        ('assets/images/Endless-Escapes.webp', 'Endless Escapes', 'Between lake and mountains, the region offers year-round leisure, from water sports and hiking to cycling and nearby ski slopes.'),
        ('assets/images/Close-to-Nature.webp', 'Close to Nature', 'Immediate access to forests, parks, and walking trails provides an ideal setting for outdoor activities and everyday connection to nature.'),
    ],
    'next_title': 'Villas du Vallon',
    'next_href': 'villas-de-vallon.html',
})

# Build Villas du Vallon
build_project_page({
    'filename': 'villas-de-vallon.html',
    'title': 'Villas du Vallon',
    'location_short': 'Nyon, Vaud, Switzerland',
    'location_full': 'Nyon · Lake Geneva · Switzerland',
    'meta_desc': 'Villas du Vallon in Nyon: two architect-designed luxury villas steps from the town centre and Lake Geneva. All villas sold, delivery 2026.',
    'status_badge': 'All Villas Sold · Delivery 2026',
    'sold': True,
    'video': None,
    'poster': 'assets/images/Villas-de-Vallon-project.webp',
    'stats': [
        ('Status', 'All Villas Sold'),
        ('Villas From', '265 m&sup2;'),
        ('Prices From', 'CHF 3.49 million'),
        ('Construction', 'Delivery 2026'),
    ],
    'overview_heading': 'Tranquil Living in the Heart of Nyon',
    'overview_copy': 'Ideally located in Nyon, just a few steps from the town center and the lake, in a highly sought-after neighborhood, this exceptional residential project is a rare find on the market &mdash; uniting two refined private villas overlooking greenery and a nearby stream.',
    'actions': [
        ('Register for Upcoming Projects', '#register-interest', False),
        ('Explore Domaine de Bellevue', 'domaine-de-bellevue.html', False),
    ],
    'gallery': [
        ('assets/images/Villas-de-Vallon-project.webp', 'Villas du Vallon Exterior', 'sp-gal-span-8'),
        ('assets/images/interiors-vallon.webp', 'Villas du Vallon Living Interior', 'sp-gal-span-4'),
        ('assets/images/villon-g2.webp', 'Villas du Vallon Salon & Garden', 'sp-gal-span-6'),
        ('assets/images/outdoor-vallon.webp', 'Private Landscaped Terrace', 'sp-gal-span-6'),
        ('assets/images/highend-vallon.webp', 'High-End Material Finishes', 'sp-gal-span-4'),
        ('assets/images/villon-g1.webp', 'Architectural Facade View', 'sp-gal-span-8'),
    ],
    'highlights_intro': 'Clean contemporary architectural volumes, tailored interior finishes, and tranquil private gardens steps from Nyon&rsquo;s lakefront.',
    'project_highlights': [
        ('assets/images/highend-vallon.webp', 'High-End Finishes', 'Refined materials and carefully selected finishes reflect a commitment to quality, durability, and timeless elegance.'),
        ('assets/images/outdoor-vallon.webp', 'Private Outdoor Space', 'Each villa opens onto a landscaped garden and terrace, offering a private outdoor retreat in a serene natural setting.'),
        ('assets/images/interiors-vallon.webp', 'Customizable Interiors', 'Interior layouts and finishes can be tailored to suit individual preferences, allowing for a truly personalized living experience.'),
        ('assets/images/villon-g1.webp', 'Modern Architecture', 'A contemporary architectural design combines clean lines, generous volumes, and large openings to maximize light and views.'),
    ],
    'location_copy': 'Set in a peaceful residential enclave in Nyon, the property enjoys a privileged natural setting with views over greenery and a nearby stream, while remaining within easy walking distance of the historic town centre, Lake Geneva, and direct rail links to Geneva.',
    'map_embed': 'https://maps.google.com/maps?q=Nyon,Vaud,Switzerland&t=&z=13&ie=UTF8&iwloc=&output=embed',
    'location_highlights': [
        ('assets/images/Steps-from-the-Centre-Lake.webp', 'Steps from the Centre &amp; Lake', 'The town center, lakeside promenade, shops, and amenities are all within easy walking distance.'),
        ('assets/images/Premium-Residential-Setting.webp', 'Premium Residential Setting', 'Located in one of Nyon&rsquo;s most sought-after residential areas, the project offers both privacy and prestige.'),
        ('assets/images/Nature-at-Your-Doorstep.webp', 'Nature at Your Doorstep', 'Surrounded by greenery, forest, and a nearby stream, the villas enjoy a calm, natural environment rarely found so close to the city.'),
        ('assets/images/Excellent-Connectivity.webp', 'Excellent Connectivity', 'Quick access to public transport, major roads, and the train station ensures seamless connections to Geneva and beyond.'),
    ],
    'next_title': 'Domaine de Bellevue',
    'next_href': 'domaine-de-bellevue.html',
})

print("ALL PROJECT PAGES BUILT SUCCESSFULLY!")
