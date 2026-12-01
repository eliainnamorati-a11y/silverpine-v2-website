import re
import os

# Pull shared Springs menu HTML, authentic Silverpine footer HTML, and shared CSS/JS from build_legacy_v3.py
with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    v3_code = f.read()

from build_legacy_v3 import springs_menu_html, original_footer_html

# Extract menu CSS, footer CSS, and menu JS from build_legacy_v3.py
menu_css_start = v3_code.find("/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU")
footer_css_end = v3_code.find("</style>", menu_css_start)
shared_menu_footer_css = v3_code[menu_css_start:footer_css_end]

js_start = v3_code.find('<script id="sp-v3-menu-script">')
js_end = v3_code.find('</script>', js_start) + len('</script>')
shared_menu_js = v3_code[js_start:js_end]

about_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>About Us | Silverpine — Creating Generational Spaces in Switzerland</title>
  <meta name="description" content="Silverpine Group AG is a Swiss family-owned real estate developer based in Nidwalden, creating timeless architectural residences across Switzerland." />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="https://silverpine.ch/about-us.html" />

  <!-- Open Graph -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="About Us | Silverpine — Creating Generational Spaces in Switzerland" />
  <meta property="og:description" content="Family-owned Swiss real estate developer creating generational residences defined by craftsmanship, precision, and enduring design." />
  <meta property="og:url" content="https://silverpine.ch/about-us.html" />
  <meta property="og:image" content="assets/images/silverpine-open-graph.jpg" />
  <meta property="og:site_name" content="Silverpine" />
  <meta property="og:locale" content="en_CH" />

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="About Us | Silverpine — Creating Generational Spaces in Switzerland" />
  <meta name="twitter:description" content="Family-owned Swiss real estate developer creating generational residences defined by craftsmanship, precision, and enduring design." />
  <meta name="twitter:image" content="assets/images/silverpine-open-graph.jpg" />

  <link rel="icon" type="image/jpeg" sizes="32x32" href="assets/images/cropped-silverpine-favicon-32x32.jpg" />
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/cropped-silverpine-favicon-180x180.jpg" />

  <!-- Fonts: Ivy Mode + Montserrat -->
  <link rel="stylesheet" href="https://use.typekit.net/ocw6jkq.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet" />

  <style>
    @font-face {{
      font-family: 'Ivy Mode';
      src: url('assets/fonts/ivymode.woff2') format('woff2');
      font-weight: 100 900;
      font-style: normal;
      font-display: swap;
    }}

    :root {{
      --sp-stone-hero: #e4e0d8;
      --sp-white: #ffffff;
      --sp-offwhite: #f7f6f2;
      --sp-charcoal: #141518;
      --sp-ink: #1c1c1a;
      --sp-muted: #55534e;
      --sp-subtle: #8e877e;
      --sp-hairline: #ded9d0;
      --sp-hairline-soft: #e7e3dc;
      --sp-gold: #c5a059;
      --font-display: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif;
      --font-body: "Montserrat", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
    }}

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

    img {{
      max-width: 100%;
      display: block;
    }}

    /* ========================================================================
       FIXED SITE HEADER (Consistent Silverpine Header + Springs Menu Trigger)
       ======================================================================== */
    .sp-site-header {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      z-index: 9000;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 26px clamp(24px, 4.5vw, 64px);
      transition: background-color 0.4s ease, padding 0.4s ease, border-color 0.4s ease;
      border-bottom: 1px solid transparent;
    }}

    .sp-site-header.is-scrolled {{
      background-color: rgba(255, 255, 255, 0.92);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      padding: 18px clamp(24px, 4.5vw, 64px);
      border-bottom-color: rgba(28, 28, 26, 0.08);
    }}

    .sp-site-header.is-on-dark {{
      background-color: rgba(20, 21, 24, 0.85);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border-bottom-color: rgba(255, 255, 255, 0.08);
    }}

    .sp-header-logo {{
      display: inline-flex;
      align-items: center;
      text-decoration: none;
    }}

    .sp-header-logo img {{
      height: 24px;
      width: auto;
      filter: brightness(0);
      transition: filter 0.35s ease;
    }}

    .sp-site-header.is-on-dark .sp-header-logo img {{
      filter: brightness(1.15);
    }}

    .sp-header-right {{
      display: flex;
      align-items: center;
      gap: 28px;
    }}

    .sp-lang-switcher {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      user-select: none;
    }}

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

    .sp-lang-link:hover,
    .sp-lang-link.is-active {{
      opacity: 1;
      font-weight: 600;
    }}

    .sp-lang-divider {{
      font-size: 11px;
      color: var(--sp-ink);
      opacity: 0.28;
      transition: color 0.35s ease;
    }}

    .sp-site-header.is-on-dark .sp-lang-link,
    .sp-site-header.is-on-dark .sp-lang-divider {{
      color: #ffffff;
    }}

    .sp-menu-toggle {{
      background: transparent;
      border: none;
      padding: 6px 0;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      color: var(--sp-ink);
      transition: color 0.35s ease, opacity 0.25s ease;
    }}

    .sp-menu-toggle:hover {{
      opacity: 0.65;
    }}

    .sp-site-header.is-on-dark .sp-menu-toggle {{
      color: #ffffff;
    }}

    .sp-menu-toggle svg {{
      width: 32px;
      height: 12px;
      display: block;
    }}

    /* ========================================================================
       UNIFIED EDITORIAL BUTTON — EXACT [Explore Domaine de Bellevue] STYLE
       ======================================================================== */
    .sp-proj-btn {{
      display: inline-flex;
      align-items: center;
      gap: 16px;
      padding: 8px 0 10px 0;
      border: none;
      border-bottom: 1px solid #ded9d0;
      border-radius: 0;
      background: transparent;
      font-family: var(--font-body);
      font-size: 11.5px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: #1c1c1a;
      text-decoration: none;
      position: relative;
      cursor: pointer;
      transition: color 0.35s ease;
    }}

    .sp-proj-btn::after {{
      content: '';
      position: absolute;
      bottom: -1px;
      left: 0;
      width: 0;
      height: 1px;
      background-color: #1c1c1a;
      transition: width 0.35s cubic-bezier(0.25, 1, 0.5, 1);
    }}

    .sp-proj-btn:hover::after {{
      width: 100%;
    }}

    .sp-proj-btn span.arr {{
      display: inline-block;
      font-size: 15px;
      font-weight: 300;
      color: #8e877e;
      line-height: 1;
      transition: transform 0.35s cubic-bezier(0.25, 1, 0.5, 1), color 0.35s ease;
    }}

    .sp-proj-btn:hover span.arr {{
      transform: translateX(8px);
      color: #1c1c1a;
    }}

    .sp-about-hero .sp-proj-btn {{
      border-bottom-color: rgba(28, 28, 26, 0.32);
    }}

    .sp-proj-btn--light,
    .sp-menu-top-contact {{
      color: #f7f6f4 !important;
      border-bottom: 1px solid rgba(255, 255, 255, 0.36) !important;
      background: transparent !important;
      border-top: none !important;
      border-left: none !important;
      border-right: none !important;
      border-radius: 0 !important;
      padding: 8px 0 10px 0 !important;
      backdrop-filter: none !important;
      -webkit-backdrop-filter: none !important;
    }}

    .sp-proj-btn--light::after,
    .sp-menu-top-contact::after {{
      background-color: #ffffff !important;
    }}

    .sp-proj-btn--light:hover,
    .sp-menu-top-contact:hover {{
      color: #ffffff !important;
      background: transparent !important;
    }}

    .sp-proj-btn--light span.arr,
    .sp-menu-top-contact span.arr {{
      color: rgba(255, 255, 255, 0.65) !important;
    }}

    .sp-proj-btn--light:hover span.arr,
    .sp-menu-top-contact:hover span.arr {{
      color: #ffffff !important;
      transform: translateX(8px) !important;
    }}

    /* Scroll reveal utility */
    .sp-reveal {{
      opacity: 0;
      transform: translateY(24px);
      transition: opacity 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99),
                  transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-reveal.is-visible {{
      opacity: 1;
      transform: translateY(0);
    }}

    .sp-container {{
      width: 100%;
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 clamp(24px, 4.5vw, 64px);
    }}

    .sp-eyebrow {{
      display: inline-block;
      font-family: var(--font-body);
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    /* ========================================================================
       SECTION 1: WARM STONE SUNLIT EDITORIAL HERO (Same calm architecture)
       ======================================================================== */
    .sp-about-hero {{
      position: relative;
      width: 100%;
      min-height: 100vh;
      background-color: var(--sp-stone-hero);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 120px clamp(24px, 4.5vw, 64px) clamp(36px, 5vh, 56px);
      overflow: hidden;
    }}

    .sp-hero-shadow-wrap {{
      position: absolute;
      inset: 0;
      z-index: 1;
      pointer-events: none;
      overflow: hidden;
    }}

    .sp-hero-shadow-video {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      opacity: 0.42;
      mix-blend-mode: multiply;
      filter: contrast(1.06) brightness(1.04);
    }}

    .sp-hero-lines {{
      position: absolute;
      inset: 0;
      z-index: 2;
      pointer-events: none;
      max-width: 1360px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      padding: 0 clamp(24px, 4.5vw, 64px);
    }}

    .sp-hero-lines span {{
      border-right: 1px solid rgba(28, 28, 26, 0.06);
      height: 100%;
    }}

    .sp-hero-lines span:first-child {{
      border-left: 1px solid rgba(28, 28, 26, 0.06);
    }}

    .sp-about-hero-top {{
      position: relative;
      z-index: 5;
      max-width: 1360px;
      width: 100%;
      margin: 0 auto;
      display: grid;
      grid-template-columns: 1fr minmax(280px, 430px);
      gap: 40px;
      align-items: start;
    }}

    .sp-hero-kicker {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--sp-ink);
      opacity: 0.72;
      padding-top: 6px;
    }}

    .sp-hero-manifesto {{
      font-size: clamp(13.5px, 1.05vw, 15px);
      line-height: 1.75;
      color: #2f2e2b;
      margin: 0;
      font-weight: 400;
    }}

    .sp-about-hero-center {{
      position: relative;
      z-index: 5;
      max-width: 1080px;
      margin: clamp(48px, 8vh, 100px) auto;
      text-align: center;
    }}

    .sp-about-hero-title {{
      font-family: var(--font-display);
      font-size: clamp(48px, 7.6vw, 114px);
      font-weight: 300;
      line-height: 0.94;
      letter-spacing: -0.02em;
      color: var(--sp-ink);
      margin: 0;
    }}

    .sp-about-hero-bottom {{
      position: relative;
      z-index: 5;
      max-width: 1360px;
      width: 100%;
      margin: 0 auto;
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 24px;
    }}

    .sp-hero-scroll-circle {{
      width: 46px;
      height: 46px;
      border-radius: 50%;
      border: 1px solid rgba(28, 28, 26, 0.24);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      color: var(--sp-ink);
      text-decoration: none;
      transition: all 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-hero-scroll-circle:hover {{
      border-color: var(--sp-ink);
      transform: translateY(4px);
    }}

    /* ========================================================================
       SECTION 2: CENTERED FOUNDER QUOTE (Stefan Meister)
       ======================================================================== */
    .sp-quote-section {{
      position: relative;
      background-color: var(--sp-charcoal);
      color: #f4f1eb;
      padding: clamp(100px, 14vh, 170px) 0;
      text-align: center;
      overflow: hidden;
    }}

    .sp-quote-centered {{
      max-width: 960px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}

    .sp-quote-glyph {{
      font-family: var(--font-display);
      font-size: 76px;
      line-height: 0.65;
      color: var(--sp-gold);
      opacity: 0.8;
      margin-bottom: 22px;
      user-select: none;
    }}

    .sp-quote-label {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: rgba(244, 241, 235, 0.5);
      margin-bottom: 32px;
    }}

    .sp-quote-statement {{
      font-family: var(--font-display);
      font-size: clamp(25px, 3vw, 44px);
      font-weight: 300;
      line-height: 1.28;
      letter-spacing: -0.015em;
      color: #f7f6f2;
      margin: 0 0 48px 0;
    }}

    .sp-quote-divider {{
      width: 48px;
      height: 1px;
      background-color: rgba(197, 160, 89, 0.55);
      margin-bottom: 28px;
    }}

    .sp-quote-author-name {{
      font-size: 13px;
      font-weight: 500;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: #ffffff;
      margin: 0 0 6px 0;
    }}

    .sp-quote-author-role {{
      font-family: var(--font-display);
      font-size: 17px;
      font-weight: 300;
      color: rgba(244, 241, 235, 0.64);
      margin: 0;
    }}

    /* ========================================================================
       SECTION 3: "WHAT WE DO" — WHITE BACKGROUND, DARK TEXT,
       TEXT DIRECTLY UNDER THE IMAGE (NOT FAR LEFT), SPLIT WITH 3 LARGE TITLES
       ======================================================================== */
    .sp-whatwedo-section {{
      position: relative;
      background-color: var(--sp-white);
      color: var(--sp-ink);
      border-bottom: 1px solid var(--sp-hairline);
      overflow: hidden;
    }}

    .sp-whatwedo-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      min-height: 88vh;
      max-width: 1440px;
      margin: 0 auto;
    }}

    /* Left Half: Eyebrow top-left, then Image + Description aligned directly under image */
    .sp-whatwedo-left {{
      padding: clamp(56px, 7vh, 88px) clamp(24px, 4.5vw, 64px) clamp(64px, 8vh, 96px);
      border-right: 1px solid var(--sp-hairline);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .sp-whatwedo-top-label {{
      margin-bottom: clamp(32px, 5vh, 52px);
    }}

    /* Centered stack so description sits directly under the image (exact same left/right edge!) */
    .sp-whatwedo-media-stack {{
      width: 100%;
      max-width: 440px;
      margin: auto;
      display: flex;
      flex-direction: column;
    }}

    .sp-whatwedo-img-stage {{
      position: relative;
      width: 100%;
      aspect-ratio: 3 / 3.65;
      overflow: hidden;
      background-color: #f3f1ec;
      margin-bottom: 28px;
    }}

    .sp-whatwedo-slide {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      visibility: hidden;
      z-index: 1;
      clip-path: polygon(0 100%, 100% 100%, 100% 100%, 0% 100%);
    }}

    .sp-whatwedo-slide img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      transform: scale(1.1);
      will-change: transform, clip-path;
    }}

    .sp-whatwedo-slide.is-active {{
      visibility: visible;
      z-index: 3;
      clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%);
      transition: clip-path 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-whatwedo-slide.is-active img {{
      transform: scale(1.0);
      transition: transform 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-whatwedo-slide.was-active {{
      visibility: visible;
      z-index: 2;
      clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%);
    }}

    /* Description block directly under the image — exact width of image! */
    .sp-whatwedo-desc-stage {{
      position: relative;
      width: 100%;
    }}

    .sp-whatwedo-desc-panel {{
      display: none;
      animation: spFadeSlideIn 0.45s cubic-bezier(0.25, 0.74, 0.22, 0.99) forwards;
    }}

    .sp-whatwedo-desc-panel.is-active {{
      display: block;
    }}

    @keyframes spFadeSlideIn {{
      from {{ opacity: 0; transform: translateY(10px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    .sp-whatwedo-desc-panel p {{
      font-size: 14px;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0 0 22px 0;
    }}

    /* Right Half: Ambition caption top + 3 sculptural stacked titles with horizontal hairlines */
    .sp-whatwedo-right {{
      padding: clamp(56px, 7vh, 88px) clamp(24px, 4.5vw, 64px) clamp(64px, 8vh, 96px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .sp-whatwedo-ambition {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      line-height: 1.75;
      color: var(--sp-subtle);
      max-width: 360px;
      margin: 0 0 clamp(40px, 6vh, 72px) 0;
    }}

    .sp-whatwedo-titles {{
      display: flex;
      flex-direction: column;
      margin: auto 0;
      width: 100%;
    }}

    .sp-wwd-tab {{
      padding: clamp(24px, 3.2vh, 36px) 0;
      border-top: 1px solid var(--sp-hairline);
      cursor: pointer;
      transition: all 0.35s ease;
    }}

    .sp-wwd-tab:last-child {{
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-wwd-tab-kicker {{
      display: block;
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--sp-ink);
      opacity: 0.25;
      margin-bottom: 10px;
      transition: opacity 0.35s ease, color 0.35s ease;
    }}

    .sp-wwd-tab-heading {{
      font-family: var(--font-display);
      font-size: clamp(32px, 3.8vw, 56px);
      font-weight: 300;
      line-height: 1.04;
      letter-spacing: -0.02em;
      color: var(--sp-ink);
      opacity: 0.18;
      margin: 0;
      transition: opacity 0.4s cubic-bezier(0.25, 0.74, 0.22, 0.99),
                  transform 0.4s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-wwd-tab:hover .sp-wwd-tab-kicker,
    .sp-wwd-tab.is-active .sp-wwd-tab-kicker {{
      opacity: 0.85;
      color: var(--sp-gold);
    }}

    .sp-wwd-tab:hover .sp-wwd-tab-heading,
    .sp-wwd-tab.is-active .sp-wwd-tab-heading {{
      opacity: 1;
      transform: translateX(8px);
    }}

    /* ========================================================================
       SECTION 4: "OUR HISTORY" — MODELED AFTER "ARCHITECTURE FOR A BESPOKE LIFE"
       (.arch-s layout: Split Top/Bottom horizontal hairline, Left visual anchor,
       Right Monumental Serif Title above line + 2-Column Editorial Copy below line,
       with dappled sunlit leaf shadows)
       ======================================================================== */
    .sp-history-arch-section {{
      position: relative;
      background-color: var(--sp-offwhite);
      color: var(--sp-ink);
      overflow: hidden;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    /* Dappled sunlit leaf shadow on top-right (signature .arch-w_shadow) */
    .sp-arch-shadow-wrap {{
      position: absolute;
      top: 0;
      right: 0;
      width: 65%;
      height: 75%;
      z-index: 1;
      pointer-events: none;
      opacity: 0.34;
      mix-blend-mode: multiply;
      transform: scaleX(-1);
      overflow: hidden;
    }}

    .sp-arch-shadow-wrap video {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    /* Full-width architectural stage */
    .sp-arch-stage {{
      position: relative;
      z-index: 4;
      max-width: 1440px;
      margin: 0 auto;
      padding: clamp(84px, 11vh, 130px) clamp(24px, 4.5vw, 64px);
    }}

    /* Top half: Left visual space, Right monumental heading ("Our History") */
    .sp-arch-top {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: clamp(32px, 5vw, 72px);
      align-items: end;
      padding-bottom: clamp(36px, 5vh, 56px);
    }}

    .sp-arch-title-col {{
      grid-column: 2 / 3;
    }}

    .sp-arch-title {{
      font-family: var(--font-display);
      font-size: clamp(46px, 5.4vw, 82px);
      font-weight: 300;
      line-height: 0.98;
      letter-spacing: -0.02em;
      color: var(--sp-ink);
      margin: 14px 0 0 0;
    }}

    /* Signature continuous horizontal hairline across the section */
    .sp-arch-axis-line {{
      width: 100%;
      height: 1px;
      background-color: var(--sp-hairline);
      position: relative;
    }}

    /* Bottom half: Left architectural visual + Right 2-column narrative copy */
    .sp-arch-bottom {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: clamp(32px, 5vw, 72px);
      padding-top: clamp(40px, 5.5vh, 64px);
      align-items: start;
    }}

    /* Left side visual rises gently up into the top half (matching architectural composition) */
    .sp-arch-left-visual {{
      position: relative;
      z-index: 2;
      margin-top: clamp(-180px, -16vw, -90px);
      padding-right: clamp(0px, 3vw, 44px);
    }}

    .sp-arch-photo-frame {{
      width: 100%;
      aspect-ratio: 4 / 3.4;
      overflow: hidden;
      background-color: #e6e2da;
      margin-bottom: 24px;
    }}

    .sp-arch-photo-frame img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
    }}

    .sp-arch-caption-meta {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 16px;
      padding-top: 14px;
      border-top: 1px solid var(--sp-hairline);
      font-size: 11px;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    /* Right side: Exact 2-column editorial narrative (like .arch-s_desc_c) */
    .sp-arch-copy-cols {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: clamp(24px, 3.2vw, 44px);
    }}

    .sp-arch-copy-col p {{
      font-size: 14px;
      line-height: 1.82;
      color: var(--sp-muted);
      margin: 0 0 18px 0;
    }}

    .sp-arch-copy-col p:last-child {{
      margin-bottom: 0;
    }}

    .sp-arch-action-row {{
      margin-top: 38px;
      display: flex;
      align-items: center;
      gap: 32px;
      flex-wrap: wrap;
    }}

    /* ========================================================================
       SECTION 5: "OUR TEAM" — ARCHITECTURAL GRID WITH FOUR VERTICAL LINES
       (4 continuous vertical hairlines framing the 3 Meister Family columns)
       ======================================================================== */
    .sp-team-grid-section {{
      background-color: var(--sp-white);
      padding: clamp(92px, 11vh, 144px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    /* Outer container holding the 4 vertical lines */
    .sp-four-line-frame {{
      position: relative;
      border-top: 1px solid var(--sp-hairline);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    /* Header band inside the 4-line frame */
    .sp-team-head-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-team-head-cell {{
      padding: clamp(32px, 4.5vh, 52px) clamp(20px, 2.8vw, 38px);
      border-left: 1px solid var(--sp-hairline);
    }}

    .sp-team-head-cell:last-child {{
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-team-head-span2 {{
      grid-column: 1 / 3;
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(32px, 4.5vh, 52px) clamp(20px, 2.8vw, 38px);
    }}

    .sp-team-heading {{
      font-family: var(--font-display);
      font-size: clamp(34px, 3.8vw, 54px);
      font-weight: 300;
      line-height: 1.08;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 12px 0 0 0;
    }}

    .sp-team-quote-cell {{
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
      padding: clamp(32px, 4.5vh, 52px) clamp(20px, 2.8vw, 38px);
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
    }}

    .sp-team-quote-text {{
      font-family: var(--font-display);
      font-size: clamp(18px, 1.55vw, 22px);
      font-weight: 300;
      line-height: 1.4;
      color: var(--sp-ink);
      margin: 0 0 12px 0;
    }}

    .sp-team-quote-attr {{
      font-size: 10.5px;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    /* 3 Columns bounded by 4 continuous vertical hairlines (Left, Mid-1, Mid-2, Right) */
    .sp-team-three-cols {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
    }}

    .sp-team-col {{
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(28px, 3.5vw, 44px) clamp(20px, 2.8vw, 38px) clamp(36px, 4.5vw, 56px);
      display: flex;
      flex-direction: column;
      transition: background-color 0.4s ease;
    }}

    .sp-team-col:last-child {{
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-team-col:hover {{
      background-color: rgba(247, 246, 242, 0.65);
    }}

    .sp-team-col-index {{
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.22em;
      color: var(--sp-subtle);
      margin-bottom: 20px;
    }}

    .sp-team-photo-link {{
      display: block;
      width: 100%;
      aspect-ratio: 3 / 3.8;
      overflow: hidden;
      background-color: var(--sp-offwhite);
      margin-bottom: 26px;
    }}

    .sp-team-photo-link img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
      transition: transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-team-col:hover .sp-team-photo-link img {{
      transform: scale(1.04);
    }}

    .sp-team-name {{
      font-family: var(--font-display);
      font-size: clamp(24px, 2.1vw, 30px);
      font-weight: 300;
      color: var(--sp-ink);
      margin: 0 0 6px 0;
    }}

    .sp-team-role {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin: 0 0 22px 0;
    }}

    .sp-team-link-wrap {{
      margin-top: auto;
    }}

    /* ========================================================================
       SECTION 6: FULL-BLEED ARCHITECTURAL PARTNERSHIP INTERLUDE
       ======================================================================== */
    .sp-partnership-section {{
      position: relative;
      width: 100%;
      min-height: 76vh;
      display: flex;
      align-items: center;
      padding: clamp(90px, 11vh, 140px) 0;
      overflow: hidden;
      background-color: var(--sp-charcoal);
      color: #ffffff;
    }}

    .sp-partnership-bg {{
      position: absolute;
      inset: 0;
      z-index: 1;
    }}

    .sp-partnership-bg img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
    }}

    .sp-partnership-scrim {{
      position: absolute;
      inset: 0;
      z-index: 2;
      background: linear-gradient(180deg, rgba(18, 19, 22, 0.62) 0%, rgba(18, 19, 22, 0.5) 50%, rgba(18, 19, 22, 0.84) 100%);
    }}

    .sp-partnership-content {{
      position: relative;
      z-index: 5;
      width: 100%;
    }}

    .sp-partnership-statement {{
      font-family: var(--font-display);
      font-size: clamp(28px, 3.6vw, 52px);
      font-weight: 300;
      line-height: 1.18;
      letter-spacing: -0.015em;
      color: #ffffff;
      max-width: 900px;
      margin: 20px 0 40px 0;
    }}

    .sp-partnership-actions {{
      display: flex;
      align-items: center;
      gap: 36px;
      flex-wrap: wrap;
    }}

    /* ========================================================================
       RESPONSIVE BREAKPOINTS
       ======================================================================== */
    @media (max-width: 1024px) {{
      .sp-whatwedo-grid {{
        grid-template-columns: 1fr;
        min-height: auto;
      }}
      .sp-whatwedo-left {{
        border-right: none;
        border-bottom: 1px solid var(--sp-hairline);
      }}
      .sp-arch-top,
      .sp-arch-bottom {{
        grid-template-columns: 1fr;
      }}
      .sp-arch-title-col {{
        grid-column: 1 / 2;
      }}
      .sp-arch-left-visual {{
        margin-top: 0;
        padding-right: 0;
      }}
    }}

    @media (max-width: 768px) {{
      .sp-about-hero-top {{
        grid-template-columns: 1fr;
        gap: 18px;
      }}
      .sp-about-hero-center {{
        margin: 56px auto;
      }}
      .sp-arch-copy-cols,
      .sp-team-head-grid,
      .sp-team-three-cols {{
        grid-template-columns: 1fr;
      }}
      .sp-team-head-span2 {{
        grid-column: 1 / 2;
        border-right: 1px solid var(--sp-hairline);
        border-bottom: 1px solid var(--sp-hairline);
      }}
      .sp-team-col {{
        border-right: 1px solid var(--sp-hairline);
        border-bottom: 1px solid var(--sp-hairline);
      }}
      .sp-team-col:last-child {{
        border-bottom: none;
      }}
    }}

    /* ========================================================================
       SHARED SPRINGS OFF-SCREEN MENU & AUTHENTIC ORIGINAL SILVERPINE FOOTER
       ======================================================================== */
    {shared_menu_footer_css}
  </style>
</head>
<body>

  <!-- Consistent Floating Header -->
  <header class="sp-site-header" id="spSiteHeader">
    <a href="index.html" class="sp-header-logo" aria-label="Silverpine Home">
      <img src="assets/images/Silverpine-logo.webp" alt="Silverpine Logo" />
    </a>
    <div class="sp-header-right">
      <div class="sp-lang-switcher" aria-label="Language selection">
        <span class="sp-lang-link is-active">EN</span>
        <span class="sp-lang-divider">|</span>
        <a href="fr/about-us.html" class="sp-lang-link" title="Français">FR</a>
        <span class="sp-lang-divider">|</span>
        <a href="de/about-us.html" class="sp-lang-link" title="Deutsch">DE</a>
      </div>
      <button class="sp-menu-toggle" aria-label="Open menu">
        <svg viewBox="0 0 32 12" fill="none" stroke="currentColor" stroke-width="1.35">
          <line x1="1" y1="2" x2="31" y2="2" />
          <line x1="1" y1="10" x2="31" y2="10" />
        </svg>
      </button>
    </div>
  </header>

  <!-- Springs.estate Off-Screen Navigation Menu -->
  {springs_menu_html}

  <main>

    <!-- SECTION 1: SUNLIT STONE EDITORIAL HERO -->
    <section class="sp-about-hero" id="about-hero">
      <div class="sp-hero-shadow-wrap" aria-hidden="true">
        <video autoplay muted loop playsinline poster="assets/images/shadow_about_01.webp" class="sp-hero-shadow-video">
          <source src="assets/video/shadow_about.webm" type="video/webm" />
        </video>
      </div>
      <div class="sp-hero-lines" aria-hidden="true">
        <span></span><span></span><span></span>
      </div>

      <div class="sp-about-hero-top">
        <div class="sp-hero-kicker">Silverpine Group AG</div>
        <p class="sp-hero-manifesto">
          Silverpine Group AG is a privately held boutique property developer headquartered in Central Switzerland. We focus on a select number of exceptional Swiss residences, each defined by an uncompromising commitment to Minergie craftsmanship, natural materials, discreet privacy, and generational permanence.
        </p>
      </div>

      <div class="sp-about-hero-center">
        <h1 class="sp-about-hero-title">
          A Developer Building<br />For Generations
        </h1>
      </div>

      <div class="sp-about-hero-bottom">
        <a href="#founder-quote" class="sp-hero-scroll-circle" aria-label="Scroll to explore">
          <svg width="13" height="15" viewBox="0 0 14 16" fill="none">
            <path d="M7 1v14M1 9l6 6 6-6" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </a>
        <a href="contact-us.html" class="sp-proj-btn">
          <span>Contact Us</span>
          <span class="arr">&rarr;</span>
        </a>
      </div>
    </section>

    <!-- SECTION 2: CENTERED FOUNDER QUOTE (Stefan Meister) -->
    <section class="sp-quote-section" id="founder-quote" data-header-theme="dark">
      <div class="sp-container">
        <div class="sp-quote-centered sp-reveal">
          <span class="sp-quote-glyph">&ldquo;</span>
          <span class="sp-quote-label">Our Values</span>
          <blockquote class="sp-quote-statement">
            At Silverpine, integrity, quality, and discretion are the foundation of everything we do. We uphold the highest of Swiss standards: partnering with world-class architects, designers, and specialists, and pursuing excellence in every architectural detail.
          </blockquote>
          <span class="sp-quote-divider" aria-hidden="true"></span>
          <div class="sp-quote-author-name">Stefan Meister</div>
          <div class="sp-quote-author-role">Founder &amp; President, Silverpine Group AG</div>
        </div>
      </div>
    </section>

    <!-- SECTION 3: WHAT WE DO (White Background, Dark Text, Copy Directly Under Image) -->
    <section class="sp-whatwedo-section" id="what-we-do">
      <div class="sp-whatwedo-grid">

        <!-- Left Column: Image + Description directly under the image -->
        <div class="sp-whatwedo-left sp-reveal">
          <div class="sp-whatwedo-top-label">
            <span class="sp-eyebrow">What We Do</span>
          </div>

          <div class="sp-whatwedo-media-stack">
            <div class="sp-whatwedo-img-stage" id="spWwdImgStage">
              <div class="sp-whatwedo-slide is-active" data-wwd="0">
                <img src="assets/images/image05_sejour-2_final_cropped_processed_by_imagy-1-scaled.webp" alt="End to End Luxury Developments — Silverpine" loading="lazy" />
              </div>
              <div class="sp-whatwedo-slide" data-wwd="1">
                <img src="assets/images/interiors-vallon.webp" alt="Advisory — Silverpine" loading="lazy" />
              </div>
              <div class="sp-whatwedo-slide" data-wwd="2">
                <img src="assets/images/outdoor-vallon.webp" alt="Strategic Partnerships — Silverpine" loading="lazy" />
              </div>
            </div>

            <!-- Copy directly beneath the image (same width & left alignment as the image) -->
            <div class="sp-whatwedo-desc-stage" id="spWwdDescStage">
              <div class="sp-whatwedo-desc-panel is-active" data-wwd="0">
                <p>
                  We identify exceptional locations and opportunities, creating concepts that maximise their potential. Following rigorous financial analysis and feasibility studies, we partner with world-class architects, designers, and industry experts to deliver exceptional developments &mdash; managing every stage of the lifecycle through to completion.
                </p>
                <a href="our-projects.html" class="sp-proj-btn">
                  <span>Explore Our Projects</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>

              <div class="sp-whatwedo-desc-panel" data-wwd="1">
                <p>
                  At Silverpine, we also provide advisory services to selected partners. From creating bespoke concepts that maximise the potential of a site, to supporting every stage of the development lifecycle, we offer strategic guidance on investment structuring, financial analysis, and project feasibility.
                </p>
                <a href="land-acquisition.html" class="sp-proj-btn">
                  <span>Land Acquisition</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>

              <div class="sp-whatwedo-desc-panel" data-wwd="2">
                <p>
                  At Silverpine, we work alongside a select group of clients as a trusted strategic partner, delivering bespoke solutions tailored to their unique objectives. Across residential estates and boutique communities, we combine deep investment expertise with a world-class Swiss network to maximise enduring value.
                </p>
                <a href="contact-us.html" class="sp-proj-btn">
                  <span>Contact Us</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>
            </div>
          </div>
        </div>

        <!-- Right Column: Editorial Ambition + 3 Interactive Stacked Titles -->
        <div class="sp-whatwedo-right sp-reveal">
          <p class="sp-whatwedo-ambition">
            Our ambition is to create timeless, iconic Swiss developments that enrich lives and endure for generations.
          </p>

          <div class="sp-whatwedo-titles" id="spWwdTabs">
            <div class="sp-wwd-tab is-active" data-wwd="0">
              <span class="sp-wwd-tab-kicker">Our Core</span>
              <h3 class="sp-wwd-tab-heading">End to End Luxury<br />Developments</h3>
            </div>

            <div class="sp-wwd-tab" data-wwd="1">
              <span class="sp-wwd-tab-kicker">Helping Our Partners</span>
              <h3 class="sp-wwd-tab-heading">Advisory</h3>
            </div>

            <div class="sp-wwd-tab" data-wwd="2">
              <span class="sp-wwd-tab-kicker">Bespoke Solutions</span>
              <h3 class="sp-wwd-tab-heading">Strategic Partnerships</h3>
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- SECTION 4: "OUR HISTORY" — ARCHITECTURE FOR A BESPOKE LIFE LAYOUT -->
    <section class="sp-history-arch-section" id="our-history">
      <div class="sp-arch-shadow-wrap" aria-hidden="true">
        <video autoplay muted loop playsinline class="sp-arch-shadow-video">
          <source src="assets/video/shadow_leaves.webm" type="video/webm" />
        </video>
      </div>

      <div class="sp-arch-stage">
        <!-- Top Right: Monumental Serif Title above the horizontal axis -->
        <div class="sp-arch-top sp-reveal">
          <div class="sp-arch-title-col">
            <span class="sp-eyebrow">Founded 2019 &middot; Nidwalden</span>
            <h2 class="sp-arch-title">Our History</h2>
          </div>
        </div>

        <!-- Signature Horizontal Axis Hairline -->
        <div class="sp-arch-axis-line" aria-hidden="true"></div>

        <!-- Bottom Half: Left Architectural Visual + Right 2-Column Editorial Narrative -->
        <div class="sp-arch-bottom">
          <div class="sp-arch-left-visual sp-reveal">
            <div class="sp-arch-photo-frame">
              <img src="assets/images/Untitled-design-62_cropped_processed_by_imagy.png" alt="Stefan and Marco Meister — Silverpine Group AG" loading="lazy" />
            </div>
            <div class="sp-arch-caption-meta">
              <span>Silverpine AG &middot; Ennetb&uuml;rgen</span>
              <span>Proprietary Family Capital</span>
            </div>
          </div>

          <div class="sp-reveal">
            <div class="sp-arch-copy-cols">
              <div class="sp-arch-copy-col">
                <p>
                  Silverpine AG is a Swiss, family-owned investment group founded in 2019 by Stefan and Rosa Meister. The group was established to invest and steward the family&rsquo;s assets in line with a disciplined, diversified and strategically defined asset allocation. Silverpine pursues a very long-term, multi-generational investment horizon, with a clear focus on capital preservation, prudent risk management and sustainable value creation. Today, Silverpine is active across financial investments, technology and real estate development.
                </p>
              </div>
              <div class="sp-arch-copy-col">
                <p>
                  The group invests exclusively proprietary capital and does not manage third-party assets. This structure ensures full alignment of interests, entrepreneurial decision-making and consistency across market cycles.
                </p>
                <p>
                  The real estate business is an integral part of the Silverpine platform. It benefits from institutional investment standards, deep operational expertise and long-standing experience across multiple asset classes, combined with a selective, partnership-driven approach.
                </p>
              </div>
            </div>

            <div class="sp-arch-action-row">
              <a href="our-projects.html" class="sp-proj-btn">
                <span>Explore Our Projects</span>
                <span class="arr">&rarr;</span>
              </a>
              <a href="land-acquisition.html" class="sp-proj-btn">
                <span>Land Acquisition</span>
                <span class="arr">&rarr;</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: "OUR TEAM" — ARCHITECTURAL GRID WITH FOUR VERTICAL LINES -->
    <section class="sp-team-grid-section" id="our-team">
      <div class="sp-container">
        <div class="sp-four-line-frame sp-reveal">

          <!-- Top Header Band Aligned to the 4 Vertical Lines -->
          <div class="sp-team-head-grid">
            <div class="sp-team-head-span2">
              <span class="sp-eyebrow">Our Team</span>
              <h2 class="sp-team-heading">Family Leadership</h2>
            </div>
            <div class="sp-team-quote-cell">
              <p class="sp-team-quote-text">&ldquo;What unites us is simple: we care about what we build, and who we build it for.&rdquo;</p>
              <span class="sp-team-quote-attr">Daniel Meister &mdash; Managing Partner</span>
            </div>
          </div>

          <!-- 3 Equal Portrait Columns Framed by 4 Continuous Vertical Hairlines -->
          <div class="sp-team-three-cols">
            <article class="sp-team-col">
              <span class="sp-team-col-index">01</span>
              <a href="stefan-meister.html" class="sp-team-photo-link">
                <img src="assets/images/Stefan-Meister-hs.webp" alt="Stefan Meister — Founder & President" loading="lazy" />
              </a>
              <h3 class="sp-team-name">Stefan Meister</h3>
              <p class="sp-team-role">Founder &amp; President</p>
              <div class="sp-team-link-wrap">
                <a href="stefan-meister.html" class="sp-proj-btn">
                  <span>View Profile</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>
            </article>

            <article class="sp-team-col">
              <span class="sp-team-col-index">02</span>
              <a href="daniel-meister.html" class="sp-team-photo-link">
                <img src="assets/images/Daniel-Meister-hs.webp" alt="Daniel Meister — Managing Partner" loading="lazy" />
              </a>
              <h3 class="sp-team-name">Daniel Meister</h3>
              <p class="sp-team-role">Managing Partner</p>
              <div class="sp-team-link-wrap">
                <a href="daniel-meister.html" class="sp-proj-btn">
                  <span>View Profile</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>
            </article>

            <article class="sp-team-col">
              <span class="sp-team-col-index">03</span>
              <a href="marco-meister.html" class="sp-team-photo-link">
                <img src="assets/images/Marco-Meister.webp" alt="Marco Meister — Managing Partner" loading="lazy" />
              </a>
              <h3 class="sp-team-name">Marco Meister</h3>
              <p class="sp-team-role">Managing Partner</p>
              <div class="sp-team-link-wrap">
                <a href="marco-meister.html" class="sp-proj-btn">
                  <span>View Profile</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>
            </article>
          </div>

        </div>
      </div>
    </section>

    <!-- SECTION 6: FULL-BLEED ARCHITECTURAL PARTNERSHIP CLOSER -->
    <section class="sp-partnership-section" id="partnership" data-header-theme="dark">
      <div class="sp-partnership-bg" aria-hidden="true">
        <img src="assets/images/Domaine-de-Bellevue-Project.webp" alt="Domaine de Bellevue — Silverpine Architecture" loading="lazy" />
      </div>
      <div class="sp-partnership-scrim" aria-hidden="true"></div>

      <div class="sp-container sp-partnership-content">
        <div class="sp-reveal">
          <span class="sp-eyebrow" style="color: rgba(255,255,255,0.65);">Swiss Craft &amp; Integrity</span>
          <h2 class="sp-partnership-statement">
            We work with a select circle of partners who share our commitment to craftsmanship. Every collaboration is built on shared vision, uncompromising standards, and enduring integrity.
          </h2>
          <div class="sp-partnership-actions">
            <a href="our-projects.html" class="sp-proj-btn sp-proj-btn--light">
              <span>Explore Our Projects</span>
              <span class="arr">&rarr;</span>
            </a>
            <a href="contact-us.html" class="sp-proj-btn sp-proj-btn--light">
              <span>Start a Conversation</span>
              <span class="arr">&rarr;</span>
            </a>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- Authentic Original Silverpine 4-Column Footer -->
  {original_footer_html}

  <!-- Shared Springs Off-Screen Menu Script -->
  {shared_menu_js}

  <!-- About Page Interactions: Adaptive Header, Scroll Reveal, What We Do Switcher -->
  <script>
    document.addEventListener('DOMContentLoaded', function () {{
      // 1. Scroll Reveal Observer
      const revealEls = document.querySelectorAll('.sp-reveal');
      if ('IntersectionObserver' in window) {{
        const obs = new IntersectionObserver(function (entries) {{
          entries.forEach(function (entry) {{
            if (entry.isIntersecting) {{
              entry.target.classList.add('is-visible');
              obs.unobserve(entry.target);
            }}
          }});
        }}, {{ threshold: 0.1, rootMargin: '0px 0px -30px 0px' }});
        revealEls.forEach(function (el) {{ obs.observe(el); }});
      }} else {{
        revealEls.forEach(function (el) {{ el.classList.add('is-visible'); }});
      }}

      // 2. Adaptive Header (switches smoothly over dark/light sections)
      const header = document.getElementById('spSiteHeader');
      const darkSections = document.querySelectorAll('[data-header-theme="dark"]');

      function updateHeaderTheme() {{
        if (!header) return;
        const y = window.scrollY;
        header.classList.toggle('is-scrolled', y > 40);

        let onDark = false;
        const probeY = 48;
        darkSections.forEach(function (sec) {{
          const r = sec.getBoundingClientRect();
          if (r.top <= probeY && r.bottom >= probeY) {{
            onDark = true;
          }}
        }});
        header.classList.toggle('is-on-dark', onDark);
      }}
      window.addEventListener('scroll', updateHeaderTheme, {{ passive: true }});
      updateHeaderTheme();

      // 3. Interactive "What We Do" Switcher (imageClipIn + synchronized description under image)
      const wwdTabs = document.querySelectorAll('.sp-wwd-tab');
      const wwdSlides = document.querySelectorAll('.sp-whatwedo-slide');
      const wwdDescs = document.querySelectorAll('.sp-whatwedo-desc-panel');
      let currentWwd = 0;

      function switchWwd(newIdx) {{
        if (newIdx === currentWwd) return;

        wwdTabs.forEach(function (t, i) {{
          t.classList.toggle('is-active', i === newIdx);
        }});

        wwdDescs.forEach(function (d, i) {{
          d.classList.toggle('is-active', i === newIdx);
        }});

        const prevSlide = wwdSlides[currentWwd];
        const nextSlide = wwdSlides[newIdx];

        wwdSlides.forEach(function (s) {{ s.classList.remove('was-active'); }});
        if (prevSlide) {{
          prevSlide.classList.remove('is-active');
          prevSlide.classList.add('was-active');
        }}

        if (nextSlide) {{
          nextSlide.style.transition = 'none';
          nextSlide.style.clipPath = 'polygon(0 100%, 100% 100%, 100% 100%, 0% 100%)';
          const img = nextSlide.querySelector('img');
          if (img) {{
            img.style.transition = 'none';
            img.style.transform = 'scale(1.1)';
          }}

          void nextSlide.offsetHeight; // Force reflow

          nextSlide.style.transition = '';
          nextSlide.style.clipPath = '';
          if (img) {{
            img.style.transition = '';
            img.style.transform = '';
          }}
          nextSlide.classList.add('is-active');
        }}

        currentWwd = newIdx;
      }}

      wwdTabs.forEach(function (tab) {{
        tab.addEventListener('click', function () {{
          switchWwd(parseInt(this.getAttribute('data-wwd'), 10));
        }});
        tab.addEventListener('mouseenter', function () {{
          switchWwd(parseInt(this.getAttribute('data-wwd'), 10));
        }});
      }});
    }});
  </script>
</body>
</html>
"""

with open('about-us.html', 'w', encoding='utf-8') as f:
    f.write(about_html)

print(f"SUCCESS: Rebuilt about-us.html ({len(about_html)} bytes)")
