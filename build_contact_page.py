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

    /* Editorial Underline Button */
    .sp-proj-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: space-between;
      min-width: 0;
      gap: 18px;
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
       SECTION 1: FULL-BLEED ARCHITECTURAL HERO (IDENTICAL CONCEPT TO LAND ACQ)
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
      object-position: center 45%;
      filter: brightness(0.84) contrast(1.04);
      transform: scale(1.03);
      transition: transform 8s ease-out;
    }}
    .sp-page-hero.is-ready .sp-hero-media-bg img {{
      transform: scale(1);
    }}
    .sp-hero-scrim {{
      position: absolute;
      inset: 0;
      z-index: 2;
      background: linear-gradient(
        180deg,
        rgba(20, 20, 20, 0.54) 0%,
        rgba(20, 20, 20, 0.26) 44%,
        rgba(20, 20, 20, 0.66) 100%
      );
      pointer-events: none;
    }}

    .sp-hero-inner {{
      position: relative;
      z-index: 5;
      width: 100%;
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .sp-hero-middle-left {{
      max-width: 440px;
      margin-top: auto;
      margin-bottom: auto;
      padding-top: 24px;
    }}
    .sp-hero-eyebrow {{
      display: block;
      font-family: var(--font-body);
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: rgba(255, 255, 255, 0.72);
      margin-bottom: 16px;
    }}
    .sp-hero-middle-left p {{
      font-family: var(--font-body);
      font-size: clamp(14.5px, 1.15vw, 17px);
      font-weight: 300;
      line-height: 1.65;
      color: rgba(255, 255, 255, 0.92);
      margin: 0 0 28px 0;
    }}
    .sp-hero-actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 28px;
      align-items: center;
    }}

    .sp-hero-bottom-right {{
      align-self: flex-end;
      text-align: right;
      max-width: 720px;
      padding-bottom: 8px;
    }}
    .sp-hero-bottom-right h1 {{
      font-family: var(--font-display);
      font-size: clamp(34px, 4.3vw, 60px);
      font-weight: 300;
      line-height: 1.07;
      letter-spacing: -0.015em;
      color: #ffffff;
      margin: 0;
    }}

    /* ========================================================================
       SECTION 2: EDITORIAL INTRO & DIRECT DIRECTORY (PURE WHITE)
       ======================================================================== */
    .sp-contact-intro {{
      background-color: var(--sp-white);
      padding: clamp(88px, 10vw, 140px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-contact-intro-grid {{
      display: grid;
      grid-template-columns: 0.95fr 1.05fr;
      gap: clamp(40px, 6vw, 96px);
      align-items: start;
    }}
    .sp-contact-intro-left h2 {{
      font-family: var(--font-display);
      font-size: clamp(30px, 3.4vw, 48px);
      font-weight: 300;
      line-height: 1.12;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 16px 0 0 0;
    }}
    .sp-contact-intro-right > p {{
      font-family: var(--font-body);
      font-size: 15.5px;
      font-weight: 300;
      line-height: 1.85;
      color: var(--sp-muted);
      margin: 0 0 36px 0;
    }}

    .sp-directory-list {{
      list-style: none;
      margin: 0;
      padding: 0;
    }}
    .sp-directory-list li {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 24px;
      padding: 18px 0;
      border-top: 1px solid var(--sp-hairline);
      flex-wrap: wrap;
    }}
    .sp-directory-list li:last-child {{
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-dir-label {{
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}
    .sp-dir-val {{
      font-family: var(--font-display);
      font-size: clamp(18px, 1.55vw, 22px);
      font-weight: 300;
      color: var(--sp-ink);
      text-decoration: none;
      transition: opacity 0.25s ease;
    }}
    a.sp-dir-val:hover {{
      opacity: 0.65;
    }}

    /* ========================================================================
       SECTION 3: DUAL-MODE INQUIRY & PIPEDRIVE FORM SECTION (#f8f8f8)
       ======================================================================== */
    .sp-contact-form-section {{
      background-color: var(--sp-grey);
      padding: clamp(88px, 10vw, 140px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-contact-form-grid {{
      display: grid;
      grid-template-columns: 0.85fr 1.15fr;
      gap: clamp(40px, 6vw, 88px);
      align-items: start;
    }}
    .sp-contact-desk h2 {{
      font-family: var(--font-display);
      font-size: clamp(30px, 3.2vw, 46px);
      font-weight: 300;
      line-height: 1.12;
      color: var(--sp-ink);
      margin: 14px 0 22px 0;
    }}
    .sp-contact-desk > p {{
      font-family: var(--font-body);
      font-size: 15px;
      font-weight: 300;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0 0 32px 0;
    }}

    /* Clean Architectural Mode Switcher */
    .sp-form-mode-tabs {{
      display: flex;
      flex-direction: column;
      border-top: 1px solid var(--sp-hairline);
      margin-bottom: 36px;
    }}
    .sp-mode-tab {{
      appearance: none;
      background: transparent;
      border: none;
      border-bottom: 1px solid var(--sp-hairline);
      padding: 20px 18px;
      text-align: left;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      transition: background-color 0.28s ease, color 0.28s ease;
    }}
    .sp-mode-tab:hover {{
      background-color: rgba(255, 255, 255, 0.72);
    }}
    .sp-mode-tab.is-active {{
      background-color: var(--sp-charcoal);
      color: #ffffff;
    }}
    .sp-mode-tab-title {{
      display: block;
      font-family: var(--font-display);
      font-size: 20px;
      font-weight: 300;
      color: var(--sp-ink);
      margin-bottom: 4px;
    }}
    .sp-mode-tab.is-active .sp-mode-tab-title {{
      color: #ffffff;
    }}
    .sp-mode-tab-desc {{
      display: block;
      font-family: var(--font-body);
      font-size: 12px;
      font-weight: 300;
      color: var(--sp-subtle);
      line-height: 1.5;
    }}
    .sp-mode-tab.is-active .sp-mode-tab-desc {{
      color: rgba(255, 255, 255, 0.72);
    }}
    .sp-mode-tab-arrow {{
      font-size: 14px;
      color: var(--sp-subtle);
      transition: transform 0.28s ease, color 0.28s ease;
    }}
    .sp-mode-tab.is-active .sp-mode-tab-arrow {{
      color: #ffffff;
      transform: translateX(3px);
    }}

    .sp-desk-note {{
      padding-top: 24px;
      border-top: 1px solid var(--sp-hairline);
      margin-bottom: 28px;
    }}
    .sp-desk-note p {{
      font-size: 13.5px;
      font-weight: 300;
      line-height: 1.75;
      color: var(--sp-muted);
      margin: 10px 0 0 0;
    }}

    /* Form Card & Pipedrive Slots (Matching Land Acquisition Card 1:1) */
    .sp-form-card {{
      background-color: var(--sp-white);
      border: 1px solid var(--sp-hairline);
      padding: clamp(28px, 4vw, 52px);
    }}
    .sp-form-panel {{
      display: none;
    }}
    .sp-form-panel.is-active {{
      display: block;
    }}
    .sp-form-card-head {{
      padding-bottom: 24px;
      margin-bottom: 28px;
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-form-card-head h3 {{
      font-family: var(--font-display);
      font-size: clamp(22px, 2vw, 28px);
      font-weight: 300;
      color: var(--sp-ink);
      margin: 10px 0 8px 0;
    }}
    .sp-form-card-head p {{
      font-size: 13.5px;
      font-weight: 300;
      line-height: 1.65;
      color: var(--sp-muted);
      margin: 0;
    }}

    .sp-pipedrive-slot {{
      width: 100%;
    }}

    .sp-form-row-2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 20px;
    }}
    .sp-field {{
      margin-bottom: 22px;
    }}
    .sp-field label {{
      display: block;
      font-family: var(--font-body);
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 8px;
    }}
    .sp-field input,
    .sp-field select,
    .sp-field textarea {{
      width: 100%;
      padding: 12px 0;
      border: none;
      border-bottom: 1px solid #d4d4d4;
      background: transparent;
      font-family: var(--font-body);
      font-size: 14.5px;
      font-weight: 300;
      color: var(--sp-ink);
      border-radius: 0;
      outline: none;
      transition: border-color 0.25s ease;
    }}
    .sp-field input:focus,
    .sp-field select:focus,
    .sp-field textarea:focus {{
      border-bottom-color: var(--sp-charcoal);
    }}
    .sp-field textarea {{
      min-height: 104px;
      resize: vertical;
      line-height: 1.6;
    }}
    .sp-checkbox-row {{
      display: flex;
      align-items: flex-start;
      gap: 12px;
      margin: 8px 0 28px 0;
      font-size: 12.5px;
      font-weight: 300;
      line-height: 1.6;
      color: var(--sp-muted);
    }}
    .sp-checkbox-row input[type="checkbox"] {{
      width: 15px;
      height: 15px;
      margin-top: 2px;
      accent-color: var(--sp-charcoal);
      flex-shrink: 0;
    }}
    .sp-checkbox-row a {{
      color: var(--sp-ink);
      text-decoration: underline;
      text-underline-offset: 3px;
    }}
    .sp-submit-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 14px;
      padding: 15px 34px;
      background-color: var(--sp-charcoal);
      color: #ffffff;
      border: 1px solid var(--sp-charcoal);
      font-family: var(--font-body);
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      cursor: pointer;
      transition: background-color 0.3s ease, color 0.3s ease;
    }}
    .sp-submit-btn:hover {{
      background-color: #161616;
      border-color: #161616;
    }}
    .sp-form-feedback {{
      display: none;
      margin-top: 18px;
      padding: 16px 18px;
      background-color: var(--sp-grey);
      border: 1px solid var(--sp-hairline);
      font-size: 13.5px;
      line-height: 1.65;
      color: var(--sp-ink);
    }}
    .sp-form-feedback.is-shown {{
      display: block;
    }}

    /* ========================================================================
       SECTION 4: LAND ACQUISITION SEO BRIDGE (PURE WHITE, 2x2 HAIRLINE GRID)
       ======================================================================== */
    .sp-contact-land-bridge {{
      background-color: var(--sp-white);
      padding: clamp(88px, 10vw, 136px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-section-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 32px;
      margin-bottom: clamp(44px, 5.5vw, 72px);
    }}
    .sp-section-header h2 {{
      font-family: var(--font-display);
      font-size: clamp(30px, 3.3vw, 46px);
      font-weight: 300;
      line-height: 1.12;
      color: var(--sp-ink);
      margin: 14px 0 0 0;
      max-width: 580px;
    }}
    .sp-section-header-right {{
      max-width: 460px;
    }}
    .sp-section-header-right p {{
      font-family: var(--font-body);
      font-size: 14.5px;
      font-weight: 300;
      line-height: 1.75;
      color: var(--sp-muted);
      margin: 0 0 22px 0;
    }}

    .sp-adv-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      border-top: 1px solid var(--sp-hairline);
      border-left: 1px solid var(--sp-hairline);
      background-color: var(--sp-white);
    }}
    .sp-adv-card {{
      padding: clamp(32px, 3.8vw, 52px);
      border-right: 1px solid var(--sp-hairline);
      border-bottom: 1px solid var(--sp-hairline);
      background-color: var(--sp-white);
      transition: background-color 0.35s ease;
    }}
    .sp-adv-card:hover {{
      background-color: #fcfcfc;
    }}
    .sp-adv-card h3 {{
      font-family: var(--font-display);
      font-size: clamp(22px, 2vw, 28px);
      font-weight: 300;
      color: var(--sp-ink);
      margin: 0 0 14px 0;
      line-height: 1.22;
    }}
    .sp-adv-card p {{
      font-family: var(--font-body);
      font-size: 14.5px;
      font-weight: 300;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0;
    }}

    /* ========================================================================
       SECTION 5: SWISS HEADQUARTERS & MAP (#f8f8f8)
       ======================================================================== */
    .sp-hq-section {{
      background-color: var(--sp-grey);
      padding: clamp(88px, 10vw, 136px) 0;
    }}
    .sp-hq-grid {{
      display: grid;
      grid-template-columns: 0.78fr 1.22fr;
      gap: clamp(40px, 6vw, 88px);
      align-items: center;
    }}
    .sp-hq-info h2 {{
      font-family: var(--font-display);
      font-size: clamp(30px, 3.2vw, 44px);
      font-weight: 300;
      line-height: 1.14;
      color: var(--sp-ink);
      margin: 14px 0 22px 0;
    }}
    .sp-hq-info p {{
      font-family: var(--font-body);
      font-size: 15px;
      font-weight: 300;
      line-height: 1.85;
      color: var(--sp-muted);
      margin: 0 0 32px 0;
    }}
    .sp-hq-map {{
      width: 100%;
      height: clamp(340px, 42vh, 460px);
      border: 1px solid var(--sp-hairline);
      background-color: var(--sp-white);
      overflow: hidden;
    }}
    .sp-hq-map iframe {{
      width: 100%;
      height: 100%;
      border: 0;
      filter: grayscale(100%) contrast(1.04);
      display: block;
    }}

    /* ========================================================================
       RESPONSIVE BREAKPOINTS
       ======================================================================== */
    @media (max-width: 980px) {{
      .sp-contact-intro-grid,
      .sp-contact-form-grid,
      .sp-hq-grid {{
        grid-template-columns: 1fr;
      }}
      .sp-section-header {{
        flex-direction: column;
        align-items: flex-start;
      }}
      .sp-adv-grid {{
        grid-template-columns: 1fr;
      }}
    }}
    @media (max-width: 680px) {{
      .sp-page-hero {{
        height: 82vh;
        min-height: 560px;
        padding: 96px 24px 28px;
      }}
      .sp-hero-bottom-right {{
        align-self: flex-start;
        text-align: left;
      }}
      .sp-form-row-2 {{
        grid-template-columns: 1fr;
        gap: 0;
      }}
    }}
"""

JSON_LD = """  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "ContactPage",
        "@id": "https://silverpine.ch/contact-us.html#webpage",
        "url": "https://silverpine.ch/contact-us.html",
        "name": "Contact Silverpine | Swiss Real Estate Developer & Land Buyer",
        "description": "Contact Silverpine AG in Ennetbürgen, Switzerland for luxury residential inquiries, off-market development partnerships, or confidential land acquisition proposals across Vaud, Geneva, and Central Switzerland.",
        "inLanguage": "en-US"
      },
      {
        "@type": "RealEstateAgent",
        "@id": "https://silverpine.ch/#organization",
        "name": "Silverpine AG",
        "url": "https://silverpine.ch/",
        "telephone": "+41 79 395 49 58",
        "email": "info@silverpine.ch",
        "address": {
          "@type": "PostalAddress",
          "streetAddress": "Bürgenstockstrasse 52",
          "addressLocality": "Ennetbürgen",
          "postalCode": "6373",
          "addressCountry": "CH"
        },
        "areaServed": [
          {"@type": "AdministrativeArea", "name": "Canton de Vaud"},
          {"@type": "AdministrativeArea", "name": "District de Nyon"},
          {"@type": "AdministrativeArea", "name": "Canton de Genève"},
          {"@type": "AdministrativeArea", "name": "Canton of Nidwalden"},
          {"@type": "AdministrativeArea", "name": "Canton of Lucerne"},
          {"@type": "AdministrativeArea", "name": "Canton of Zug"}
        ]
      }
    ]
  }
  </script>"""

PAGE_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Contact Silverpine | Swiss Real Estate Developer &amp; Land Buyer</title>
  <meta name="description" content="Contact Silverpine AG in Ennetbürgen, Switzerland for luxury residential inquiries, partnerships, or confidential land sales across Canton de Vaud, Geneva, and Central Switzerland." />
  <link rel="canonical" href="https://silverpine.ch/contact-us.html" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Contact Silverpine | Swiss Real Estate Developer &amp; Land Buyer" />
  <meta property="og:description" content="Direct, confidential communication with Silverpine AG for residential inquiries and off-market Swiss land acquisitions." />
  <meta property="og:url" content="https://silverpine.ch/contact-us.html" />
  <meta property="og:site_name" content="Silverpine" />
  <meta property="og:image" content="assets/images/contact-gallery.webp" />
  <link rel="icon" type="image/jpeg" sizes="32x32" href="assets/images/cropped-silverpine-favicon-32x32.jpg" />
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/cropped-silverpine-favicon-180x180.jpg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet" />
{JSON_LD}
  <style id="sp-springs-header-css">
{SPRINGS_HEADER_CSS}
  </style>
  <style id="sp-menu-footer-css">
{shared_menu_footer_css}
  </style>
  <style id="sp-contact-page-css">
{CONTACT_CSS}
  </style>
</head>
<body class="sp-contact-page">

  {make_springs_header("contact-us.html", start_dark=True)}

  {springs_menu_html}

  <main>

    <!-- ======================================================================
         SECTION 1: FULL-BLEED ARCHITECTURAL HERO (MATCHING LAND ACQUISITION)
         ====================================================================== -->
    <section class="sp-page-hero" id="spContactHero" data-header-theme="dark">
      <div class="sp-hero-media-bg" aria-hidden="true">
        <img src="assets/images/contact-gallery.webp" alt="Silverpine Swiss Architectural Interior" fetchpriority="high" />
      </div>
      <div class="sp-hero-scrim" aria-hidden="true"></div>

      <div class="sp-hero-inner">
        <div class="sp-hero-middle-left">
          <span class="sp-hero-eyebrow">Silverpine AG &middot; Switzerland</span>
          <p>Get in touch to learn more about our residences, share a confidential land opportunity, or explore a long-term development partnership across Switzerland.</p>
          <div class="sp-hero-actions">
            <a href="#inquiry-forms" class="sp-proj-btn sp-proj-btn--light" data-jump-mode="general">
              <span>Send a Message</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
            <a href="#inquiry-forms" class="sp-proj-btn sp-proj-btn--light" data-jump-mode="land">
              <span>Sell Land or Property</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
          </div>
        </div>

        <div class="sp-hero-bottom-right">
          <h1>Start a Conversation<br />with Silverpine.</h1>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 2: DIRECT COMMUNICATION & DIRECTORY (PURE WHITE)
         ====================================================================== -->
    <section class="sp-contact-intro">
      <div class="sp-container">
        <div class="sp-contact-intro-grid">
          <div class="sp-contact-intro-left sp-reveal">
            <span class="sp-eyebrow">Direct Communication</span>
            <h2>Personal, Direct, and Strictly Confidential</h2>
          </div>

          <div class="sp-contact-intro-right sp-reveal">
            <p>As a family-owned Swiss real estate developer based in Nidwalden, every inquiry is reviewed directly by our leadership team. Whether you are inquiring about an upcoming residence or presenting an off-market parcel, we respond personally and discreetly.</p>

            <ul class="sp-directory-list">
              <li>
                <span class="sp-dir-label">Telephone</span>
                <a href="tel:+41793954958" class="sp-dir-val">+41 79 395 49 58</a>
              </li>
              <li>
                <span class="sp-dir-label">General Inquiries</span>
                <a href="mailto:info@silverpine.ch" class="sp-dir-val">info@silverpine.ch</a>
              </li>
              <li>
                <span class="sp-dir-label">Sales &amp; Land Desk</span>
                <a href="mailto:sales@silverpine.ch" class="sp-dir-val">sales@silverpine.ch</a>
              </li>
              <li>
                <span class="sp-dir-label">Headquarters</span>
                <span class="sp-dir-val">Ennetb&uuml;rgen, Nidwalden</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 3: DUAL-MODE INQUIRY & PIPEDRIVE FORM SPLIT (#f8f8f8)
         ====================================================================== -->
    <section class="sp-contact-form-section" id="inquiry-forms">
      <div class="sp-container">
        <div class="sp-contact-form-grid">

          <!-- Left Column: Inquiry Switcher + Discretion Note -->
          <div class="sp-contact-desk sp-reveal">
            <span class="sp-eyebrow">Reach Our Team</span>
            <h2>How May We Assist You?</h2>
            <p>Select the relevant pathway below so your message routes directly to our residential sales desk or our land acquisition leadership.</p>

            <div class="sp-form-mode-tabs" role="tablist" aria-label="Choose inquiry type">
              <button type="button" class="sp-mode-tab is-active" data-form-mode="general" role="tab" aria-selected="true">
                <div>
                  <span class="sp-mode-tab-title">General &amp; Project Inquiry</span>
                  <span class="sp-mode-tab-desc">Residences, private brochures, site visits, partnerships</span>
                </div>
                <span class="sp-mode-tab-arrow" aria-hidden="true">&rarr;</span>
              </button>
              <button type="button" class="sp-mode-tab" data-form-mode="land" role="tab" aria-selected="false">
                <div>
                  <span class="sp-mode-tab-title">Sell Land or Property</span>
                  <span class="sp-mode-tab-desc">Confidential off-market plots &amp; redevelopment proposals</span>
                </div>
                <span class="sp-mode-tab-arrow" aria-hidden="true">&rarr;</span>
              </button>
            </div>

            <div class="sp-desk-note">
              <span class="sp-eyebrow">Strict Swiss Discretion</span>
              <p>For off-market landowner or broker submissions requiring a formal NDA prior to sharing cadastral documentation, indicate so in your message or call us directly.</p>
            </div>

            <a href="land-acquisition.html" class="sp-proj-btn">
              <span>View Full Land Acquisition Criteria</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
          </div>

          <!-- Right Column: White Form Card with Dual Pipedrive Slots -->
          <div class="sp-form-card sp-reveal">

            <!-- PANEL 1: GENERAL & PROJECT INQUIRY (PIPEDRIVE SLOT #1) -->
            <div class="sp-form-panel is-active" id="panel-general" role="tabpanel">
              <div class="sp-form-card-head">
                <span class="sp-eyebrow">Projects &amp; General</span>
                <h3>Send a Message</h3>
                <p>Inquire about Domaine de Bellevue, upcoming Swiss residential releases, or general collaborations.</p>
              </div>

              <!-- ============================================================
                   PIPEDRIVE WEB FORM EMBED SLOT 1 (GENERAL / PROJECT INQUIRY)
                   Replace the fallback <form> inside #spPipedriveGeneral with
                   your Pipedrive Web Form snippet:
                   <div class="pipedriveWebForms" data-pd-webforms="https://webforms.pipedrive.com/f/YOUR_GENERAL_FORM_ID">
                     <script src="https://webforms.pipedrive.com/f/loader"></script>
                   </div>
                   ============================================================ -->
              <div id="spPipedriveGeneral" class="sp-pipedrive-slot" data-pipedrive-form="general-inquiry">
                <form id="spGeneralContactForm" novalidate>
                  <div class="sp-form-row-2">
                    <div class="sp-field">
                      <label for="spGenFirst">First Name *</label>
                      <input type="text" id="spGenFirst" name="first_name" required autocomplete="given-name" placeholder="Your first name" />
                    </div>
                    <div class="sp-field">
                      <label for="spGenLast">Last Name *</label>
                      <input type="text" id="spGenLast" name="last_name" required autocomplete="family-name" placeholder="Your last name" />
                    </div>
                  </div>

                  <div class="sp-form-row-2">
                    <div class="sp-field">
                      <label for="spGenEmail">Email Address *</label>
                      <input type="email" id="spGenEmail" name="email" required autocomplete="email" placeholder="name@example.ch" />
                    </div>
                    <div class="sp-field">
                      <label for="spGenPhone">Telephone</label>
                      <input type="tel" id="spGenPhone" name="phone" autocomplete="tel" placeholder="+41 ..." />
                    </div>
                  </div>

                  <div class="sp-field">
                    <label for="spGenTopic">Inquiry Topic *</label>
                    <select id="spGenTopic" name="topic" required>
                      <option value="">Select inquiry type</option>
                      <option value="Domaine de Bellevue (Trélex)">Domaine de Bellevue (Tr&eacute;lex)</option>
                      <option value="Upcoming Releases (Clos de Tannay / Panorama House)">Upcoming Releases (Clos de Tannay / Panorama House)</option>
                      <option value="Collaboration / Partnership">Collaboration / Partnership</option>
                      <option value="Broker or Agent Inquiry">Broker or Agent Inquiry</option>
                      <option value="General Inquiry">General Question</option>
                    </select>
                  </div>

                  <div class="sp-field">
                    <label for="spGenMsg">Message *</label>
                    <textarea id="spGenMsg" name="message" required placeholder="How may we assist you?"></textarea>
                  </div>

                  <label class="sp-checkbox-row">
                    <input type="checkbox" id="spGenConsent" required />
                    <span>I acknowledge Silverpine&rsquo;s <a href="privacy-policy.html">Privacy Policy</a> and agree to be contacted regarding my inquiry.</span>
                  </label>

                  <button type="submit" class="sp-submit-btn">
                    <span>Submit Inquiry</span>
                    <span aria-hidden="true">&#8599;</span>
                  </button>

                  <div id="spGenFeedback" class="sp-form-feedback" role="status" aria-live="polite"></div>
                </form>
              </div>
            </div>

            <!-- PANEL 2: SELL LAND OR PROPERTY (PIPEDRIVE SLOT #2) -->
            <div class="sp-form-panel" id="panel-land" role="tabpanel">
              <div class="sp-form-card-head">
                <span class="sp-eyebrow">Strictly Confidential &middot; NDA Available</span>
                <h3>Submit a Land or Property Opportunity</h3>
                <p>Direct off-market proposals from landowners, estates, family offices, notaries, and brokers.</p>
              </div>

              <!-- ============================================================
                   PIPEDRIVE WEB FORM EMBED SLOT 2 (LAND ACQUISITION)
                   Replace the fallback <form> inside #spPipedriveLand with
                   your Pipedrive Web Form snippet:
                   <div class="pipedriveWebForms" data-pd-webforms="https://webforms.pipedrive.com/f/YOUR_LAND_FORM_ID">
                     <script src="https://webforms.pipedrive.com/f/loader"></script>
                   </div>
                   ============================================================ -->
              <div id="spPipedriveLand" class="sp-pipedrive-slot" data-pipedrive-form="land-proposal">
                <form id="spContactLandForm" novalidate>
                  <div class="sp-form-row-2">
                    <div class="sp-field">
                      <label for="spCLandName">Full Name *</label>
                      <input type="text" id="spCLandName" name="name" required autocomplete="name" placeholder="Owner or representative name" />
                    </div>
                    <div class="sp-field">
                      <label for="spCLandRole">Your Capacity *</label>
                      <select id="spCLandRole" name="role" required>
                        <option value="Landowner / Seller">Landowner / Property Owner</option>
                        <option value="Family Office / Estate">Family Office / Estate (Hoirie)</option>
                        <option value="Broker / Advisor">Real Estate Broker / Advisor</option>
                        <option value="Notary / Legal">Notary / Legal Representative</option>
                      </select>
                    </div>
                  </div>

                  <div class="sp-form-row-2">
                    <div class="sp-field">
                      <label for="spCLandEmail">Email Address *</label>
                      <input type="email" id="spCLandEmail" name="email" required autocomplete="email" placeholder="name@example.ch" />
                    </div>
                    <div class="sp-field">
                      <label for="spCLandPhone">Telephone</label>
                      <input type="tel" id="spCLandPhone" name="phone" autocomplete="tel" placeholder="+41 ..." />
                    </div>
                  </div>

                  <div class="sp-form-row-2">
                    <div class="sp-field">
                      <label for="spCLandLoc">Municipality &amp; Canton *</label>
                      <input type="text" id="spCLandLoc" name="location" required placeholder="e.g. Tr&eacute;lex (VD), Nyon, Ennetb&uuml;rgen (NW)" />
                    </div>
                    <div class="sp-field">
                      <label for="spCLandSize">Approx. Plot Area / Parcel No.</label>
                      <input type="text" id="spCLandSize" name="plot_size" placeholder="e.g. 2,400 m&sup2; / Parcel #412" />
                    </div>
                  </div>

                  <div class="sp-field">
                    <label for="spCLandNotes">Property Overview &amp; Confidentiality Notes</label>
                    <textarea id="spCLandNotes" name="notes" placeholder="Share any relevant details (bare land, existing villa, zoning, NDA request, or target timeline)."></textarea>
                  </div>

                  <label class="sp-checkbox-row">
                    <input type="checkbox" id="spCLandConsent" required />
                    <span>I acknowledge Silverpine&rsquo;s <a href="privacy-policy.html">Privacy Policy</a> and request that this submission be handled in strict confidence.</span>
                  </label>

                  <button type="submit" class="sp-submit-btn">
                    <span>Submit Confidential Proposal</span>
                    <span aria-hidden="true">&#8599;</span>
                  </button>

                  <div id="spCLandFeedback" class="sp-form-feedback" role="status" aria-live="polite"></div>
                </form>
              </div>
            </div>

          </div>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 4: DIRECT LAND ACQUISITION SEO BRIDGE (PURE WHITE)
         ====================================================================== -->
    <section class="sp-contact-land-bridge">
      <div class="sp-container">
        <div class="sp-section-header sp-reveal">
          <div>
            <span class="sp-eyebrow">Direct Land Acquisition</span>
            <h2>Selling Land or Property with Development Potential?</h2>
          </div>
          <div class="sp-section-header-right">
            <p>Silverpine actively acquires residential building plots, tear-down estates, and redevelopment sites across Canton de Vaud (Nyon, La C&ocirc;te), Greater Geneva, and Central Switzerland using independent family capital.</p>
            <a href="land-acquisition.html" class="sp-proj-btn">
              <span>Explore Land Acquisition</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
          </div>
        </div>

        <div class="sp-adv-grid sp-reveal">
          <article class="sp-adv-card">
            <h3>100% Swiss Family Equity</h3>
            <p>Direct capital commitment and decisive evaluation without financing contingencies, third-party brokerage fees, or institutional committee delays.</p>
          </article>

          <article class="sp-adv-card">
            <h3>Discreet Residual Valuation</h3>
            <p>Complimentary, strictly confidential parcel appraisal conducted by our in-house architects to reflect the full architectural realization value of your land.</p>
          </article>

          <article class="sp-adv-card">
            <h3>Flexible Deal Structures</h3>
            <p>Outright off-market purchase, delayed handover with continued occupancy, joint ventures, or turnkey villa swaps tailored around your personal timeline.</p>
          </article>

          <article class="sp-adv-card">
            <h3>Absolute Discretion</h3>
            <p>Zero public listings, portals, or neighborhood signage. We sign a formal Non-Disclosure Agreement prior to reviewing any parcel documentation.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 5: SWISS HEADQUARTERS & MONOCHROME MAP (#f8f8f8)
         ====================================================================== -->
    <section class="sp-hq-section">
      <div class="sp-container">
        <div class="sp-hq-grid">
          <div class="sp-hq-info sp-reveal">
            <span class="sp-eyebrow">Swiss Headquarters</span>
            <h2>Ennetb&uuml;rgen,<br />Nidwalden</h2>
            <p>
              Silverpine AG<br />
              B&uuml;rgenstockstrasse 52<br />
              CH &ndash; 6373 Ennetb&uuml;rgen<br />
              Switzerland
            </p>
            <a href="https://maps.google.com/?q=B%C3%BCrgenstockstrasse+52,+6373+Ennetb%C3%BCrgen,+Switzerland" target="_blank" rel="noopener" class="sp-proj-btn">
              <span>Open in Google Maps</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
          </div>

          <div class="sp-hq-map sp-reveal">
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

  <script id="sp-contact-page-js">
    (function() {{
      // Hero settle animation
      const hero = document.getElementById('spContactHero');
      if (hero) {{
        requestAnimationFrame(function() {{ hero.classList.add('is-ready'); }});
      }}

      // Reveal on scroll
      const reveals = document.querySelectorAll('.sp-reveal');
      if ('IntersectionObserver' in window) {{
        const io = new IntersectionObserver(function(entries) {{
          entries.forEach(function(e) {{
            if (e.isIntersecting) {{
              e.target.classList.add('is-visible');
              io.unobserve(e.target);
            }}
          }});
        }}, {{ threshold: 0.12, rootMargin: '0px 0px -40px 0px' }});
        reveals.forEach(function(el) {{ io.observe(el); }});
      }} else {{
        reveals.forEach(function(el) {{ el.classList.add('is-visible'); }});
      }}

      // Dual-mode Pipedrive form switcher (General Inquiry vs Sell Land)
      const tabs = document.querySelectorAll('.sp-mode-tab');
      const panelGeneral = document.getElementById('panel-general');
      const panelLand = document.getElementById('panel-land');

      function setMode(mode) {{
        const isLand = (mode === 'land');
        tabs.forEach(function(btn) {{
          const active = (btn.getAttribute('data-form-mode') === (isLand ? 'land' : 'general'));
          btn.classList.toggle('is-active', active);
          btn.setAttribute('aria-selected', active ? 'true' : 'false');
        }});
        if (panelGeneral) panelGeneral.classList.toggle('is-active', !isLand);
        if (panelLand) panelLand.classList.toggle('is-active', isLand);
      }}

      tabs.forEach(function(btn) {{
        btn.addEventListener('click', function() {{
          setMode(btn.getAttribute('data-form-mode'));
        }});
      }});

      document.querySelectorAll('[data-jump-mode]').forEach(function(link) {{
        link.addEventListener('click', function() {{
          setMode(link.getAttribute('data-jump-mode'));
        }});
      }});

      // Support deep links: contact-us.html#land or contact-us.html?topic=land
      const hash = (window.location.hash || '').toLowerCase();
      const params = new URLSearchParams(window.location.search);
      if (hash === '#land' || (params.get('topic') || '').toLowerCase() === 'land') {{
        setMode('land');
      }}

      // Fallback General Form handler (active until Pipedrive embed replaces it)
      const genForm = document.getElementById('spGeneralContactForm');
      const genFb = document.getElementById('spGenFeedback');
      if (genForm && genFb) {{
        genForm.addEventListener('submit', function(e) {{
          e.preventDefault();
          const fname = (document.getElementById('spGenFirst').value || '').trim();
          const lname = (document.getElementById('spGenLast').value || '').trim();
          const email = (document.getElementById('spGenEmail').value || '').trim();
          const topic = (document.getElementById('spGenTopic').value || '').trim();
          const msg = (document.getElementById('spGenMsg').value || '').trim();
          const consent = document.getElementById('spGenConsent').checked;

          if (!fname || !lname || !email || !topic || !msg || !consent) {{
            genFb.textContent = 'Please complete all required fields and acknowledge our Privacy Policy.';
            genFb.classList.add('is-shown');
            return;
          }}

          const phone = document.getElementById('spGenPhone').value;
          const subject = encodeURIComponent('Silverpine Inquiry — ' + topic);
          const body = encodeURIComponent(
            'Name: ' + fname + ' ' + lname + '\\n' +
            'Email: ' + email + '\\n' +
            'Telephone: ' + (phone || 'Not provided') + '\\n' +
            'Topic: ' + topic + '\\n\\n' +
            'Message:\\n' + msg
          );

          genFb.innerHTML = 'Thank you, <strong>' + fname.replace(/</g, '&lt;') + '</strong>. Your inquiry is prepared for our team. <a href="mailto:info@silverpine.ch?subject=' + subject + '&body=' + body + '" style="color:#2d2d2d;text-decoration:underline;">Click here if your email client did not open automatically</a>, or call <a href="tel:+41793954958" style="color:#2d2d2d;text-decoration:underline;">+41 79 395 49 58</a>.';
          genFb.classList.add('is-shown');
          window.location.href = 'mailto:info@silverpine.ch?subject=' + subject + '&body=' + body;
        }});
      }}

      // Fallback Land Form handler (active until Pipedrive embed replaces it)
      const landForm = document.getElementById('spContactLandForm');
      const landFb = document.getElementById('spCLandFeedback');
      if (landForm && landFb) {{
        landForm.addEventListener('submit', function(e) {{
          e.preventDefault();
          const name = (document.getElementById('spCLandName').value || '').trim();
          const email = (document.getElementById('spCLandEmail').value || '').trim();
          const loc = (document.getElementById('spCLandLoc').value || '').trim();
          const consent = document.getElementById('spCLandConsent').checked;

          if (!name || !email || !loc || !consent) {{
            landFb.textContent = 'Please complete all required fields (Name, Email, Municipality & Canton) and confirm confidentiality acknowledgment.';
            landFb.classList.add('is-shown');
            return;
          }}

          const role = document.getElementById('spCLandRole').value;
          const phone = document.getElementById('spCLandPhone').value;
          const size = document.getElementById('spCLandSize').value;
          const notes = document.getElementById('spCLandNotes').value;

          const subject = encodeURIComponent('Confidential Land Proposal — ' + loc);
          const body = encodeURIComponent(
            'Name: ' + name + '\\n' +
            'Capacity: ' + role + '\\n' +
            'Email: ' + email + '\\n' +
            'Telephone: ' + (phone || 'Not provided') + '\\n' +
            'Municipality & Canton: ' + loc + '\\n' +
            'Approx. Area / Parcel: ' + (size || 'Not provided') + '\\n\\n' +
            'Overview:\\n' + (notes || '—')
          );

          landFb.innerHTML = 'Thank you, <strong>' + name.replace(/</g, '&lt;') + '</strong>. Your confidential proposal is prepared for Stefan Meister&rsquo;s desk. <a href="mailto:sales@silverpine.ch?subject=' + subject + '&body=' + body + '" style="color:#2d2d2d;text-decoration:underline;">Click here if your email client did not open automatically</a>, or call <a href="tel:+41793954958" style="color:#2d2d2d;text-decoration:underline;">+41 79 395 49 58</a>.';
          landFb.classList.add('is-shown');
          window.location.href = 'mailto:sales@silverpine.ch?subject=' + subject + '&body=' + body;
        }});
      }}
    }})();
  </script>
</body>
</html>
"""

with open('contact-us.html', 'w', encoding='utf-8') as f:
    f.write(PAGE_HTML)

print("SUCCESS: Built contact-us.html matching Land Acquisition architectural concept (" + str(len(PAGE_HTML)) + " bytes)")
