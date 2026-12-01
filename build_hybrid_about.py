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
  <meta property="og:title" content="About Us | Silverpine — Swiss Architectural Residences" />
  <meta property="og:description" content="Family-owned Swiss real estate developer creating generational residences defined by craftsmanship, precision, and enduring design." />
  <meta property="og:url" content="https://silverpine.ch/about-us.html" />
  <meta property="og:image" content="assets/images/silverpine-open-graph.jpg" />
  <meta property="og:site_name" content="Silverpine" />
  <meta property="og:locale" content="en_CH" />

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="About Us | Silverpine — Swiss Architectural Residences" />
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
      --sp-offwhite: #f7f6f2;
      --sp-linen: #efece6;
      --sp-charcoal: #141518;
      --sp-charcoal-deep: #121316;
      --sp-ink: #1c1c1a;
      --sp-muted: #5b5954;
      --sp-subtle: #8e877e;
      --sp-hairline: #ded9d0;
      --sp-hairline-dark: rgba(255, 255, 255, 0.12);
      --sp-gold: #c5a059;
      --font-display: "Ivy Mode", "IvyMode-Light", Didot, "Cinzel", Georgia, serif;
      --font-body: "Montserrat", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
    }}

    html {{
      scroll-behavior: smooth;
      background-color: var(--sp-offwhite);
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
      background-color: var(--sp-offwhite);
      overflow-x: hidden;
    }}

    img {{
      max-width: 100%;
      display: block;
    }}

    /* ========================================================================
       FIXED SITE HEADER (Consistent with silverpine.ch, adapts to scroll)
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
      background-color: rgba(247, 246, 242, 0.92);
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
      border-bottom-color: rgba(28, 28, 26, 0.3);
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
      transform: translateY(26px);
      transition: opacity 0.9s cubic-bezier(0.25, 0.74, 0.22, 0.99),
                  transform 0.9s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-reveal.is-visible {{
      opacity: 1;
      transform: translateY(0);
    }}

    /* Shared editorial container */
    .sp-container {{
      width: 100%;
      max-width: 1320px;
      margin: 0 auto;
      padding: 0 clamp(24px, 5vw, 64px);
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
       SECTION 1: EDITORIAL WARM STONE SUNLIT EDITORIAL HERO
       ======================================================================== */
    .sp-about-hero {{
      position: relative;
      width: 100%;
      min-height: 100vh;
      background-color: var(--sp-stone-hero);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 120px clamp(24px, 5vw, 64px) clamp(36px, 5vh, 56px);
      overflow: hidden;
    }}

    /* Sunlit organic architectural shadow video (subtle architectural sunlight) */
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

    /* Subtle architectural vertical grid lines (Swiss architectural grid) */
    .sp-grid-lines {{
      position: absolute;
      inset: 0;
      z-index: 2;
      pointer-events: none;
      max-width: 1320px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      padding: 0 clamp(24px, 5vw, 64px);
    }}

    .sp-grid-lines span {{
      border-right: 1px solid rgba(28, 28, 26, 0.06);
      height: 100%;
    }}

    .sp-grid-lines span:first-child {{
      border-left: 1px solid rgba(28, 28, 26, 0.06);
    }}

    .sp-about-hero-top {{
      position: relative;
      z-index: 5;
      max-width: 1320px;
      width: 100%;
      margin: 0 auto;
      display: grid;
      grid-template-columns: 1fr minmax(280px, 420px);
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
      max-width: 1320px;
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
       SECTION 2: DARK CHARCOAL FOUNDER PHILOSOPHY INTERLUDE (Founder Manifesto)
       ======================================================================== */
    .sp-philosophy-section {{
      position: relative;
      background-color: var(--sp-charcoal);
      color: #f4f1eb;
      padding: clamp(96px, 13vh, 165px) 0;
      overflow: hidden;
    }}

    .sp-philosophy-inner {{
      display: grid;
      grid-template-columns: 280px 1fr;
      gap: clamp(32px, 6vw, 96px);
      align-items: start;
    }}

    .sp-philosophy-meta {{
      display: flex;
      flex-direction: column;
      gap: 20px;
      padding-top: 12px;
    }}

    .sp-quote-glyph {{
      font-family: var(--font-display);
      font-size: 84px;
      line-height: 0.6;
      color: var(--sp-gold);
      opacity: 0.75;
      user-select: none;
    }}

    .sp-philosophy-label {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: rgba(244, 241, 235, 0.52);
    }}

    .sp-philosophy-quote {{
      font-family: var(--font-display);
      font-size: clamp(26px, 3.2vw, 46px);
      font-weight: 300;
      line-height: 1.24;
      letter-spacing: -0.015em;
      color: #f7f6f2;
      margin: 0 0 42px 0;
    }}

    .sp-philosophy-author {{
      display: flex;
      align-items: center;
      gap: 20px;
      padding-top: 28px;
      border-top: 1px solid var(--sp-hairline-dark);
    }}

    .sp-author-avatar {{
      width: 56px;
      height: 56px;
      border-radius: 50%;
      object-fit: cover;
      object-position: top center;
      border: 1px solid rgba(255, 255, 255, 0.16);
    }}

    .sp-author-name {{
      font-size: 13px;
      font-weight: 500;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #ffffff;
      margin: 0 0 4px 0;
    }}

    .sp-author-role {{
      font-family: var(--font-display);
      font-size: 16px;
      color: rgba(244, 241, 235, 0.62);
      margin: 0;
    }}

    /* ========================================================================
       SECTION 3: INTERACTIVE "WHAT WE DO" PILLARS (Interactive Pillar Showcase)
       ======================================================================== */
    .sp-pillars-section {{
      background-color: var(--sp-offwhite);
      padding: clamp(96px, 12vh, 150px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-pillars-header {{
      display: grid;
      grid-template-columns: 280px 1fr;
      gap: clamp(24px, 5vw, 80px);
      align-items: end;
      margin-bottom: clamp(48px, 7vh, 84px);
      padding-bottom: 36px;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-pillars-lead {{
      font-family: var(--font-display);
      font-size: clamp(26px, 3vw, 42px);
      font-weight: 300;
      line-height: 1.2;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 0;
      max-width: 720px;
    }}

    .sp-pillars-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: clamp(40px, 6vw, 96px);
      align-items: center;
    }}

    .sp-pillar-tabs {{
      display: flex;
      flex-direction: column;
    }}

    .sp-pillar-item {{
      border-bottom: 1px solid var(--sp-hairline);
      padding: 26px 0;
      cursor: pointer;
      transition: opacity 0.35s ease;
    }}

    .sp-pillar-item:first-child {{
      border-top: 1px solid var(--sp-hairline);
    }}

    .sp-pillar-item-head {{
      display: flex;
      align-items: baseline;
      gap: 24px;
    }}

    .sp-pillar-num {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.2em;
      color: var(--sp-subtle);
      transition: color 0.35s ease;
    }}

    .sp-pillar-item.is-active .sp-pillar-num {{
      color: var(--sp-gold);
    }}

    .sp-pillar-title {{
      font-family: var(--font-display);
      font-size: clamp(24px, 2.4vw, 34px);
      font-weight: 300;
      line-height: 1.15;
      color: var(--sp-ink);
      opacity: 0.42;
      margin: 0;
      transition: opacity 0.35s ease, transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-pillar-item:hover .sp-pillar-title,
    .sp-pillar-item.is-active .sp-pillar-title {{
      opacity: 1;
      transform: translateX(6px);
    }}

    .sp-pillar-body {{
      max-height: 0;
      overflow: hidden;
      opacity: 0;
      padding-left: 42px;
      transition: max-height 0.55s cubic-bezier(0.25, 0.74, 0.22, 0.99),
                  opacity 0.45s ease,
                  margin-top 0.45s ease;
    }}

    .sp-pillar-item.is-active .sp-pillar-body {{
      max-height: 300px;
      opacity: 1;
      margin-top: 18px;
    }}

    .sp-pillar-text {{
      font-size: 14.5px;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0 0 22px 0;
      max-width: 480px;
    }}

    /* Right column architectural image stage with exact Springs imageClipIn animation */
    .sp-pillar-media-stage {{
      position: relative;
      width: 100%;
      aspect-ratio: 4 / 5;
      overflow: hidden;
      background-color: var(--sp-linen);
    }}

    .sp-pillar-slide {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      visibility: hidden;
      z-index: 1;
      clip-path: polygon(0 100%, 100% 100%, 100% 100%, 0% 100%);
    }}

    .sp-pillar-slide img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      transform: scale(1.1);
      will-change: transform, clip-path;
    }}

    .sp-pillar-slide.is-active {{
      visibility: visible;
      z-index: 3;
      clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%);
      transition: clip-path 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-pillar-slide.is-active img {{
      transform: scale(1.0);
      transition: transform 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-pillar-slide.was-active {{
      visibility: visible;
      z-index: 2;
      clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%);
    }}

    /* ========================================================================
       SECTION 4: OUR HERITAGE & SWISS ROOTS (Authentic silverpine.ch History)
       ======================================================================== */
    .sp-history-section {{
      background-color: var(--sp-linen);
      padding: clamp(96px, 12vh, 148px) 0;
    }}

    .sp-history-grid {{
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: clamp(40px, 7vw, 110px);
      align-items: center;
    }}

    .sp-history-title {{
      font-family: var(--font-display);
      font-size: clamp(32px, 3.8vw, 52px);
      font-weight: 300;
      line-height: 1.12;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 18px 0 36px 0;
    }}

    .sp-history-copy {{
      font-size: 15px;
      line-height: 1.85;
      color: var(--sp-muted);
      margin: 0 0 22px 0;
    }}

    .sp-history-stats {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 24px;
      margin-top: 40px;
      padding-top: 32px;
      border-top: 1px solid #d5cfc4;
    }}

    .sp-stat-val {{
      font-family: var(--font-display);
      font-size: clamp(26px, 2.6vw, 36px);
      font-weight: 300;
      color: var(--sp-ink);
      line-height: 1;
      margin-bottom: 8px;
    }}

    .sp-stat-lbl {{
      font-size: 11px;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      line-height: 1.45;
    }}

    .sp-history-visual {{
      display: flex;
      flex-direction: column;
      gap: 28px;
    }}

    .sp-history-photo-frame {{
      width: 100%;
      aspect-ratio: 4 / 4.4;
      overflow: hidden;
      background-color: #dcd7ce;
    }}

    .sp-history-photo-frame img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
    }}

    .sp-daniel-quote {{
      border-left: 1px solid var(--sp-gold);
      padding-left: 22px;
      margin: 0;
    }}

    .sp-daniel-quote p {{
      font-family: var(--font-display);
      font-size: clamp(19px, 1.7vw, 24px);
      font-weight: 300;
      line-height: 1.38;
      color: var(--sp-ink);
      margin: 0 0 10px 0;
    }}

    .sp-daniel-quote footer {{
      font-size: 11px;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    /* ========================================================================
       SECTION 5: FOUR CORE VALUES (Swiss Architectural Grid — No Clunky Accordions)
       ======================================================================== */
    .sp-values-section {{
      background-color: var(--sp-offwhite);
      padding: clamp(92px, 11vh, 140px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-values-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 32px;
      margin-bottom: 56px;
      flex-wrap: wrap;
    }}

    .sp-values-heading {{
      font-family: var(--font-display);
      font-size: clamp(32px, 3.6vw, 50px);
      font-weight: 300;
      line-height: 1.1;
      color: var(--sp-ink);
      margin: 14px 0 0 0;
    }}

    .sp-values-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      border-top: 1px solid var(--sp-hairline);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-value-card {{
      padding: 40px 30px 44px;
      border-right: 1px solid var(--sp-hairline);
      display: flex;
      flex-direction: column;
      gap: 18px;
      transition: background-color 0.4s ease;
    }}

    .sp-value-card:last-child {{
      border-right: none;
    }}

    .sp-value-card:hover {{
      background-color: rgba(239, 236, 230, 0.55);
    }}

    .sp-value-index {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.22em;
      color: var(--sp-gold);
    }}

    .sp-value-name {{
      font-family: var(--font-display);
      font-size: 28px;
      font-weight: 300;
      color: var(--sp-ink);
      margin: 0;
    }}

    .sp-value-desc {{
      font-size: 13.5px;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0;
    }}

    /* ========================================================================
       SECTION 6: LEADERSHIP — THE MEISTER FAMILY (Editorial Portrait Gallery)
       ======================================================================== */
    .sp-team-section {{
      background-color: var(--sp-offwhite);
      padding: clamp(96px, 12vh, 148px) 0;
    }}

    .sp-team-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      margin-bottom: 60px;
      gap: 28px;
      flex-wrap: wrap;
    }}

    .sp-team-heading {{
      font-family: var(--font-display);
      font-size: clamp(32px, 3.8vw, 52px);
      font-weight: 300;
      line-height: 1.1;
      color: var(--sp-ink);
      margin: 14px 0 0 0;
    }}

    .sp-team-sub {{
      font-size: 14.5px;
      line-height: 1.75;
      color: var(--sp-muted);
      max-width: 420px;
      margin: 0;
    }}

    .sp-team-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: clamp(24px, 3.2vw, 44px);
    }}

    .sp-team-card {{
      display: flex;
      flex-direction: column;
    }}

    .sp-team-photo-link {{
      display: block;
      width: 100%;
      aspect-ratio: 3 / 3.85;
      overflow: hidden;
      background-color: var(--sp-linen);
      margin-bottom: 24px;
    }}

    .sp-team-photo-link img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
      transition: transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-team-card:hover .sp-team-photo-link img {{
      transform: scale(1.04);
    }}

    .sp-team-name {{
      font-family: var(--font-display);
      font-size: 28px;
      font-weight: 300;
      color: var(--sp-ink);
      margin: 0 0 6px 0;
    }}

    .sp-team-role {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin: 0 0 20px 0;
    }}

    /* ========================================================================
       SECTION 7: FULL-BLEED ARCHITECTURAL PARTNERSHIP INTERLUDE (Swiss Partnership Finale)
       ======================================================================== */
    .sp-partnership-section {{
      position: relative;
      width: 100%;
      min-height: 82vh;
      display: flex;
      align-items: center;
      padding: clamp(96px, 12vh, 148px) 0;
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
      background: linear-gradient(180deg, rgba(18, 19, 22, 0.62) 0%, rgba(18, 19, 22, 0.52) 50%, rgba(18, 19, 22, 0.82) 100%);
    }}

    .sp-partnership-content {{
      position: relative;
      z-index: 5;
      width: 100%;
    }}

    .sp-partnership-statement {{
      font-family: var(--font-display);
      font-size: clamp(28px, 3.8vw, 54px);
      font-weight: 300;
      line-height: 1.18;
      letter-spacing: -0.015em;
      color: #ffffff;
      max-width: 920px;
      margin: 22px 0 42px 0;
    }}

    .sp-partnership-actions {{
      display: flex;
      align-items: center;
      gap: 36px;
      flex-wrap: wrap;
      margin-bottom: 64px;
    }}

    .sp-project-cards-row {{
      display: grid;
      grid-template-columns: repeat(2, minmax(260px, 380px));
      gap: 20px;
      padding-top: 40px;
      border-top: 1px solid rgba(255, 255, 255, 0.16);
    }}

    .sp-project-pill-card {{
      display: flex;
      align-items: center;
      gap: 20px;
      padding: 18px 22px;
      background: rgba(18, 19, 22, 0.45);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.14);
      text-decoration: none;
      color: #ffffff;
      transition: border-color 0.35s ease, background-color 0.35s ease, transform 0.35s ease;
    }}

    .sp-project-pill-card:hover {{
      border-color: rgba(255, 255, 255, 0.45);
      background: rgba(18, 19, 22, 0.72);
      transform: translateY(-2px);
    }}

    .sp-project-pill-idx {{
      font-size: 11px;
      letter-spacing: 0.18em;
      color: var(--sp-gold);
      padding-right: 18px;
      border-right: 1px solid rgba(255, 255, 255, 0.16);
    }}

    .sp-project-pill-name {{
      font-family: var(--font-display);
      font-size: 20px;
      font-weight: 300;
      margin: 0 0 3px 0;
      color: #ffffff;
    }}

    .sp-project-pill-loc {{
      font-size: 11px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.62);
      margin: 0;
    }}

    /* ========================================================================
       RESPONSIVE BREAKPOINTS
       ======================================================================== */
    @media (max-width: 1024px) {{
      .sp-philosophy-inner,
      .sp-pillars-header,
      .sp-pillars-grid,
      .sp-history-grid {{
        grid-template-columns: 1fr;
      }}
      .sp-values-grid {{
        grid-template-columns: repeat(2, 1fr);
      }}
      .sp-value-card:nth-child(2) {{
        border-right: none;
      }}
      .sp-value-card:nth-child(1),
      .sp-value-card:nth-child(2) {{
        border-bottom: 1px solid var(--sp-hairline);
      }}
      .sp-pillar-media-stage {{
        aspect-ratio: 16 / 10;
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
      .sp-values-grid,
      .sp-team-grid,
      .sp-project-cards-row {{
        grid-template-columns: 1fr;
      }}
      .sp-value-card {{
        border-right: none;
        border-bottom: 1px solid var(--sp-hairline);
        padding: 32px 0;
      }}
      .sp-value-card:last-child {{
        border-bottom: none;
      }}
      .sp-history-stats {{
        grid-template-columns: 1fr;
        gap: 20px;
      }}
      .sp-pillar-body {{
        padding-left: 0;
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

    <!-- SECTION 1: WARM STONE SUNLIT EDITORIAL HERO (Warm Stone Editorial Hero) -->
    <section class="sp-about-hero" id="about-hero">
      <div class="sp-hero-shadow-wrap" aria-hidden="true">
        <video autoplay muted loop playsinline poster="assets/images/shadow_about_01.webp" class="sp-hero-shadow-video">
          <source src="assets/video/shadow_about.webm" type="video/webm" />
        </video>
      </div>
      <div class="sp-grid-lines" aria-hidden="true">
        <span></span><span></span><span></span>
      </div>

      <div class="sp-about-hero-top">
        <div class="sp-hero-kicker">Silverpine Group AG &middot; Nidwalden, Switzerland</div>
        <p class="sp-hero-manifesto">
          Silverpine is a privately held, family-owned property developer based in Central Switzerland. We focus on a select number of exceptional residences — each defined by forward-thinking architecture, Minergie craftsmanship, and enduring generational value.
        </p>
      </div>

      <div class="sp-about-hero-center">
        <h1 class="sp-about-hero-title">
          A Developer Building<br />For Generations
        </h1>
      </div>

      <div class="sp-about-hero-bottom">
        <a href="#philosophy" class="sp-hero-scroll-circle" aria-label="Scroll to Our Philosophy">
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

    <!-- SECTION 2: DARK CHARCOAL FOUNDER PHILOSOPHY INTERLUDE -->
    <section class="sp-philosophy-section" id="philosophy" data-header-theme="dark">
      <div class="sp-container">
        <div class="sp-philosophy-inner sp-reveal">
          <div class="sp-philosophy-meta">
            <span class="sp-quote-glyph">&ldquo;</span>
            <span class="sp-philosophy-label">Our Philosophy</span>
          </div>
          <div>
            <blockquote class="sp-philosophy-quote">
              At Silverpine, integrity, quality, and discretion are the foundation of everything we do. We uphold the highest Swiss standards &mdash; partnering with world-class architects, designers, and master builders to pursue excellence in every architectural detail.
            </blockquote>
            <div class="sp-philosophy-author">
              <img src="assets/images/Stefan-Meister-hs.webp" alt="Stefan Meister" class="sp-author-avatar" loading="lazy" />
              <div>
                <div class="sp-author-name">Stefan Meister</div>
                <div class="sp-author-role">Founder &amp; President, Silverpine Group AG</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 3: INTERACTIVE "WHAT WE DO" PILLAR SHOWCASE (Interactive Pillar Showcase) -->
    <section class="sp-pillars-section" id="what-we-do">
      <div class="sp-container">
        <div class="sp-pillars-header sp-reveal">
          <span class="sp-eyebrow">What We Do</span>
          <h2 class="sp-pillars-lead">
            Project development driven by vision, architectural discipline, and Swiss precision.
          </h2>
        </div>

        <div class="sp-pillars-grid">
          <div class="sp-pillar-tabs sp-reveal" id="spPillarTabs">
            <div class="sp-pillar-item is-active" data-pillar="0">
              <div class="sp-pillar-item-head">
                <span class="sp-pillar-num">01</span>
                <h3 class="sp-pillar-title">Architectural Development</h3>
              </div>
              <div class="sp-pillar-body">
                <p class="sp-pillar-text">
                  We identify rare locations across Lake Geneva, Canton de Vaud, and Central Switzerland, creating architectural concepts that elevate their natural setting. From feasibility to turnkey handover, we deliver bespoke residences built to endure for generations.
                </p>
                <a href="our-projects.html" class="sp-proj-btn">
                  <span>Explore Our Projects</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>
            </div>

            <div class="sp-pillar-item" data-pillar="1">
              <div class="sp-pillar-item-head">
                <span class="sp-pillar-num">02</span>
                <h3 class="sp-pillar-title">Land Acquisition &amp; Advisory</h3>
              </div>
              <div class="sp-pillar-body">
                <p class="sp-pillar-text">
                  Backed by proprietary family capital, we evaluate off-market plots and legacy estates with speed and absolute confidentiality &mdash; offering discreet guidance on site potential, zoning strategy, and long-term value preservation.
                </p>
                <a href="land-acquisition.html" class="sp-proj-btn">
                  <span>Explore Land Acquisition</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>
            </div>

            <div class="sp-pillar-item" data-pillar="2">
              <div class="sp-pillar-item-head">
                <span class="sp-pillar-num">03</span>
                <h3 class="sp-pillar-title">Bespoke Stewardship</h3>
              </div>
              <div class="sp-pillar-body">
                <p class="sp-pillar-text">
                  We work directly with a select circle of homeowners, architects, and local Swiss authorities. Every decision is guided by direct personal accountability, natural materials, and a deep understanding of how families truly live.
                </p>
                <a href="contact-us.html" class="sp-proj-btn">
                  <span>Speak With Our Team</span>
                  <span class="arr">&rarr;</span>
                </a>
              </div>
            </div>
          </div>

          <div class="sp-pillar-media-stage sp-reveal" id="spPillarMedia">
            <div class="sp-pillar-slide is-active" data-pillar="0">
              <img src="assets/images/image05_sejour-2_final_cropped_processed_by_imagy-1-scaled.webp" alt="Silverpine Swiss Architectural Interior" loading="lazy" />
            </div>
            <div class="sp-pillar-slide" data-pillar="1">
              <img src="assets/images/interiors-vallon.webp" alt="Silverpine Craftsmanship and Interior Design" loading="lazy" />
            </div>
            <div class="sp-pillar-slide" data-pillar="2">
              <img src="assets/images/outdoor-vallon.webp" alt="Silverpine Private Terrace and Gardens" loading="lazy" />
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: OUR HISTORY & FAMILY CAPITAL (Authentic silverpine.ch Heritage) -->
    <section class="sp-history-section" id="history">
      <div class="sp-container">
        <div class="sp-history-grid">
          <div class="sp-reveal">
            <span class="sp-eyebrow">Our History</span>
            <h2 class="sp-history-title">
              Rooted in Nidwalden.<br />Guided by patient capital.
            </h2>
            <p class="sp-history-copy">
              Silverpine AG is a Swiss, family-owned investment group founded in 2019 by Stefan and Rosa Meister. The group was established to invest and steward the family&rsquo;s assets in line with a disciplined, diversified, and strategically defined asset allocation. Silverpine pursues a very long-term, multi-generational investment horizon, with a clear focus on capital preservation, prudent risk management, and sustainable value creation.
            </p>
            <p class="sp-history-copy">
              Today, Silverpine is active across financial investments, technology, and real estate development. The group invests exclusively proprietary capital and does not manage third-party assets &mdash; ensuring complete alignment of interests, agile entrepreneurial decision-making, and unwavering consistency across market cycles.
            </p>

            <div class="sp-history-stats">
              <div>
                <div class="sp-stat-val">2019</div>
                <div class="sp-stat-lbl">Founded in Nidwalden</div>
              </div>
              <div>
                <div class="sp-stat-val">100%</div>
                <div class="sp-stat-lbl">Proprietary Family Capital</div>
              </div>
              <div>
                <div class="sp-stat-val">Swiss</div>
                <div class="sp-stat-lbl">Lake Geneva &amp; Central CH</div>
              </div>
            </div>
          </div>

          <div class="sp-history-visual sp-reveal">
            <div class="sp-history-photo-frame">
              <img src="assets/images/Untitled-design-62_cropped_processed_by_imagy.png" alt="Stefan Meister and Marco Meister — Silverpine Group" loading="lazy" />
            </div>
            <blockquote class="sp-daniel-quote">
              <p>&ldquo;What unites us is simple: we care about what we build, and who we build it for.&rdquo;</p>
              <footer>Daniel Meister &mdash; Managing Partner</footer>
            </blockquote>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: FOUR CORE VALUES (Swiss Architectural Hairline Grid) -->
    <section class="sp-values-section" id="values">
      <div class="sp-container">
        <div class="sp-values-head sp-reveal">
          <div>
            <span class="sp-eyebrow">Our Values</span>
            <h2 class="sp-values-heading">Four Principles Behind Every Home</h2>
          </div>
        </div>

        <div class="sp-values-grid sp-reveal">
          <div class="sp-value-card">
            <span class="sp-value-index">01</span>
            <h3 class="sp-value-name">Integrity</h3>
            <p class="sp-value-desc">
              We conduct our activities with a strong sense of responsibility and transparency, ensuring that our decisions are consistent, well-considered, and aligned with the long-term interests of our partners, clients, and communities.
            </p>
          </div>

          <div class="sp-value-card">
            <span class="sp-value-index">02</span>
            <h3 class="sp-value-name">Precision</h3>
            <p class="sp-value-desc">
              We maintain a high level of involvement throughout the development process, applying rigorous standards to planning, execution, and delivery, with close attention to detail and quality at every stage.
            </p>
          </div>

          <div class="sp-value-card">
            <span class="sp-value-index">03</span>
            <h3 class="sp-value-name">Partnership</h3>
            <p class="sp-value-desc">
              We believe that successful projects are built through enduring relationships, and we work closely with architects, consultants, authorities, and clients to foster collaboration, trust, and shared objectives.
            </p>
          </div>

          <div class="sp-value-card">
            <span class="sp-value-index">04</span>
            <h3 class="sp-value-name">Responsibility</h3>
            <p class="sp-value-desc">
              We take a long-term, sustainable approach to development, considering the lasting impact of our projects on their environment, their users, and the urban fabric over time.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: LEADERSHIP — THE MEISTER FAMILY -->
    <section class="sp-team-section" id="team">
      <div class="sp-container">
        <div class="sp-team-header sp-reveal">
          <div>
            <span class="sp-eyebrow">Our Team</span>
            <h2 class="sp-team-heading">Family Leadership</h2>
          </div>
          <p class="sp-team-sub">
            Every Silverpine development carries our family name and personal commitment from initial site acquisition through final key handover.
          </p>
        </div>

        <div class="sp-team-grid">
          <article class="sp-team-card sp-reveal">
            <a href="stefan-meister.html" class="sp-team-photo-link">
              <img src="assets/images/Stefan-Meister-hs.webp" alt="Stefan Meister — Founder & President" loading="lazy" />
            </a>
            <h3 class="sp-team-name">Stefan Meister</h3>
            <p class="sp-team-role">Founder &amp; President</p>
            <div>
              <a href="stefan-meister.html" class="sp-proj-btn">
                <span>View Profile</span>
                <span class="arr">&rarr;</span>
              </a>
            </div>
          </article>

          <article class="sp-team-card sp-reveal">
            <a href="daniel-meister.html" class="sp-team-photo-link">
              <img src="assets/images/Daniel-Meister-hs.webp" alt="Daniel Meister — Managing Partner" loading="lazy" />
            </a>
            <h3 class="sp-team-name">Daniel Meister</h3>
            <p class="sp-team-role">Managing Partner</p>
            <div>
              <a href="daniel-meister.html" class="sp-proj-btn">
                <span>View Profile</span>
                <span class="arr">&rarr;</span>
              </a>
            </div>
          </article>

          <article class="sp-team-card sp-reveal">
            <a href="marco-meister.html" class="sp-team-photo-link">
              <img src="assets/images/Marco-Meister.webp" alt="Marco Meister — Managing Partner" loading="lazy" />
            </a>
            <h3 class="sp-team-name">Marco Meister</h3>
            <p class="sp-team-role">Managing Partner</p>
            <div>
              <a href="marco-meister.html" class="sp-proj-btn">
                <span>View Profile</span>
                <span class="arr">&rarr;</span>
              </a>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- SECTION 7: FULL-BLEED ARCHITECTURAL PARTNERSHIP INTERLUDE (Swiss Partnership Finale) -->
    <section class="sp-partnership-section" id="partnership" data-header-theme="dark">
      <div class="sp-partnership-bg" aria-hidden="true">
        <img src="assets/images/Domaine-de-Bellevue-Project.webp" alt="Domaine de Bellevue — Silverpine Architecture" loading="lazy" />
      </div>
      <div class="sp-partnership-scrim" aria-hidden="true"></div>

      <div class="sp-container sp-partnership-content">
        <div class="sp-reveal">
          <span class="sp-eyebrow" style="color: rgba(255,255,255,0.65);">Swiss Craft &amp; Partnership</span>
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

          <div class="sp-project-cards-row">
            <a href="domaine-de-bellevue.html" class="sp-project-pill-card">
              <span class="sp-project-pill-idx">P1</span>
              <div>
                <div class="sp-project-pill-name">Domaine de Bellevue</div>
                <div class="sp-project-pill-loc">Tr&eacute;lex &middot; Canton de Vaud</div>
              </div>
            </a>
            <a href="villas-de-vallon.html" class="sp-project-pill-card">
              <span class="sp-project-pill-idx">P2</span>
              <div>
                <div class="sp-project-pill-name">Villas du Vallon</div>
                <div class="sp-project-pill-loc">Nyon &middot; Lake Geneva</div>
              </div>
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

  <!-- About Page Interactions: Adaptive Header, Scroll Reveal, Interactive Pillars -->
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
        }}, {{ threshold: 0.12, rootMargin: '0px 0px -40px 0px' }});
        revealEls.forEach(function (el) {{ obs.observe(el); }});
      }} else {{
        revealEls.forEach(function (el) {{ el.classList.add('is-visible'); }});
      }}

      // 2. Adaptive Header (switches cleanly over dark/light sections)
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

      // 3. Interactive "What We Do" Pillars with exact Springs imageClipIn wipe
      const pillarTabs = document.querySelectorAll('.sp-pillar-item');
      const pillarSlides = document.querySelectorAll('.sp-pillar-slide');
      let activePillar = 0;

      function switchPillar(newIdx) {{
        if (newIdx === activePillar) return;

        pillarTabs.forEach(function (tab, i) {{
          tab.classList.toggle('is-active', i === newIdx);
        }});

        const prevSlide = pillarSlides[activePillar];
        const nextSlide = pillarSlides[newIdx];

        pillarSlides.forEach(function (s) {{ s.classList.remove('was-active'); }});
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

        activePillar = newIdx;
      }}

      pillarTabs.forEach(function (tab) {{
        tab.addEventListener('click', function () {{
          const idx = parseInt(this.getAttribute('data-pillar'), 10);
          switchPillar(idx);
        }});
        tab.addEventListener('mouseenter', function () {{
          const idx = parseInt(this.getAttribute('data-pillar'), 10);
          switchPillar(idx);
        }});
      }});
    }});
  </script>
</body>
</html>
"""

with open('about-us.html', 'w', encoding='utf-8') as f:
    f.write(about_html)

print(f"SUCCESS: Built hybrid luxury Editorial Swiss about-us.html ({len(about_html)} bytes)")
