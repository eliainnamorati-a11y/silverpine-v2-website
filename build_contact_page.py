import os
from build_legacy_v3 import springs_menu_html, original_footer_html
from shared_springs_header import make_springs_header, SPRINGS_HEADER_CSS, SPRINGS_HEADER_JS

with open('build_legacy_v3.py', 'r', encoding='utf-8') as f:
    v3_code = f.read()

menu_css_start = v3_code.find("/* ==========================================================================\n   SPRINGS.ESTATE-STYLE OFF-SCREEN MENU")
footer_css_end = v3_code.find("</style>", menu_css_start)
shared_menu_footer_css = v3_code[menu_css_start:footer_css_end]

js_start = v3_code.find('<script id="sp-v3-menu-script">')
js_end = v3_code.find('</script>', js_start) + len('</script>')
shared_menu_js = v3_code[js_start:js_end]

CONTACT_CSS = f"""
    @font-face {{
      font-family: 'Ivy Mode';
      src: url('assets/fonts/ivymode.woff2') format('woff2');
      font-weight: 100 900;
      font-style: normal;
      font-display: swap;
    }}

    :root {{
      --sp-white: #ffffff;
      --sp-grey: #f8f8f8;
      --sp-charcoal: #2d2d2d;
      --sp-ink: #2d2d2d;
      --sp-muted: #555555;
      --sp-subtle: #80837f;
      --sp-hairline: #e6e6e6;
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

    .sp-reveal {{
      opacity: 0;
      transform: translateY(22px);
      transition: opacity 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99),
                  transform 0.85s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}
    .sp-reveal.is-visible {{ opacity: 1; transform: translateY(0); }}

    /* Unified Editorial Underline Button (LABEL   ↗ / LINE) */
    .sp-proj-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: space-between;
      min-width: 0;
      gap: 20px;
      padding: 8px 0 9px 0;
      border: none;
      border-bottom: 1px solid rgba(45, 45, 45, 0.35);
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
    .sp-proj-btn:hover::after {{ width: 100%; }}
    .sp-proj-btn span.arr {{
      display: inline-block;
      font-size: 13px;
      font-weight: 400;
      color: #2d2d2d;
      line-height: 1;
      transition: transform 0.35s cubic-bezier(0.25, 0.74, 0.22, 0.99);
    }}
    .sp-proj-btn:hover span.arr {{ transform: translate(3px, -3px); }}

    .sp-proj-btn--light,
    .sp-menu-top-contact {{
      color: #ffffff !important;
      border-bottom: 1px solid rgba(255, 255, 255, 0.45) !important;
      background: transparent !important;
    }}
    .sp-proj-btn--light::after, .sp-menu-top-contact::after {{ background-color: #ffffff !important; }}
    .sp-proj-btn--light span.arr, .sp-menu-top-contact span.arr {{ color: #ffffff !important; }}

    /* ========================================================================
       SECTION 1: ARCHITECTURAL EDITORIAL HERO (MATCHING ABOUT-US & OUR-PROJECTS)
       ======================================================================== */
    .sp-page-hero {{
      position: relative;
      width: 100%;
      height: 86vh;
      min-height: 620px;
      background-color: var(--sp-charcoal);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 112px clamp(24px, 3.8vw, 52px) 32px;
      overflow: hidden;
      color: #ffffff;
    }}

    .sp-hero-media-bg {{
      position: absolute;
      inset: 0;
      z-index: 1;
      overflow: hidden;
    }}
    .sp-hero-media-bg img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
    }}
    .sp-hero-media-scrim {{
      position: absolute;
      inset: 0;
      background:
        linear-gradient(180deg, rgba(32, 32, 32, 0.56) 0%, rgba(32, 32, 32, 0.3) 45%, rgba(32, 32, 32, 0.68) 100%),
        radial-gradient(ellipse at center, rgba(32, 32, 32, 0.22) 0%, rgba(32, 32, 32, 0.05) 70%);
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
      max-width: 370px;
      margin-right: clamp(0px, 5vw, 70px);
      font-weight: 400;
      text-shadow: 0 1px 12px rgba(0, 0, 0, 0.3);
    }}

    .sp-hero-center-block {{
      position: relative;
      z-index: 5;
      margin: auto;
      text-align: center;
      max-width: 960px;
    }}

    .sp-hero-center-kicker {{
      display: block;
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.24em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.82);
      margin-bottom: 18px;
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

    /* ========================================================================
       SECTION 2: 3-COLUMN DIRECT CONTACT BAR (UNBROKEN HAIRLINES, WHITE BG)
       ======================================================================== */
    .sp-contact-strip {{
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-contact-strip-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
    }}

    .sp-contact-cell {{
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(32px, 4.2vh, 48px) clamp(24px, 3vw, 40px);
    }}
    .sp-contact-cell:last-child {{
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-contact-cell-lbl {{
      display: block;
      font-size: 10px;
      font-weight: 500;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 12px;
    }}

    .sp-contact-cell-val {{
      font-family: var(--font-display);
      font-size: clamp(20px, 1.85vw, 26px);
      font-weight: 300;
      line-height: 1.35;
      color: var(--sp-ink);
    }}

    .sp-contact-cell-val a {{
      color: inherit;
      text-decoration: none;
      border-bottom: 1px solid transparent;
      transition: border-color 0.25s ease, opacity 0.25s ease;
    }}
    .sp-contact-cell-val a:hover {{
      border-bottom-color: var(--sp-ink);
    }}

    .sp-contact-sub {{
      display: block;
      font-family: var(--font-body);
      font-size: 12.5px;
      color: var(--sp-muted);
      margin-top: 6px;
    }}

    /* ========================================================================
       SECTION 3: DUAL-MODE INQUIRY & PIPEDRIVE FORM SPLIT (#f8f8f8)
       ======================================================================== */
    .sp-form-section {{
      background-color: var(--sp-grey);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-form-split {{
      display: grid;
      grid-template-columns: 0.9fr 1.1fr;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-form-left {{
      border-right: 1px solid var(--sp-hairline);
      padding: clamp(64px, 8vh, 100px) clamp(24px, 3.4vw, 48px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 40px;
    }}

    .sp-section-h2 {{
      font-family: var(--font-display);
      font-size: clamp(34px, 3.8vw, 54px);
      font-weight: 300;
      line-height: 1.06;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 14px 0 22px 0;
    }}

    .sp-lead-copy {{
      font-size: 14.5px;
      line-height: 1.85;
      color: var(--sp-muted);
      margin: 0 0 32px 0;
      max-width: 440px;
    }}

    /* Inquiry Mode Tabs (Switches between General Inquiry & Land Proposal Pipedrive Forms) */
    .sp-form-mode-tabs {{
      display: flex;
      flex-direction: column;
      border-top: 1px solid var(--sp-hairline);
    }}

    .sp-mode-tab {{
      appearance: none;
      background: transparent;
      border: none;
      border-bottom: 1px solid var(--sp-hairline);
      padding: 20px 0;
      text-align: left;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      transition: padding-left 0.3s ease;
    }}

    .sp-mode-tab-title {{
      display: block;
      font-family: var(--font-display);
      font-size: 23px;
      font-weight: 300;
      color: var(--sp-subtle);
      transition: color 0.3s ease;
    }}

    .sp-mode-tab-desc {{
      display: block;
      font-family: var(--font-body);
      font-size: 12px;
      color: var(--sp-subtle);
      margin-top: 4px;
    }}

    .sp-mode-tab-arrow {{
      font-size: 15px;
      color: var(--sp-subtle);
      opacity: 0.35;
      transition: opacity 0.3s ease, transform 0.3s ease, color 0.3s ease;
    }}

    .sp-mode-tab.is-active {{
      padding-left: 10px;
    }}
    .sp-mode-tab.is-active .sp-mode-tab-title,
    .sp-mode-tab:hover .sp-mode-tab-title {{
      color: var(--sp-ink);
    }}
    .sp-mode-tab.is-active .sp-mode-tab-arrow {{
      opacity: 1;
      color: var(--sp-ink);
      transform: translateX(4px);
    }}

    .sp-form-right {{
      padding: clamp(64px, 8vh, 100px) clamp(28px, 4vw, 60px);
      background-color: var(--sp-white);
    }}

    .sp-form-panel {{
      display: none;
    }}
    .sp-form-panel.is-active {{
      display: block;
      animation: spFormFade 0.38s ease;
    }}
    @keyframes spFormFade {{
      from {{ opacity: 0; transform: translateY(6px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    .sp-panel-head {{
      margin-bottom: 34px;
      padding-bottom: 22px;
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-panel-title {{
      font-family: var(--font-display);
      font-size: clamp(26px, 2.4vw, 34px);
      font-weight: 300;
      color: var(--sp-ink);
      margin: 8px 0 0 0;
    }}

    /* Pipedrive Embed Host Wrapper */
    .sp-pipedrive-slot {{
      width: 100%;
    }}
    .sp-pipedrive-slot iframe {{
      width: 100% !important;
      border: 0 !important;
    }}

    /* Clean Architectural Form Fields (Default until Pipedrive snippet is pasted in) */
    .sp-arch-form {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 26px 28px;
    }}

    .sp-field-full {{ grid-column: 1 / -1; }}

    .sp-field label {{
      display: block;
      font-size: 10px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 8px;
    }}

    .sp-field input,
    .sp-field select,
    .sp-field textarea {{
      width: 100%;
      background: transparent;
      border: none;
      border-bottom: 1px solid #d4d4d4;
      padding: 10px 0;
      color: var(--sp-ink);
      font-family: var(--font-body);
      font-size: 14px;
      font-weight: 300;
      outline: none;
      border-radius: 0;
      transition: border-color 0.25s ease;
    }}

    .sp-field input:focus,
    .sp-field select:focus,
    .sp-field textarea:focus {{
      border-bottom-color: var(--sp-ink);
    }}

    .sp-field textarea {{
      resize: vertical;
      min-height: 92px;
    }}

    .sp-consent-row {{
      grid-column: 1 / -1;
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 12.5px;
      color: var(--sp-muted);
    }}
    .sp-consent-row input {{
      width: auto;
      margin: 0;
    }}
    .sp-consent-row a {{
      color: var(--sp-ink);
      text-decoration: underline;
    }}

    .sp-form-success {{
      display: none;
      grid-column: 1 / -1;
      padding: 18px 22px;
      border: 1px solid var(--sp-ink);
      background-color: var(--sp-grey);
      color: var(--sp-ink);
      font-size: 13.5px;
      line-height: 1.65;
    }}
    .sp-form-success.is-shown {{ display: block; }}

    /* ========================================================================
       SECTION 4: LAND ACQUISITION CALLOUT BAND (3-COL UNBROKEN HAIRLINES, WHITE)
       ======================================================================== */
    .sp-land-callout {{
      background-color: var(--sp-white);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-land-head-grid {{
      display: grid;
      grid-template-columns: 1.2fr 1fr;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-land-head-left {{
      padding: clamp(64px, 8vh, 96px) clamp(24px, 3.2vw, 44px) clamp(36px, 4.5vh, 52px);
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-land-head-right {{
      padding: clamp(64px, 8vh, 96px) clamp(24px, 3.2vw, 44px) clamp(36px, 4.5vh, 52px);
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      align-items: flex-start;
      gap: 24px;
    }}

    .sp-land-three-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
    }}

    .sp-land-card {{
      border-left: 1px solid var(--sp-hairline);
      padding: clamp(32px, 4vh, 48px) clamp(24px, 3vw, 38px) clamp(60px, 7.5vh, 88px);
      transition: background-color 0.35s ease;
    }}
    .sp-land-card:last-child {{
      border-right: 1px solid var(--sp-hairline);
    }}
    .sp-land-card:hover {{
      background-color: var(--sp-grey);
    }}

    .sp-land-card-title {{
      font-family: var(--font-display);
      font-size: 25px;
      font-weight: 300;
      line-height: 1.16;
      color: var(--sp-ink);
      margin: 0 0 14px 0;
    }}

    .sp-land-card-desc {{
      font-size: 13.5px;
      line-height: 1.78;
      color: var(--sp-muted);
      margin: 0;
    }}

    /* ========================================================================
       SECTION 5: HEADQUARTERS MAP SPLIT (#f8f8f8, UNBROKEN HAIRLINES)
       ======================================================================== */
    .sp-hq-section {{
      background-color: var(--sp-grey);
      border-bottom: 1px solid var(--sp-hairline);
    }}

    .sp-hq-grid {{
      display: grid;
      grid-template-columns: 0.9fr 1.1fr;
      border-left: 1px solid var(--sp-hairline);
      border-right: 1px solid var(--sp-hairline);
    }}

    .sp-hq-info {{
      padding: clamp(64px, 8vh, 96px) clamp(24px, 3.2vw, 48px);
      border-right: 1px solid var(--sp-hairline);
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 20px;
    }}

    .sp-hq-map {{
      min-height: 440px;
      background-color: #f0f0f0;
    }}

    .sp-hq-map iframe {{
      width: 100%;
      height: 100%;
      min-height: 440px;
      border: 0;
      display: block;
      filter: grayscale(35%) contrast(1.02);
    }}

    @media (max-width: 1024px) {{
      .sp-contact-strip-grid,
      .sp-form-split,
      .sp-land-head-grid,
      .sp-land-three-grid,
      .sp-hq-grid {{
        grid-template-columns: 1fr;
      }}
      .sp-contact-cell,
      .sp-land-card {{
        border-right: 1px solid var(--sp-hairline);
        border-bottom: 1px solid var(--sp-hairline);
      }}
      .sp-contact-cell:last-child,
      .sp-land-card:last-child {{
        border-bottom: none;
      }}
      .sp-form-left,
      .sp-land-head-left,
      .sp-hq-info {{
        border-right: none;
        border-bottom: 1px solid var(--sp-hairline);
      }}
    }}

    @media (max-width: 680px) {{
      .sp-hero-top-row {{ flex-direction: column; gap: 16px; }}
      .sp-hero-top-copy {{ margin-right: 0; }}
      .sp-arch-form {{ grid-template-columns: 1fr; }}
    }}

    {SPRINGS_HEADER_CSS}
    {shared_menu_footer_css}
"""

contact_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Contact Us | Silverpine — Swiss Real Estate Developer &amp; Land Acquisition</title>
  <meta name="description" content="Contact Silverpine AG in Ennetbürgen, Switzerland for luxury residential inquiries, private dossiers, or confidential land acquisition proposals across Canton de Vaud, Geneva, and Central Switzerland." />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="https://silverpine.ch/contact-us.html" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Contact Silverpine | Swiss Real Estate Developer" />
  <meta property="og:description" content="Direct, confidential inquiries for Swiss residences, off-market land acquisitions, and strategic development partnerships." />
  <meta property="og:image" content="assets/images/silverpine-open-graph.jpg" />
  <link rel="icon" type="image/jpeg" sizes="32x32" href="assets/images/cropped-silverpine-favicon-32x32.jpg" />
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/cropped-silverpine-favicon-180x180.jpg" />
  <link rel="stylesheet" href="https://use.typekit.net/ocw6jkq.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet" />

  <!-- Structured SEO Data (RealEstateAgent & Contact Point) -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "RealEstateAgent",
    "name": "Silverpine AG",
    "url": "https://silverpine.ch/",
    "telephone": "+41793954958",
    "email": "info@silverpine.ch",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "Bürgenstockstrasse 52",
      "postalCode": "6373",
      "addressLocality": "Ennetbürgen",
      "addressRegion": "NW",
      "addressCountry": "CH"
    }},
    "areaServed": ["Canton de Vaud", "Geneva", "Nidwalden", "Zug", "Switzerland"],
    "description": "Swiss family-owned real estate developer creating luxury architectural residences and acquiring prime residential building land across Switzerland."
  }}
  </script>

  <style>
    {CONTACT_CSS}
  </style>
</head>
<body>

  {make_springs_header("contact-us.html", start_dark=True)}
  {springs_menu_html}

  <main>
    <!-- SECTION 1: ARCHITECTURAL CONTACT HERO -->
    <section class="sp-page-hero" id="contact-hero" data-header-theme="dark">
      <div class="sp-hero-media-bg" aria-hidden="true">
        <img src="assets/images/contact-gallery.webp" alt="Silverpine Swiss Architectural Interior" fetchpriority="high" />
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
          <span>Contact Us</span>
        </div>
        <p class="sp-hero-top-copy">
          Get in touch to learn more about our residences, share a confidential land opportunity, or explore a long-term partnership in Switzerland.
        </p>
      </div>

      <div class="sp-hero-center-block">
        <span class="sp-hero-center-kicker">Silverpine AG &middot; Switzerland</span>
        <h1 class="sp-hero-center-title">Contact Us</h1>
      </div>

      <div class="sp-hero-bottom-row">
        <a href="#inquiry-forms" class="sp-scroll-explore-link">Scroll to explore</a>
        <a href="#inquiry-forms" class="sp-proj-btn sp-proj-btn--light">
          <span>Send a Message</span>
          <span class="arr">&#8599;</span>
        </a>
      </div>
    </section>

    <!-- SECTION 2: 3-COLUMN DIRECT CONTACT BAR -->
    <section class="sp-contact-strip">
      <div class="sp-container">
        <div class="sp-contact-strip-grid sp-reveal">
          <div class="sp-contact-cell">
            <span class="sp-contact-cell-lbl">Headquarters</span>
            <div class="sp-contact-cell-val">Ennetb&uuml;rgen, Switzerland</div>
            <span class="sp-contact-sub">B&uuml;rgenstockstrasse 52 &middot; CH-6373</span>
          </div>
          <div class="sp-contact-cell">
            <span class="sp-contact-cell-lbl">Telephone</span>
            <div class="sp-contact-cell-val"><a href="tel:+41793954958">+41 79 395 49 58</a></div>
            <span class="sp-contact-sub">Direct line &middot; Monday to Friday</span>
          </div>
          <div class="sp-contact-cell">
            <span class="sp-contact-cell-lbl">Email</span>
            <div class="sp-contact-cell-val"><a href="mailto:info@silverpine.ch">info@silverpine.ch</a></div>
            <span class="sp-contact-sub">Sales &amp; Projects: <a href="mailto:sales@silverpine.ch" style="color: inherit;">sales@silverpine.ch</a></span>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 3: DUAL-MODE INQUIRY & PIPEDRIVE FORM SPLIT -->
    <section class="sp-form-section" id="inquiry-forms">
      <div class="sp-container">
        <div class="sp-form-split sp-reveal">
          <!-- Left: Context + Inquiry Mode Switcher -->
          <div class="sp-form-left">
            <div>
              <span class="sp-eyebrow">Direct Communication</span>
              <h2 class="sp-section-h2">Start a<br />Conversation</h2>
              <p class="sp-lead-copy">
                Every inquiry is reviewed directly by our leadership team in strict Swiss confidentiality. Choose the relevant form below to reach the right team member immediately.
              </p>

              <div class="sp-form-mode-tabs" role="tablist" aria-label="Choose inquiry type">
                <button type="button" class="sp-mode-tab is-active" data-form-mode="general" role="tab" aria-selected="true">
                  <div>
                    <span class="sp-mode-tab-title">General &amp; Project Inquiry</span>
                    <span class="sp-mode-tab-desc">Residences, private brochures, site visits, partnerships</span>
                  </div>
                  <span class="sp-mode-tab-arrow">&rarr;</span>
                </button>
                <button type="button" class="sp-mode-tab" data-form-mode="land" role="tab" aria-selected="false">
                  <div>
                    <span class="sp-mode-tab-title">Sell Land or Property</span>
                    <span class="sp-mode-tab-desc">Direct off-market land &amp; development site proposals</span>
                  </div>
                  <span class="sp-mode-tab-arrow">&rarr;</span>
                </button>
              </div>
            </div>

            <div>
              <span class="sp-eyebrow" style="margin-bottom: 10px;">Strict Discretion</span>
              <p style="font-size: 13px; line-height: 1.72; color: var(--sp-muted); margin: 0; max-width: 390px;">
                For off-market landowner or broker submissions requiring an NDA prior to sharing parcel documentation, please indicate so in your message or call us directly.
              </p>
            </div>
          </div>

          <!-- Right: Pipedrive Embed Slots (Ready to paste Pipedrive Web Forms directly!) -->
          <div class="sp-form-right">

            <!-- PANEL 1: GENERAL & PROJECT INQUIRY (PIPEDRIVE SLOT #1) -->
            <div class="sp-form-panel is-active" id="panel-general" role="tabpanel">
              <div class="sp-panel-head">
                <span class="sp-eyebrow">Projects &amp; General</span>
                <h3 class="sp-panel-title">Send a Message</h3>
              </div>

              <!-- =================================================================
                   PIPEDRIVE EMBED SLOT 1 (GENERAL / PROJECT INQUIRY):
                   Replace the fallback <form> inside #spPipedriveGeneral with your
                   Pipedrive Web Form snippet:
                   <div class="pipedriveWebForms" data-pd-webforms="https://webforms.pipedrive.com/f/YOUR_GENERAL_FORM_ID">
                     <script src="https://webforms.pipedrive.com/f/loader"></script>
                   </div>
                   ================================================================= -->
              <div class="sp-pipedrive-slot" id="spPipedriveGeneral">
                <form class="sp-arch-form" data-sp-form="general">
                  <div class="sp-field">
                    <label for="g-fname">First Name *</label>
                    <input id="g-fname" name="first_name" type="text" required placeholder="Your first name" />
                  </div>
                  <div class="sp-field">
                    <label for="g-lname">Last Name *</label>
                    <input id="g-lname" name="last_name" type="text" required placeholder="Your last name" />
                  </div>
                  <div class="sp-field">
                    <label for="g-email">Email Address *</label>
                    <input id="g-email" name="email" type="email" required placeholder="name@example.ch" />
                  </div>
                  <div class="sp-field">
                    <label for="g-phone">Telephone</label>
                    <input id="g-phone" name="phone" type="tel" placeholder="+41 ..." />
                  </div>
                  <div class="sp-field sp-field-full">
                    <label for="g-topic">Inquiry Topic *</label>
                    <select id="g-topic" name="inquiry_type" required>
                      <option value="">Select inquiry type</option>
                      <option value="domaine">Domaine de Bellevue (Tr&eacute;lex)</option>
                      <option value="upcoming">Upcoming Releases (Clos de Tannay / Panorama House)</option>
                      <option value="partnership">Collaboration / Partnership</option>
                      <option value="broker">Broker or Agent Inquiry</option>
                      <option value="general">General Question</option>
                    </select>
                  </div>
                  <div class="sp-field sp-field-full">
                    <label for="g-msg">Message *</label>
                    <textarea id="g-msg" name="message" required placeholder="How may we assist you?"></textarea>
                  </div>
                  <div class="sp-consent-row">
                    <input type="checkbox" id="g-consent" required />
                    <label for="g-consent">I agree to the <a href="privacy-policy.html">Privacy Policy</a></label>
                  </div>
                  <div class="sp-field-full">
                    <button type="submit" class="sp-proj-btn">
                      <span>Submit Inquiry</span>
                      <span class="arr">&#8599;</span>
                    </button>
                  </div>
                  <div class="sp-form-success">
                    Thank you. Your inquiry has been received &mdash; a member of the Silverpine team will respond personally.
                  </div>
                </form>
              </div>
            </div>

            <!-- PANEL 2: LAND ACQUISITION PROPOSAL (PIPEDRIVE SLOT #2) -->
            <div class="sp-form-panel" id="panel-land" role="tabpanel">
              <div class="sp-panel-head">
                <span class="sp-eyebrow">Off-Market Acquisitions</span>
                <h3 class="sp-panel-title">Submit a Land Proposal</h3>
              </div>

              <!-- =================================================================
                   PIPEDRIVE EMBED SLOT 2 (LAND ACQUISITION / OFF-MARKET PROPOSAL):
                   Replace the fallback <form> inside #spPipedriveLand with your
                   Pipedrive Web Form snippet:
                   <div class="pipedriveWebForms" data-pd-webforms="https://webforms.pipedrive.com/f/YOUR_LAND_FORM_ID">
                     <script src="https://webforms.pipedrive.com/f/loader"></script>
                   </div>
                   ================================================================= -->
              <div class="sp-pipedrive-slot" id="spPipedriveLand">
                <form class="sp-arch-form" data-sp-form="land">
                  <div class="sp-field">
                    <label for="l-name">Full Name *</label>
                    <input id="l-name" name="full_name" type="text" required placeholder="Owner or representative name" />
                  </div>
                  <div class="sp-field">
                    <label for="l-role">Capacity *</label>
                    <select id="l-role" name="capacity" required>
                      <option value="">Select role</option>
                      <option value="owner">Landowner / Family</option>
                      <option value="broker">Broker / Intermediary</option>
                      <option value="advisor">Family Office / Legal Advisor</option>
                      <option value="architect">Architect / Developer</option>
                    </select>
                  </div>
                  <div class="sp-field">
                    <label for="l-email">Email Address *</label>
                    <input id="l-email" name="email" type="email" required placeholder="name@example.ch" />
                  </div>
                  <div class="sp-field">
                    <label for="l-phone">Telephone *</label>
                    <input id="l-phone" name="phone" type="tel" required placeholder="+41 ..." />
                  </div>
                  <div class="sp-field">
                    <label for="l-loc">Municipality / Canton *</label>
                    <input id="l-loc" name="location" type="text" required placeholder="e.g. Nyon (VD), Zug, Ennetbürgen" />
                  </div>
                  <div class="sp-field">
                    <label for="l-size">Approximate Plot Size (m&sup2;)</label>
                    <input id="l-size" name="plot_size" type="text" placeholder="e.g. 2,500 m²" />
                  </div>
                  <div class="sp-field sp-field-full">
                    <label for="l-msg">Property Details &amp; Confidentiality Notes</label>
                    <textarea id="l-msg" name="details" placeholder="Zoning, current structures, timeline, or NDA request..."></textarea>
                  </div>
                  <div class="sp-consent-row">
                    <input type="checkbox" id="l-consent" required />
                    <label for="l-consent">I agree to the <a href="privacy-policy.html">Privacy Policy</a> (treated in strict Swiss confidentiality)</label>
                  </div>
                  <div class="sp-field-full">
                    <button type="submit" class="sp-proj-btn">
                      <span>Submit Confidential Proposal</span>
                      <span class="arr">&#8599;</span>
                    </button>
                  </div>
                  <div class="sp-form-success">
                    Thank you. Your confidential land proposal has been received directly by Silverpine&rsquo;s acquisitions leadership.
                  </div>
                </form>
              </div>
            </div>

          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: LAND ACQUISITION SEO BRIDGE & MANDATE -->
    <section class="sp-land-callout">
      <div class="sp-container">
        <div class="sp-land-head-grid sp-reveal">
          <div class="sp-land-head-left">
            <span class="sp-eyebrow">Direct Land Acquisition</span>
            <h2 class="sp-section-h2" style="margin-bottom: 0;">Selling Land or Property with Development Potential?</h2>
          </div>
          <div class="sp-land-head-right">
            <p class="sp-lead-copy" style="margin: 0; max-width: none;">
              Silverpine actively acquires residential building land, tear-down estates, and prime plots across Canton de Vaud (La C&ocirc;te, Nyon, Tr&eacute;lex, Givrins, Tannay), Greater Geneva, and Central Switzerland using 100% proprietary family equity.
            </p>
            <a href="land-acquisition.html" class="sp-proj-btn">
              <span>View Acquisition Criteria</span>
              <span class="arr">&#8599;</span>
            </a>
          </div>
        </div>

        <div class="sp-land-three-grid sp-reveal">
          <div class="sp-land-card">
            <h3 class="sp-land-card-title">100% Swiss Family Equity</h3>
            <p class="sp-land-card-desc">Direct capital commitment and decisive evaluation without financing contingencies, third-party committees, or institutional delays.</p>
          </div>
          <div class="sp-land-card">
            <h3 class="sp-land-card-title">Discreet Residual Valuation</h3>
            <p class="sp-land-card-desc">Complimentary, strictly confidential parcel appraisal tailored to uncover and maximise your land&rsquo;s full architectural realization value.</p>
          </div>
          <div class="sp-land-card">
            <h3 class="sp-land-card-title">Flexible Structures</h3>
            <p class="sp-land-card-desc">Outright off-market purchase, co-development partnerships, or tailored handover structures designed around each landowner&rsquo;s personal timeline.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: HEADQUARTERS LOCATION & MAP -->
    <section class="sp-hq-section">
      <div class="sp-container">
        <div class="sp-hq-grid sp-reveal">
          <div class="sp-hq-info">
            <span class="sp-eyebrow">Swiss Headquarters</span>
            <h2 class="sp-section-h2" style="margin: 0;">Ennetb&uuml;rgen,<br />Nidwalden</h2>
            <p class="sp-lead-copy" style="margin: 0;">
              Silverpine AG<br />
              B&uuml;rgenstockstrasse 52<br />
              CH &ndash; 6373 Ennetb&uuml;rgen<br />
              Switzerland
            </p>
            <div style="margin-top: 8px;">
              <a href="https://maps.google.com/?q=B%C3%BCrgenstockstrasse+52,+6373+Ennetb%C3%BCrgen,+Switzerland" target="_blank" rel="noopener" class="sp-proj-btn">
                <span>Open in Google Maps</span>
                <span class="arr">&#8599;</span>
              </a>
            </div>
          </div>
          <div class="sp-hq-map">
            <iframe
              src="https://maps.google.com/maps?q=B%C3%BCrgenstockstrasse+52,+6373+Ennetb%C3%BCrgen,+Switzerland&t=&z=13&ie=UTF8&iwloc=&output=embed"
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
              title="Silverpine AG Headquarters — Ennetbürgen, Switzerland"
            ></iframe>
          </div>
        </div>
      </div>
    </section>
  </main>

  {original_footer_html}
  {SPRINGS_HEADER_JS}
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

      // Switch between General Inquiry & Land Acquisition Pipedrive Form Tabs
      const modeTabs = document.querySelectorAll('.sp-mode-tab');
      const panels = {{
        general: document.getElementById('panel-general'),
        land: document.getElementById('panel-land')
      }};

      function activateMode(mode) {{
        modeTabs.forEach(function (t) {{
          const isMatch = t.getAttribute('data-form-mode') === mode;
          t.classList.toggle('is-active', isMatch);
          t.setAttribute('aria-selected', isMatch ? 'true' : 'false');
        }});
        Object.keys(panels).forEach(function (k) {{
          if (panels[k]) panels[k].classList.toggle('is-active', k === mode);
        }});
      }}

      modeTabs.forEach(function (tab) {{
        tab.addEventListener('click', function () {{
          activateMode(this.getAttribute('data-form-mode'));
        }});
      }});

      // Support deep-linking directly to Land form via contact-us.html?topic=land or #land
      if (window.location.hash === '#land' || window.location.search.indexOf('topic=land') !== -1) {{
        activateMode('land');
      }}

      // Fallback form confirmation UX (until Pipedrive Web Forms replace the fallback forms)
      document.querySelectorAll('.sp-arch-form').forEach(function (form) {{
        form.addEventListener('submit', function (e) {{
          e.preventDefault();
          const box = form.querySelector('.sp-form-success');
          if (box) box.classList.add('is-shown');
          form.reset();
        }});
      }});
    }});
  </script>
</body>
</html>
"""

with open('contact-us.html', 'w', encoding='utf-8') as f:
    f.write(contact_html)
print(f"SUCCESS: Built contact-us.html ({len(contact_html)} bytes)")
