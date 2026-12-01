import re
import os

# Pull shared Springs menu HTML, authentic Silverpine footer HTML, and shared CSS/JS from build_legacy_v3.py
with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    v3_code = f.read()

from build_legacy_v3 import springs_menu_html, original_footer_html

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
      --sp-stone-hero: #d8d8d8;
      --sp-white: #ffffff;
      --sp-ivory-paper: #f4f4f4;
      --sp-charcoal: #2d2d2d;
      --sp-ink: #2d2d2d;
      --sp-muted: #555555;
      --sp-subtle: #80837f;
      --sp-hairline: #e2e2e2;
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
      padding: 24px clamp(24px, 4vw, 56px);
      transition: background-color 0.4s ease, padding 0.4s ease, border-color 0.4s ease;
      border-bottom: 1px solid transparent;
    }}

    .sp-site-header.is-scrolled {{
      background-color: rgba(255, 255, 255, 0.92);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      padding: 16px clamp(24px, 4vw, 56px);
      border-bottom-color: rgba(45, 45, 45, 0.08);
    }}

    .sp-site-header.is-on-dark {{
      background-color: transparent;
      backdrop-filter: none;
      -webkit-backdrop-filter: none;
      border-bottom-color: transparent;
    }}
    .sp-site-header.is-scrolled.is-on-dark {{
      background-color: rgba(45, 45, 45, 0.92);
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
      height: 32px;
      width: auto;
      filter: brightness(0);
      transition: filter 0.35s ease;
    }}

    @media (max-width: 768px) {{
      .sp-header-logo img {{
        height: 24px;
      }}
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
       UNIFIED EDITORIAL BUTTON — EXACT IMAGE 3 STYLE (LABEL     ↗ / LINE)
       ======================================================================== */
    .sp-proj-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: space-between;
      min-width: 175px;
      gap: 36px;
      padding: 8px 0 9px 0;
      border: none;
      border-bottom: 1px solid rgba(45, 45, 45, 0.38);
      border-radius: 0;
      background: transparent;
      font-family: var(--font-body);
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #2d2d2d;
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
      background-color: #2d2d2d;
      transition: width 0.38s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-proj-btn:hover::after {{
      width: 100%;
    }}

    .sp-proj-btn span.arr {{
      display: inline-block;
      font-size: 13px;
      font-weight: 400;
      color: #2d2d2d;
      line-height: 1;
      transition: transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99), color 0.35s ease;
    }}

    .sp-proj-btn:hover span.arr {{
      transform: translate(3px, -3px);
      color: #000000;
    }}

    .sp-proj-btn--light,
    .sp-menu-top-contact {{
      color: #ffffff !important;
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
      color: #ffffff !important;
    }}

    .sp-proj-btn--light:hover span.arr,
    .sp-menu-top-contact:hover span.arr {{
      color: #ffffff !important;
      transform: translate(3px, -3px) !important;
    }}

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

    /* ========================================================================
       SECTION 1: IMAGE 1 EXACT HERO
       Warm stone backdrop, dappled sunlight shadow, center vertical + 2 diagonal
       hairlines, 4-line tightly stacked centered title, SCROLL TO EXPLORE
       ======================================================================== */
    .sp-about-hero {{
      position: relative;
      width: 100%;
      height: 100vh;
      min-height: 700px;
      background-color: var(--sp-stone-hero);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 108px clamp(24px, 3.8vw, 52px) 28px;
      overflow: hidden;
    }}

    .sp-hero-shadow-wrap {{
      position: absolute;
      inset: 0;
      z-index: 1;
      pointer-events: none;
      overflow: hidden;
    }}

    .sp-hero-bg-photo {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 45%;
    }}

    .sp-hero-photo-scrim {{
      position: absolute;
      inset: 0;
      background:
        linear-gradient(180deg, rgba(16, 22, 30, 0.44) 0%, rgba(16, 22, 30, 0.24) 45%, rgba(16, 22, 30, 0.56) 100%),
        radial-gradient(ellipse at center, rgba(16, 22, 30, 0.22) 0%, rgba(16, 22, 30, 0.05) 70%);
    }}

    /* Exact geometric architectural construction lines from Image 1 */
    .sp-hero-geo-lines {{
      position: absolute;
      inset: 0;
      z-index: 2;
      pointer-events: none;
    }}

    .sp-hero-geo-lines svg {{
      width: 100%;
      height: 100%;
      display: block;
    }}

    .sp-about-hero-top {{
      position: relative;
      z-index: 5;
      width: 100%;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 32px;
    }}

    .sp-hero-kicker {{
      font-size: 10.5px;
      font-weight: 600;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.92);
      text-shadow: 0 1px 10px rgba(0, 0, 0, 0.28);
    }}

    .sp-hero-manifesto {{
      font-size: clamp(12.5px, 0.95vw, 14px);
      line-height: 1.62;
      color: rgba(255, 255, 255, 0.92);
      margin: 0;
      max-width: 350px;
      margin-right: clamp(0px, 6vw, 90px);
      font-weight: 400;
      text-shadow: 0 1px 12px rgba(0, 0, 0, 0.32);
    }}

    .sp-about-hero-center {{
      position: relative;
      z-index: 5;
      margin: auto;
      text-align: center;
    }}

    /* Exact 4-line sculptural stacked title from Image 1 over original Swiss lake hero */
    .sp-about-hero-title {{
      font-family: var(--font-display);
      font-size: clamp(46px, 5.6vw, 80px);
      font-weight: 300;
      line-height: 0.93;
      letter-spacing: -0.02em;
      color: #ffffff;
      margin: 0;
      text-align: center;
      text-shadow: 0 4px 32px rgba(0, 0, 0, 0.34);
    }}

    .sp-about-hero-bottom {{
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
      text-shadow: 0 1px 8px rgba(0, 0, 0, 0.28);
    }}

    .sp-scroll-explore-link:hover {{
      opacity: 0.5;
    }}

    /* ========================================================================
       SECTION 2: CENTERED FOUNDER QUOTE (Stefan Meister)
       Pure white background (#ffffff), zero orange/gold marks, scroll-scrubbed
       word-by-word illumination from muted stone to deep charcoal ink
       ======================================================================== */
    .sp-quote-section {{
      position: relative;
      height: 190vh;
      background-color: var(--sp-white);
      color: var(--sp-ink);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-quote-sticky {{
      position: sticky;
      top: 0;
      height: 100vh;
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: clamp(84px, 10vh, 130px) 0;
      background-color: var(--sp-white);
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

    .sp-quote-label {{
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 34px;
    }}

    .sp-quote-statement {{
      font-family: var(--font-display);
      font-size: clamp(26px, 3.1vw, 46px);
      font-weight: 300;
      line-height: 1.3;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 0 0 48px 0;
    }}

    .sp-scroll-word {{
      display: inline;
      color: rgba(45, 45, 45, 0.14);
      will-change: color;
    }}

    .sp-quote-author-wrap {{
      opacity: 0.18;
      transform: translateY(10px);
      will-change: opacity, transform;
    }}

    .sp-quote-author-name {{
      font-size: 13px;
      font-weight: 500;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--sp-ink);
      margin: 0 0 6px 0;
    }}

    .sp-quote-author-role {{
      font-family: var(--font-display);
      font-size: 17px;
      font-weight: 300;
      color: var(--sp-muted);
      margin: 0;
    }}

    @media (max-width: 900px) {{
      .sp-quote-section {{
        height: auto;
      }}
      .sp-quote-sticky {{
        position: relative;
        height: auto;
        padding: 96px 0;
      }}
    }}

    /* ========================================================================
       SECTION 3: IMAGE 2 EXACT PINNED SCROLL SLIDER ("WHAT WE DO")
       - 300vh scroll runway with 100vh sticky viewport
       - PURE WHITE BACKGROUND (#ffffff) & DARK TEXT (#2d2d2d)
       - Live animated vertical scroll progress bar along center seam
       - Subtle diagonal hairline on left half
       - Text positioned DIRECTLY UNDER THE IMAGE (never cut off at far left)
       ======================================================================== */
    .sp-wwd-scroll-track {{
      position: relative;
      height: 300vh;
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-wwd-sticky {{
      position: sticky;
      top: 0;
      height: 100vh;
      width: 100%;
      background-color: var(--sp-white);
      color: var(--sp-ink);
      overflow: hidden;
    }}

    /* Center vertical seam + live scroll progress indicator + diagonal hairline */
    .sp-wwd-lines {{
      position: absolute;
      inset: 0;
      pointer-events: none;
      z-index: 2;
    }}

    .sp-wwd-center-line {{
      position: absolute;
      top: 0;
      bottom: 0;
      left: 50%;
      width: 1px;
      background-color: #e2e2e2;
    }}

    .sp-wwd-progress-bar {{
      position: absolute;
      top: 0;
      left: 50%;
      width: 2px;
      margin-left: -0.5px;
      height: calc(var(--wwd-progress, 0.08) * 100%);
      background-color: var(--sp-ink);
      transition: height 0.12s linear;
    }}

    .sp-wwd-diag-svg {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
    }}

    .sp-wwd-layout {{
      position: relative;
      z-index: 4;
      display: grid;
      grid-template-columns: 1fr 1fr;
      width: 100%;
      height: 100%;
    }}

    /* Left Half: Eyebrow top-left, then centered Image + Description directly beneath it */
    .sp-wwd-left {{
      height: 100%;
      padding: 96px clamp(24px, 4vw, 60px) 44px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .sp-wwd-media-stack {{
      width: 100%;
      max-width: 390px;
      margin: auto;
      display: flex;
      flex-direction: column;
    }}

    .sp-wwd-img-stage {{
      position: relative;
      width: 100%;
      aspect-ratio: 3 / 3.55;
      overflow: hidden;
      background-color: #f4f4f4;
      margin-bottom: 24px;
    }}

    .sp-wwd-slide {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      visibility: hidden;
      z-index: 1;
      clip-path: polygon(0 100%, 100% 100%, 100% 100%, 0% 100%);
    }}

    .sp-wwd-slide img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      transform: scale(1.1);
      will-change: transform, clip-path;
    }}

    .sp-wwd-slide.is-active {{
      visibility: visible;
      z-index: 3;
      clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%);
      transition: clip-path 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-wwd-slide.is-active img {{
      transform: scale(1.0);
      transition: transform 0.8s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-wwd-slide.was-active {{
      visibility: visible;
      z-index: 2;
      clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%);
    }}

    .sp-wwd-desc-stage {{
      position: relative;
      width: 100%;
      min-height: 138px;
    }}

    .sp-wwd-desc-panel {{
      display: none;
      animation: spWwdFade 0.45s cubic-bezier(0.25, 0.74, 0.22, 0.99) forwards;
    }}

    .sp-wwd-desc-panel.is-active {{
      display: block;
    }}

    @keyframes spWwdFade {{
      from {{ opacity: 0; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    .sp-wwd-desc-panel p {{
      font-size: 13px;
      line-height: 1.72;
      color: var(--sp-muted);
      margin: 0;
    }}

    /* Right Half: Ambition top + 3 huge stacked interactive titles */
    .sp-wwd-right {{
      height: 100%;
      padding: 96px 0 44px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .sp-wwd-ambition {{
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      line-height: 1.7;
      color: var(--sp-subtle);
      max-width: 340px;
      padding: 0 clamp(24px, 3.8vw, 56px);
      margin: 0;
    }}

    .sp-wwd-titles {{
      display: flex;
      flex-direction: column;
      margin: auto 0;
      width: 100%;
    }}

    .sp-wwd-tab {{
      padding: clamp(22px, 3vh, 34px) clamp(24px, 3.8vw, 56px);
      border-top: 1px solid #e2e2e2;
      cursor: pointer;
      transition: background-color 0.35s ease;
    }}

    .sp-wwd-tab:last-child {{
      border-bottom: 1px solid #e2e2e2;
    }}

    .sp-wwd-tab-kicker {{
      display: block;
      font-size: 10px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-ink);
      opacity: 0.2;
      margin-bottom: 8px;
      transition: opacity 0.35s ease, color 0.35s ease;
    }}

    .sp-wwd-tab-heading {{
      font-family: var(--font-display);
      font-size: clamp(32px, 3.8vw, 58px);
      font-weight: 300;
      line-height: 1.02;
      letter-spacing: -0.02em;
      color: var(--sp-ink);
      opacity: 0.14;
      margin: 0;
      transition: opacity 0.45s cubic-bezier(0.25, 0.74, 0.22, 0.99),
                  transform 0.45s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}

    .sp-wwd-tab:hover .sp-wwd-tab-kicker,
    .sp-wwd-tab.is-active .sp-wwd-tab-kicker {{
      opacity: 0.9;
      color: var(--sp-ink);
    }}

    .sp-wwd-tab:hover .sp-wwd-tab-heading,
    .sp-wwd-tab.is-active .sp-wwd-tab-heading {{
      opacity: 1;
      transform: translateX(6px);
    }}

    /* ========================================================================
       SECTION 4: IMAGE 3 EXACT FORMAT & SKETCH DRAW-IN LOAD EFFECT ("OUR HISTORY")
       - Warm ivory paper (#f4f4f4) + dappled leaf shadows top-right
       - Real hand-drawn ink villa sketch video (assets/sketch/sketch-drawing.mp4)
         with mix-blend-mode: multiply drawing itself on scroll into view!
       - Full-width horizontal hairline + subtle top diagonal hairline
       - Right half: Monumental "Our History" title above line, 2-column history
         narrative below line, and exact Image-3 button (EXPLORE PROJECTS   ↗)
       ======================================================================== */
    .sp-bespoke-history-section {{
      position: relative;
      width: 100%;
      min-height: 100vh;
      background-color: var(--sp-ivory-paper);
      color: var(--sp-ink);
      display: flex;
      flex-direction: column;
      justify-content: center;
      overflow: hidden;
      border-bottom: 1px solid var(--sp-hairline);
      padding: clamp(72px, 9vh, 110px) 0;
    }}

    /* Dappled sunlit leaf shadow on top-right (exact Image 3 mood, smoothly feathered) */
    .sp-bespoke-shadow {{
      position: absolute;
      top: 0;
      right: 0;
      width: 72%;
      height: 100%;
      z-index: 1;
      pointer-events: none;
      opacity: 0.42;
      mix-blend-mode: multiply;
      transform: scaleX(-1);
      overflow: hidden;
      mask-image: radial-gradient(ellipse 80% 80% at 25% 25%, black 35%, transparent 92%);
      -webkit-mask-image: radial-gradient(ellipse 80% 80% at 25% 25%, black 35%, transparent 92%);
    }}

    .sp-bespoke-shadow video {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    /* Exact horizontal axis hairline & top diagonal hairline from Image 3 */
    .sp-bespoke-geo {{
      position: absolute;
      inset: 0;
      z-index: 2;
      pointer-events: none;
    }}

    .sp-bespoke-geo svg {{
      width: 100%;
      height: 100%;
      display: block;
    }}

    /* Architectural ink sketch (cleanly framed in left 44% — zero text overlap & seamless multiply blend on #f4f4f4!) */
    .sp-bespoke-sketch-wrap {{
      position: absolute;
      left: 2%;
      top: 52%;
      transform: translateY(-50%);
      width: 44%;
      max-width: 610px;
      z-index: 3;
      mix-blend-mode: multiply;
      pointer-events: none;
      overflow: hidden;
    }}

    .sp-bespoke-sketch-video {{
      width: 100%;
      height: auto;
      display: block;
      aspect-ratio: 1718 / 1258;
      object-fit: contain;
      filter: grayscale(100%) contrast(1.12) brightness(1.09);
      clip-path: inset(2px 2px 2px 18px);
    }}

    /* Right-half editorial column aligned cleanly with clear separation from sketch */
    .sp-bespoke-content {{
      position: relative;
      z-index: 5;
      width: 100%;
      max-width: 1440px;
      margin: 0 auto;
      padding: 0 clamp(24px, 4vw, 56px);
      display: grid;
      grid-template-columns: 1fr 1fr;
    }}

    .sp-bespoke-right {{
      grid-column: 2 / 3;
      padding-left: clamp(24px, 3vw, 48px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 70vh;
    }}

    .sp-bespoke-title-block {{
      margin-top: auto;
      padding-bottom: clamp(44px, 8vh, 84px);
    }}

    .sp-bespoke-title {{
      font-family: var(--font-display);
      font-size: clamp(44px, 5vw, 76px);
      font-weight: 400;
      line-height: 0.94;
      letter-spacing: -0.025em;
      color: var(--sp-ink);
      margin: 0;
    }}

    .sp-bespoke-desc-block {{
      margin-top: auto;
      padding-top: clamp(28px, 4vh, 48px);
    }}

    .sp-bespoke-cols {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: clamp(24px, 3vw, 44px);
    }}

    .sp-bespoke-col p {{
      font-size: 13px;
      line-height: 1.7;
      color: #2d2d2d;
      margin: 0 0 14px 0;
      font-weight: 400;
    }}

    .sp-bespoke-col p:last-child {{
      margin-bottom: 0;
    }}

    .sp-bespoke-btn-row {{
      margin-top: 32px;
      display: flex;
      align-items: center;
      gap: 32px;
      flex-wrap: wrap;
    }}

    /* ========================================================================
       SECTION 5: "OUR TEAM" — ARCHITECTURAL GRID WITH FOUR VERTICAL LINES
       ======================================================================== */
    .sp-team-grid-section {{
      background-color: var(--sp-white);
      padding: 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-four-line-frame {{
      position: relative;
      border-top: none;
      border-bottom: none;
    }}

    .sp-team-head-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-team-head-cell {{
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(64px, 8vh, 96px) clamp(20px, 2.8vw, 38px) clamp(36px, 4.5vh, 52px);
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
    }}

    .sp-team-intro-copy {{
      font-size: 13.5px;
      line-height: 1.78;
      color: var(--sp-muted);
      margin: 0;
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
      padding: clamp(64px, 8vh, 96px) clamp(20px, 2.8vw, 38px) clamp(36px, 4.5vh, 52px);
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

    .sp-team-three-cols {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
    }}

    .sp-team-col {{
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(36px, 4vw, 52px) clamp(20px, 2.8vw, 38px) clamp(72px, 9vh, 110px);
      display: flex;
      flex-direction: column;
      transition: background-color 0.4s ease;
    }}

    .sp-team-col:last-child {{
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-team-col:hover {{
      background-color: rgba(244, 244, 244, 0.85);
    }}

    .sp-team-photo-link {{
      display: block;
      width: 100%;
      aspect-ratio: 3 / 3.8;
      overflow: hidden;
      background-color: var(--sp-ivory-paper);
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
       SECTION 6: FULL-BLEED ARCHITECTURAL PARTNERSHIP CLOSER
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
      background: linear-gradient(180deg, rgba(32, 32, 32, 0.62) 0%, rgba(32, 32, 32, 0.5) 50%, rgba(32, 32, 32, 0.84) 100%);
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
      .sp-wwd-scroll-track {{
        height: auto;
      }}
      .sp-wwd-sticky {{
        position: relative;
        height: auto;
      }}
      .sp-wwd-lines {{
        display: none;
      }}
      .sp-wwd-layout {{
        grid-template-columns: 1fr;
      }}
      .sp-wwd-left {{
        padding: 64px 24px 32px;
        border-bottom: 1px solid var(--sp-hairline);
      }}
      .sp-wwd-right {{
        padding: 40px 0 64px;
      }}
      .sp-bespoke-sketch-wrap {{
        position: relative;
        top: auto;
        transform: none;
        width: 100%;
        margin-bottom: 24px;
      }}
      .sp-bespoke-content {{
        grid-template-columns: 1fr;
      }}
      .sp-bespoke-right {{
        grid-column: 1 / 2;
        min-height: auto;
      }}
      .sp-bespoke-title-block {{
        padding-bottom: 24px;
      }}
    }}

    @media (max-width: 768px) {{
      .sp-about-hero-top {{
        flex-direction: column;
        gap: 16px;
      }}
      .sp-hero-manifesto {{
        margin-right: 0;
      }}
      .sp-bespoke-cols,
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

    <!-- SECTION 1: IMAGE 1 EXACT HERO -->
    <section class="sp-about-hero" id="about-hero" data-header-theme="dark">
      <div class="sp-hero-shadow-wrap" aria-hidden="true">
        <img src="assets/images/Generated-Image-February-09-2026-7_28PM-scaled.webp" alt="Swiss Alps & Lake Geneva — Silverpine" class="sp-hero-bg-photo" fetchpriority="high" />
        <div class="sp-hero-photo-scrim"></div>
      </div>
      <div class="sp-hero-geo-lines" aria-hidden="true">
        <svg viewBox="0 0 1440 900" preserveAspectRatio="none" fill="none">
          <line x1="720" y1="0" x2="720" y2="900" stroke="rgba(255,255,255,0.18)" stroke-width="1" />
          <line x1="0" y1="900" x2="680" y2="0" stroke="rgba(255,255,255,0.14)" stroke-width="1" />
          <line x1="720" y1="900" x2="1440" y2="0" stroke="rgba(255,255,255,0.14)" stroke-width="1" />
        </svg>
      </div>

      <div class="sp-about-hero-top">
        <div class="sp-hero-kicker">Silverpine Group</div>
        <p class="sp-hero-manifesto">
          Silverpine is a privately held property development company based in Switzerland. We focus on a select number of exceptional developments, each defined by an uncompromising commitment to design, location, craftsmanship, and the enduring quality of the places we create.
        </p>
      </div>

      <div class="sp-about-hero-center">
        <h1 class="sp-about-hero-title">
          A Developer<br />
          Building<br />
          For<br />
          Generations
        </h1>
      </div>

      <div class="sp-about-hero-bottom">
        <a href="#founder-quote" class="sp-scroll-explore-link">Scroll to explore</a>
      </div>
    </section>

    <!-- SECTION 2: CENTERED FOUNDER QUOTE (Stefan Meister — White BG + Scroll Word-by-Word Reveal) -->
    <section class="sp-quote-section" id="founder-quote">
      <div class="sp-quote-sticky">
        <div class="sp-container">
          <div class="sp-quote-centered">
            <span class="sp-quote-label">Our Values</span>
            <blockquote class="sp-quote-statement" id="spScrollQuoteText">
              At Silverpine, integrity, quality, and discretion are the foundation of everything we do. We uphold the highest of Swiss standards: partnering with world-class architects, designers, and specialists, and pursuing excellence in every architectural detail.
            </blockquote>
            <div class="sp-quote-author-wrap" id="spScrollQuoteAuthor">
              <div class="sp-quote-author-name">Stefan Meister</div>
              <div class="sp-quote-author-role">Founder &amp; President, Silverpine Group AG</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 3: IMAGE 2 EXACT PINNED SCROLL SLIDER ("WHAT WE DO" — WHITE BG, DARK TEXT, COPY UNDER IMAGE) -->
    <section class="sp-wwd-scroll-track" id="what-we-do">
      <div class="sp-wwd-sticky">
        <div class="sp-wwd-lines" aria-hidden="true">
          <div class="sp-wwd-center-line"></div>
          <div class="sp-wwd-progress-bar" id="spWwdProgress"></div>
          <svg class="sp-wwd-diag-svg" viewBox="0 0 1440 900" preserveAspectRatio="none" fill="none">
            <line x1="0" y1="900" x2="720" y2="0" stroke="rgba(45,45,45,0.06)" stroke-width="1" />
          </svg>
        </div>

        <div class="sp-wwd-layout">
          <!-- Left Column: Image + Description directly underneath -->
          <div class="sp-wwd-left">
            <div>
              <span class="sp-eyebrow" style="color: #2d2d2d;">What We Do</span>
            </div>

            <div class="sp-wwd-media-stack">
              <div class="sp-wwd-img-stage" id="spWwdImgStage">
                <div class="sp-wwd-slide is-active" data-wwd="0">
                  <img src="assets/images/image05_sejour-2_final_cropped_processed_by_imagy-1-scaled.webp" alt="End to End Luxury Developments — Silverpine" loading="lazy" />
                </div>
                <div class="sp-wwd-slide" data-wwd="1">
                  <img src="assets/images/interiors-vallon.webp" alt="Advisory — Silverpine" loading="lazy" />
                </div>
                <div class="sp-wwd-slide" data-wwd="2">
                  <img src="assets/images/outdoor-vallon.webp" alt="Strategic Partnerships — Silverpine" loading="lazy" />
                </div>
              </div>

              <div class="sp-wwd-desc-stage" id="spWwdDescStage">
                <div class="sp-wwd-desc-panel is-active" data-wwd="0">
                  <p>
                    We identify exceptional locations and opportunities, creating concepts that maximise their potential. Following rigorous financial analysis and feasibility studies, we partner with world-class architects, designers, and industry experts to deliver exceptional developments &mdash; managing every stage of the lifecycle through to completion.
                  </p>
                </div>

                <div class="sp-wwd-desc-panel" data-wwd="1">
                  <p>
                    At Silverpine, we also provide advisory services to selected partners. From creating bespoke concepts that maximise the potential of a site, to supporting every stage of the development lifecycle, we offer strategic guidance on investment structuring, financial analysis, and project feasibility.
                  </p>
                </div>

                <div class="sp-wwd-desc-panel" data-wwd="2">
                  <p>
                    At Silverpine, we work alongside a select group of clients as a trusted strategic partner, delivering bespoke solutions tailored to their unique objectives. Across residential estates and boutique communities, we combine deep investment expertise with a world-class Swiss network to maximise enduring value.
                  </p>
                </div>
              </div>
            </div>

            <div style="height: 8px;"></div>
          </div>

          <!-- Right Column: Ambition caption + 3 pinned scroll-linked titles -->
          <div class="sp-wwd-right">
            <p class="sp-wwd-ambition">
              Our ambition is to create timeless, iconic developments that enrich lives and endure for generations.
            </p>

            <div class="sp-wwd-titles" id="spWwdTabs">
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

            <div style="height: 8px;"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: IMAGE 3 EXACT FORMAT & SKETCH DRAW-IN LOAD EFFECT ("OUR HISTORY") -->
    <section class="sp-bespoke-history-section" id="our-history">
      <!-- Dappled leaf shadow top right -->
      <div class="sp-bespoke-shadow" aria-hidden="true">
        <video autoplay muted loop playsinline>
          <source src="assets/video/shadow_leaves.webm" type="video/webm" />
        </video>
      </div>

      <!-- Exact Image 3 horizontal & diagonal architectural hairlines -->
      <div class="sp-bespoke-geo" aria-hidden="true">
        <svg viewBox="0 0 1440 900" preserveAspectRatio="none" fill="none">
          <line x1="0" y1="450" x2="1440" y2="450" stroke="rgba(255,255,255,0.14)" stroke-width="1" />
          <line x1="0" y1="450" x2="1440" y2="0" stroke="rgba(45,45,45,0.07)" stroke-width="1" />
        </svg>
      </div>

      <!-- Exact Hand-Drawn Architectural Ink Sketch Video (auto-draws on scroll into view!) -->
      <div class="sp-bespoke-sketch-wrap" aria-hidden="true">
        <video
          id="spHistorySketchVideo"
          muted
          playsinline
          preload="auto"
          poster="assets/sketch/architecture-sketch.png"
          class="sp-bespoke-sketch-video"
        >
          <source src="assets/sketch/sketch-drawing.mp4" type="video/mp4" />
        </video>
      </div>

      <!-- Right-Half Editorial Content matching Image 3 -->
      <div class="sp-bespoke-content">
        <div class="sp-bespoke-right sp-reveal">
          <div class="sp-bespoke-title-block">
            <h2 class="sp-bespoke-title">
              Our History<br />&amp; Heritage
            </h2>
          </div>

          <div class="sp-bespoke-desc-block">
            <div class="sp-bespoke-cols">
              <div class="sp-bespoke-col">
                <p>
                  Silverpine AG is a Swiss, family-owned investment group founded in 2019 by Stefan and Rosa Meister. The group was established to invest and steward the family&rsquo;s assets in line with a disciplined, diversified and strategically defined asset allocation. Silverpine pursues a very long-term, multi-generational investment horizon, with a clear focus on capital preservation, prudent risk management and sustainable value creation. Today, Silverpine is active across financial investments, technology and real estate development.
                </p>
              </div>
              <div class="sp-bespoke-col">
                <p>
                  The group invests exclusively proprietary capital and does not manage third-party assets. This structure ensures full alignment of interests, entrepreneurial decision-making and consistency across market cycles.
                </p>
                <p>
                  The real estate business is an integral part of the Silverpine platform. It benefits from institutional investment standards, deep operational expertise and long-standing experience across multiple asset classes, combined with a selective, partnership-driven approach.
                </p>
              </div>
            </div>

            <div class="sp-bespoke-btn-row">
              <a href="our-projects.html" class="sp-proj-btn">
                <span>Explore Projects</span>
                <span class="arr">&#8599;</span>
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

          <div class="sp-team-head-grid">
            <div class="sp-team-head-cell">
              <h2 class="sp-team-heading" style="margin-top: 0;">Our Team</h2>
            </div>
            <div class="sp-team-head-cell sp-team-head-mid" aria-hidden="true"></div>
            <div class="sp-team-quote-cell">
              <p class="sp-team-quote-text">&ldquo;What unites us is simple: we care about what we build, and who we build it for.&rdquo;</p>
              <span class="sp-team-quote-attr">Daniel Meister &mdash; Managing Partner</span>
            </div>
          </div>

          <div class="sp-team-three-cols">
            <article class="sp-team-col">
              <a href="stefan-meister.html" class="sp-team-photo-link">
                <img src="assets/images/Stefan-Meister-hs.webp" alt="Stefan Meister — Founder & President" loading="lazy" />
              </a>
              <h3 class="sp-team-name">Stefan Meister</h3>
              <p class="sp-team-role">Founder &amp; President</p>
              <div class="sp-team-link-wrap">
                <a href="stefan-meister.html" class="sp-proj-btn">
                  <span>View Profile</span>
                  <span class="arr">&#8599;</span>
                </a>
              </div>
            </article>

            <article class="sp-team-col">
              <a href="daniel-meister.html" class="sp-team-photo-link">
                <img src="assets/images/Daniel-Meister-hs.webp" alt="Daniel Meister — Managing Partner" loading="lazy" />
              </a>
              <h3 class="sp-team-name">Daniel Meister</h3>
              <p class="sp-team-role">Managing Partner</p>
              <div class="sp-team-link-wrap">
                <a href="daniel-meister.html" class="sp-proj-btn">
                  <span>View Profile</span>
                  <span class="arr">&#8599;</span>
                </a>
              </div>
            </article>

            <article class="sp-team-col">
              <a href="marco-meister.html" class="sp-team-photo-link">
                <img src="assets/images/Marco-Meister.webp" alt="Marco Meister — Managing Partner" loading="lazy" />
              </a>
              <h3 class="sp-team-name">Marco Meister</h3>
              <p class="sp-team-role">Managing Partner</p>
              <div class="sp-team-link-wrap">
                <a href="marco-meister.html" class="sp-proj-btn">
                  <span>View Profile</span>
                  <span class="arr">&#8599;</span>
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
              <span class="arr">&#8599;</span>
            </a>
            <a href="contact-us.html" class="sp-proj-btn sp-proj-btn--light">
              <span>Start a Conversation</span>
              <span class="arr">&#8599;</span>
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

  <!-- About Page Engines: Scroll-Pinned What We Do, Auto-Drawing Architectural Sketch, Adaptive Header -->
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

      // 3. Pinned Scroll-Driven "What We Do" Slider (exact Image 2 scroll effect)
      const wwdTrack = document.getElementById('what-we-do');
      const wwdProgressEl = document.getElementById('spWwdProgress');
      const wwdTabs = document.querySelectorAll('.sp-wwd-tab');
      const wwdSlides = document.querySelectorAll('.sp-wwd-slide');
      const wwdDescs = document.querySelectorAll('.sp-wwd-desc-panel');
      let currentWwd = 0;

      function setWwdSlide(newIdx) {{
        if (newIdx === currentWwd || newIdx < 0 || newIdx >= wwdSlides.length) return;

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

      function updateWwdScroll() {{
        if (!wwdTrack || window.innerWidth <= 1024) return;
        const rect = wwdTrack.getBoundingClientRect();
        const scrollable = rect.height - window.innerHeight;
        if (scrollable <= 0) return;

        const rawProgress = Math.min(1, Math.max(0, -rect.top / scrollable));
        if (wwdProgressEl) {{
          wwdProgressEl.style.setProperty('--wwd-progress', (0.06 + rawProgress * 0.94).toFixed(4));
        }}

        let targetIdx = 0;
        if (rawProgress >= 0.64) targetIdx = 2;
        else if (rawProgress >= 0.30) targetIdx = 1;
        setWwdSlide(targetIdx);
      }}

      window.addEventListener('scroll', updateWwdScroll, {{ passive: true }});
      updateWwdScroll();

      // Clicking any right-side title smoothly scrolls directly to that slide (or switches immediately on mobile)
      wwdTabs.forEach(function (tab) {{
        tab.addEventListener('click', function () {{
          const idx = parseInt(this.getAttribute('data-wwd'), 10);
          if (window.innerWidth <= 1024) {{
            setWwdSlide(idx);
          }} else if (wwdTrack) {{
            const trackTop = wwdTrack.getBoundingClientRect().top + window.scrollY;
            const scrollable = wwdTrack.offsetHeight - window.innerHeight;
            const targetFractions = [0.05, 0.48, 0.92];
            window.scrollTo({{
              top: trackTop + scrollable * targetFractions[idx],
              behavior: 'smooth'
            }});
          }}
        }});
      }});

      // 4. Exact Hand-Drawn Architectural Sketch Draw-In Effect on Scroll Into View
      const sketchVideo = document.getElementById('spHistorySketchVideo');
      const historySec = document.getElementById('our-history');
      if (sketchVideo && historySec && 'IntersectionObserver' in window) {{
        let hasPlayed = false;
        const sketchObs = new IntersectionObserver(function (entries) {{
          entries.forEach(function (entry) {{
            if (entry.isIntersecting) {{
              if (!hasPlayed) {{
                hasPlayed = true;
                sketchVideo.currentTime = 0;
                sketchVideo.play().catch(function () {{}});
              }}
            }}
          }});
        }}, {{ threshold: 0.25 }});
        sketchObs.observe(historySec);
      }}
      // 5. Scroll-Scrubbed Word-by-Word Reveal for Founder Quote (#founder-quote)
      const quoteSec = document.getElementById('founder-quote');
      const quoteEl = document.getElementById('spScrollQuoteText');
      const quoteAuthor = document.getElementById('spScrollQuoteAuthor');
      if (quoteSec && quoteEl) {{
        const rawWords = quoteEl.textContent.trim().split(/\s+/);
        quoteEl.innerHTML = rawWords.map(function (w) {{
          return '<span class="sp-scroll-word">' + w + '</span>';
        }}).join(' ');
        const wordSpans = quoteEl.querySelectorAll('.sp-scroll-word');
        const totalWords = wordSpans.length;

        function updateQuoteWords() {{
          const rect = quoteSec.getBoundingClientRect();
          const vh = window.innerHeight || 900;
          let progress = 0;

          if (window.innerWidth <= 900) {{
            const startY = vh * 0.88;
            const endY = vh * 0.22;
            progress = (startY - rect.top) / (startY - endY);
          }} else {{
            const startY = vh * 0.55;
            const scrollable = Math.max(1, rect.height - vh);
            const endY = -scrollable * 0.88;
            progress = (startY - rect.top) / (startY - endY);
          }}

          progress = Math.min(1, Math.max(0, progress));
          const cursor = progress * (totalWords + 2);

          wordSpans.forEach(function (span, idx) {{
            const local = Math.min(1, Math.max(0, (cursor - idx) / 1.8));
            const alpha = (0.14 + local * 0.86).toFixed(3);
            span.style.color = 'rgba(45, 45, 45, ' + alpha + ')';
          }});

          if (quoteAuthor) {{
            const authorProg = Math.min(1, Math.max(0, (progress - 0.82) / 0.16));
            quoteAuthor.style.opacity = (0.18 + authorProg * 0.82).toFixed(3);
            quoteAuthor.style.transform = 'translateY(' + ((1 - authorProg) * 10).toFixed(1) + 'px)';
          }}
        }}

        window.addEventListener('scroll', updateQuoteWords, {{ passive: true }});
        window.addEventListener('resize', updateQuoteWords, {{ passive: true }});
        updateQuoteWords();
      }}
    }});
  </script>
</body>
</html>
"""

with open('about-us.html', 'w', encoding='utf-8') as f:
    f.write(about_html)

print(f"SUCCESS: Rebuilt exact Image 1/2/3 about-us.html ({len(about_html)} bytes)")
