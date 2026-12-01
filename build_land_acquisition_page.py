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

LAND_CSS = f"""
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
       SECTION 1: FULL-BLEED ARCHITECTURAL HERO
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
      object-position: center 46%;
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
       SECTION 2: GENERATIONAL, DIRECT PARTNER (PURE WHITE)
       ======================================================================== */
    .sp-land-intro {{
      background-color: var(--sp-white);
      padding: clamp(88px, 10vw, 140px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-land-intro-grid {{
      display: grid;
      grid-template-columns: 0.95fr 1.05fr;
      gap: clamp(40px, 6vw, 96px);
      align-items: start;
    }}
    .sp-land-intro-left h2 {{
      font-family: var(--font-display);
      font-size: clamp(30px, 3.4vw, 48px);
      font-weight: 300;
      line-height: 1.12;
      letter-spacing: -0.015em;
      color: var(--sp-ink);
      margin: 16px 0 0 0;
    }}
    .sp-land-intro-right p {{
      font-family: var(--font-body);
      font-size: 15.5px;
      font-weight: 300;
      line-height: 1.85;
      color: var(--sp-muted);
      margin: 0 0 22px 0;
    }}
    .sp-land-founder-note {{
      margin-top: 36px;
      padding-top: 28px;
      border-top: 1px solid var(--sp-hairline);
    }}
    .sp-land-founder-note blockquote {{
      margin: 0 0 14px 0;
      font-family: var(--font-display);
      font-size: clamp(19px, 1.75vw, 24px);
      font-weight: 300;
      font-style: normal;
      line-height: 1.48;
      color: var(--sp-ink);
    }}
    .sp-land-founder-note cite {{
      display: block;
      font-family: var(--font-body);
      font-style: normal;
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}

    /* ========================================================================
       SECTION 3: ADVANTAGES OF SELLING DIRECTLY (#f8f8f8 ARCHITECTURAL GRID)
       ======================================================================== */
    .sp-land-advantages {{
      background-color: var(--sp-grey);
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
      max-width: 560px;
    }}
    .sp-section-header p {{
      font-family: var(--font-body);
      font-size: 14.5px;
      font-weight: 300;
      line-height: 1.75;
      color: var(--sp-muted);
      margin: 0;
      max-width: 440px;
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
       SECTION 4: ACQUISITION CRITERIA MATRIX (PURE WHITE)
       ======================================================================== */
    .sp-land-criteria {{
      background-color: var(--sp-white);
      padding: clamp(88px, 10vw, 136px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-criteria-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: clamp(40px, 6vw, 88px);
      border-top: 1px solid var(--sp-hairline);
      padding-top: clamp(40px, 5vw, 60px);
    }}
    .sp-criteria-col h3 {{
      font-family: var(--font-display);
      font-size: clamp(24px, 2.2vw, 32px);
      font-weight: 300;
      color: var(--sp-ink);
      margin: 10px 0 28px 0;
      line-height: 1.2;
    }}
    .sp-criteria-list {{
      list-style: none;
      margin: 0;
      padding: 0;
    }}
    .sp-criteria-list li {{
      padding: 20px 0;
      border-top: 1px solid var(--sp-hairline);
    }}
    .sp-criteria-list li:last-child {{
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-criteria-item-title {{
      display: block;
      font-family: var(--font-body);
      font-size: 12.5px;
      font-weight: 500;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--sp-ink);
      margin-bottom: 8px;
    }}
    .sp-criteria-item-desc {{
      display: block;
      font-family: var(--font-body);
      font-size: 14.5px;
      font-weight: 300;
      line-height: 1.75;
      color: var(--sp-muted);
    }}

    /* ========================================================================
       SECTION 5: CONFIDENTIAL LAND PROPOSAL FORM (PIPEDRIVE READY — #f8f8f8)
       ======================================================================== */
    .sp-land-form-section {{
      background-color: var(--sp-grey);
      padding: clamp(88px, 10vw, 140px) 0;
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-land-form-grid {{
      display: grid;
      grid-template-columns: 0.85fr 1.15fr;
      gap: clamp(40px, 6vw, 88px);
      align-items: start;
    }}
    .sp-land-desk h2 {{
      font-family: var(--font-display);
      font-size: clamp(30px, 3.2vw, 46px);
      font-weight: 300;
      line-height: 1.12;
      color: var(--sp-ink);
      margin: 14px 0 22px 0;
    }}
    .sp-land-desk p {{
      font-family: var(--font-body);
      font-size: 15px;
      font-weight: 300;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0 0 32px 0;
    }}

    .sp-desk-meta {{
      border-top: 1px solid var(--sp-hairline);
      padding-top: 26px;
      margin-bottom: 32px;
    }}
    .sp-desk-row {{
      margin-bottom: 18px;
    }}
    .sp-desk-label {{
      display: block;
      font-size: 10px;
      font-weight: 500;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      color: var(--sp-subtle);
      margin-bottom: 5px;
    }}
    .sp-desk-value {{
      font-size: 14.5px;
      font-weight: 400;
      color: var(--sp-ink);
      text-decoration: none;
      line-height: 1.55;
    }}
    a.sp-desk-value:hover {{
      opacity: 0.7;
    }}

    /* Form Card & Pipedrive Slot */
    .sp-form-card {{
      background-color: var(--sp-white);
      border: 1px solid var(--sp-hairline);
      padding: clamp(28px, 4vw, 52px);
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
       SECTION 6: LANDOWNER FAQ ACCORDION (PURE WHITE)
       ======================================================================== */
    .sp-land-faq {{
      background-color: var(--sp-white);
      padding: clamp(88px, 10vw, 136px) 0;
    }}
    .sp-faq-grid {{
      display: grid;
      grid-template-columns: 0.78fr 1.22fr;
      gap: clamp(40px, 6vw, 88px);
      align-items: start;
    }}
    .sp-faq-left h2 {{
      font-family: var(--font-display);
      font-size: clamp(30px, 3.2vw, 44px);
      font-weight: 300;
      line-height: 1.14;
      color: var(--sp-ink);
      margin: 14px 0 18px 0;
    }}
    .sp-faq-left p {{
      font-size: 14.5px;
      font-weight: 300;
      line-height: 1.75;
      color: var(--sp-muted);
      margin: 0 0 28px 0;
    }}

    .sp-faq-list {{
      border-top: 1px solid var(--sp-hairline);
    }}
    .sp-faq-item {{
      border-bottom: 1px solid var(--sp-hairline);
    }}
    .sp-faq-item summary {{
      list-style: none;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
      padding: 24px 0;
      cursor: pointer;
      font-family: var(--font-display);
      font-size: clamp(18px, 1.65vw, 22px);
      font-weight: 300;
      line-height: 1.35;
      color: var(--sp-ink);
      user-select: none;
    }}
    .sp-faq-item summary::-webkit-details-marker {{
      display: none;
    }}
    .sp-faq-plus {{
      position: relative;
      width: 16px;
      height: 16px;
      flex-shrink: 0;
    }}
    .sp-faq-plus::before,
    .sp-faq-plus::after {{
      content: '';
      position: absolute;
      background-color: var(--sp-charcoal);
      transition: transform 0.3s ease, opacity 0.3s ease;
    }}
    .sp-faq-plus::before {{
      top: 7.5px;
      left: 0;
      width: 16px;
      height: 1px;
    }}
    .sp-faq-plus::after {{
      top: 0;
      left: 7.5px;
      width: 1px;
      height: 16px;
    }}
    .sp-faq-item[open] .sp-faq-plus::after {{
      transform: rotate(90deg);
      opacity: 0;
    }}
    .sp-faq-answer {{
      padding: 0 36px 26px 0;
      font-family: var(--font-body);
      font-size: 14.5px;
      font-weight: 300;
      line-height: 1.8;
      color: var(--sp-muted);
      margin: 0;
    }}

    /* ========================================================================
       RESPONSIVE BREAKPOINTS
       ======================================================================== */
    @media (max-width: 980px) {{
      .sp-land-intro-grid,
      .sp-criteria-grid,
      .sp-land-form-grid,
      .sp-faq-grid {{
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
      .sp-faq-answer {{
        padding-right: 0;
      }}
    }}
"""

JSON_LD = """  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebPage",
        "@id": "https://silverpine.ch/land-acquisition.html#webpage",
        "url": "https://silverpine.ch/land-acquisition.html",
        "name": "Sell Land in Switzerland | Direct Land Acquisition | Silverpine",
        "description": "Sell building plots, development land, or redevelopment properties directly to Silverpine across Canton de Vaud (Nyon, La Côte), Geneva, and Central Switzerland. 100% confidential, commission-free, backed by Swiss family capital.",
        "inLanguage": "en-US"
      },
      {
        "@type": "Service",
        "name": "Direct Land Acquisition & Property Development in Switzerland",
        "serviceType": "Real Estate Land Acquisition",
        "provider": {
          "@type": "RealEstateAgent",
          "name": "Silverpine AG",
          "url": "https://silverpine.ch/",
          "telephone": "+41 79 395 49 58",
          "email": "sales@silverpine.ch",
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
            {"@type": "AdministrativeArea", "name": "La Côte"},
            {"@type": "AdministrativeArea", "name": "Canton de Genève"},
            {"@type": "AdministrativeArea", "name": "Canton of Nidwalden"},
            {"@type": "AdministrativeArea", "name": "Canton of Lucerne"},
            {"@type": "AdministrativeArea", "name": "Canton of Zug"}
          ]
        },
        "description": "Confidential, commission-free direct acquisition of building land, large residential estates, and teardown properties across Switzerland."
      },
      {
        "@type": "FAQPage",
        "mainEntity": [
          {
            "@type": "Question",
            "name": "Why should I sell directly to Silverpine rather than through a real estate broker?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Selling directly to Silverpine eliminates intermediary brokerage commissions (typically 3% to 5% plus VAT). It also ensures complete discretion with no public portals, advertisements, or neighborhood signage, while allowing you to negotiate directly with the capitalized decision-maker."
            }
          },
          {
            "@type": "Question",
            "name": "How do you calculate the value of my building plot?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "We apply the standardized Swiss residual land value method (valeur résiduelle / Residualwertmethode). Our architects evaluate maximum constructible gross floor area (IUS/IBUS) under communal zoning rules (PGA/PACom), construction costs, and local end-sale values to present a fair, transparent market offer."
            }
          },
          {
            "@type": "Question",
            "name": "Can I remain in my current home until construction permits are obtained?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Yes. Because permitting in Canton de Vaud or Central Switzerland typically requires 12 to 24 months, we regularly structure delayed ownership transfers or occupancy agreements so you can plan your transition comfortably with a secured sale price."
            }
          },
          {
            "@type": "Question",
            "name": "Can I exchange my land for a newly built luxury villa in the development?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Yes. A property swap (dation en paiement / Realabtausch) allows you to exchange all or part of your land value for a turnkey contemporary villa in the completed development, often with favorable Swiss capital gains tax treatment."
            }
          },
          {
            "@type": "Question",
            "name": "What if my land has multiple heirs or complex ownership?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "We regularly partner with family offices, estates (hoiries), and legal representatives to resolve cadastral matters and structure clear, equitable settlements for all parties."
            }
          }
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
  <title>Sell Land in Switzerland | Direct Land Acquisition | Silverpine</title>
  <meta name="description" content="Sell building plots, development land, or redevelopment properties directly to Silverpine across Canton de Vaud (Nyon, La Côte), Geneva, and Central Switzerland. 100% confidential, commission-free, backed by Swiss family capital." />
  <meta name="keywords" content="sell land Switzerland, Bauland verkaufen Schweiz, vendre terrain constructible Suisse, direct land acquisition Vaud Nyon La Côte, Swiss real estate developer buying land, Silverpine" />
  <link rel="canonical" href="https://silverpine.ch/land-acquisition.html" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Sell Land in Switzerland | Direct Land Acquisition | Silverpine" />
  <meta property="og:description" content="Confidential, commission-free acquisition of building plots and development land across Canton de Vaud, Geneva, and Central Switzerland." />
  <meta property="og:url" content="https://silverpine.ch/land-acquisition.html" />
  <meta property="og:site_name" content="Silverpine" />
  <meta property="og:image" content="assets/images/domaine-project-view.webp" />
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
  <style id="sp-land-acquisition-css">
{LAND_CSS}
  </style>
</head>
<body class="sp-land-page">

  {make_springs_header("land-acquisition.html", start_dark=True)}

  {springs_menu_html}

  <main>

    <!-- ======================================================================
         SECTION 1: FULL-BLEED ARCHITECTURAL HERO
         ====================================================================== -->
    <section class="sp-page-hero" id="spLandHero" data-header-theme="dark">
      <div class="sp-hero-media-bg" aria-hidden="true">
        <img src="assets/images/domaine-project-view.webp" alt="Swiss residential land parcel and master-planned luxury villas by Silverpine" fetchpriority="high" />
      </div>
      <div class="sp-hero-scrim" aria-hidden="true"></div>

      <div class="sp-hero-inner">
        <div class="sp-hero-middle-left">
          <span class="sp-hero-eyebrow">Direct Swiss Land Acquisition</span>
          <p>We acquire building plots, tear-down properties, and residential development land across Canton de Vaud, Greater Geneva, and Central Switzerland. Confidential, commission-free, and backed by family capital.</p>
          <div class="sp-hero-actions">
            <a href="#land-proposal" class="sp-proj-btn sp-proj-btn--light">
              <span>Submit a Land Proposal</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
            <a href="#criteria" class="sp-proj-btn sp-proj-btn--light">
              <span>Acquisition Criteria</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
          </div>
        </div>

        <div class="sp-hero-bottom-right">
          <h1>Sell Your Land Directly<br />to a Swiss Developer.</h1>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 2: GENERATIONAL, DIRECT PARTNER (PURE WHITE)
         ====================================================================== -->
    <section class="sp-land-intro">
      <div class="sp-container">
        <div class="sp-land-intro-grid">
          <div class="sp-land-intro-left sp-reveal">
            <span class="sp-eyebrow">Principal Buyer</span>
            <h2>A Generational, Direct Partner for Landowners</h2>
          </div>

          <div class="sp-land-intro-right sp-reveal">
            <p>Selling building land or a family estate with densification potential is a major milestone. Unlike traditional brokers who list properties publicly, Silverpine acquires land directly as the principal developer and long-term investor.</p>
            <p>Founded by the Meister family in Nidwalden with active developments across Canton de Vaud, our company deploys independent Swiss family capital. This enables fast, discreet decision-making, direct communication without intermediary commissions, and bespoke transaction structures that honor your land&rsquo;s legacy.</p>

            <div class="sp-land-founder-note">
              <blockquote>&ldquo;Our capital is patient, our perspective generational, and our mandate uncompromising: to build sustainable value that compounds over decades.&rdquo;</blockquote>
              <cite>Stefan Meister &middot; Founder &amp; President</cite>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 3: ADVANTAGES OF SELLING DIRECTLY (#f8f8f8)
         ====================================================================== -->
    <section class="sp-land-advantages">
      <div class="sp-container">
        <div class="sp-section-header sp-reveal">
          <div>
            <span class="sp-eyebrow">Why Silverpine</span>
            <h2>The Advantages of Selling Directly to Us</h2>
          </div>
          <p>We eliminate friction, speculation, and brokerage commissions by providing a transparent, direct relationship with the decision-maker from day one.</p>
        </div>

        <div class="sp-adv-grid sp-reveal">
          <article class="sp-adv-card">
            <h3>Absolute Discretion</h3>
            <p>No public listings, no intrusive signage, and no online portals. We execute a formal Non-Disclosure Agreement (NDA) prior to any cadastral, zoning, or technical review.</p>
          </article>

          <article class="sp-adv-card">
            <h3>Rigorous Valuation</h3>
            <p>Our in-house architects and zoning specialists analyze communal master plans (PGA/PACom) and density coefficients to offer the true residual market value of your plot.</p>
          </article>

          <article class="sp-adv-card">
            <h3>Flexible Deal Models</h3>
            <p>Whether you prefer an outright cash sale, delayed handover with continued occupancy, a joint venture, or a turnkey swap for a residence in the finished project, we tailor terms to your goals.</p>
          </article>

          <article class="sp-adv-card">
            <h3>Direct Swiss Capital</h3>
            <p>We operate with our own private family equity. You do not wait on lengthy institutional credit committees or external syndicates&mdash;our commitments are firm and swift.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 4: LAND ACQUISITION CRITERIA (PURE WHITE)
         ====================================================================== -->
    <section class="sp-land-criteria" id="criteria">
      <div class="sp-container">
        <div class="sp-section-header sp-reveal">
          <div>
            <span class="sp-eyebrow">Acquisition Mandate</span>
            <h2>Our Land Acquisition Criteria</h2>
          </div>
          <p>Silverpine actively evaluates residential plots, estates, and redevelopment opportunities across key Swiss regions, working directly with owners, notaries, family offices, and selected brokers.</p>
        </div>

        <div class="sp-criteria-grid">
          <div class="sp-criteria-col sp-reveal">
            <span class="sp-eyebrow">Geography</span>
            <h3>Target Cantons &amp; Communes</h3>
            <ul class="sp-criteria-list">
              <li>
                <span class="sp-criteria-item-title">Canton de Vaud &mdash; District of Nyon &amp; La C&ocirc;te</span>
                <span class="sp-criteria-item-desc">Nyon, Tr&eacute;lex, Givrins, Tannay, Founex, Coppet, Commugny, Mies, Crans-pr&egrave;s-C&eacute;ligny, Saint-Prex, Morges, Rolle, Aubonne, and Saint-Cergue.</span>
              </li>
              <li>
                <span class="sp-criteria-item-title">Canton de Gen&egrave;ve</span>
                <span class="sp-criteria-item-desc">Rive Droite, Rive Gauche, and prime residential municipalities bordering Terre Sainte.</span>
              </li>
              <li>
                <span class="sp-criteria-item-title">Central Switzerland &mdash; Lake Lucerne &amp; Zug</span>
                <span class="sp-criteria-item-desc">Canton of Nidwalden (Ennetb&uuml;rgen, Hergiswil, Stans, Buochs), prime residential sites in Canton Lucerne, and Canton Zug.</span>
              </li>
            </ul>
          </div>

          <div class="sp-criteria-col sp-reveal">
            <span class="sp-eyebrow">Asset Profile</span>
            <h3>Property &amp; Plot Typologies</h3>
            <ul class="sp-criteria-list">
              <li>
                <span class="sp-criteria-item-title">Bare Building Land</span>
                <span class="sp-criteria-item-desc">From 800 m&sup2; up to 25,000+ m&sup2; zoned for residential villas, townhomes, or boutique residences.</span>
              </li>
              <li>
                <span class="sp-criteria-item-title">Existing Properties on Large Grounds</span>
                <span class="sp-criteria-item-desc">Single-family villas on oversized plots with potential for subdivision, detachment, or architectural densification.</span>
              </li>
              <li>
                <span class="sp-criteria-item-title">Redevelopment &amp; Teardown Sites</span>
                <span class="sp-criteria-item-desc">Outdated residences, estates requiring complete reconstruction, or sites convertible to residential zoning.</span>
              </li>
              <li>
                <span class="sp-criteria-item-title">Master Plan Land (Plan de Quartier)</span>
                <span class="sp-criteria-item-desc">Parcels subject to upcoming communal rezoning, neighborhood master plans, or densification mandates.</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 5: CONFIDENTIAL LAND PROPOSAL — PIPEDRIVE READY (#f8f8f8)
         ====================================================================== -->
    <section class="sp-land-form-section" id="land-proposal">
      <div class="sp-container">
        <div class="sp-land-form-grid">
          <div class="sp-land-desk sp-reveal">
            <span class="sp-eyebrow">Confidential Valuation</span>
            <h2>Request a Non-Binding Land Valuation</h2>
            <p>Share preliminary details regarding your plot or property. Stefan Meister and our land acquisition desk personally review every dossier and respond discreetly within 3 to 5 business days.</p>

            <div class="sp-desk-meta">
              <div class="sp-desk-row">
                <span class="sp-desk-label">Direct Desk</span>
                <span class="sp-desk-value">Stefan Meister &middot; Land Acquisition</span>
              </div>
              <div class="sp-desk-row">
                <span class="sp-desk-label">Telephone</span>
                <a href="tel:+41793954958" class="sp-desk-value">+41 79 395 49 58</a>
              </div>
              <div class="sp-desk-row">
                <span class="sp-desk-label">Email</span>
                <a href="mailto:sales@silverpine.ch" class="sp-desk-value">sales@silverpine.ch</a>
              </div>
              <div class="sp-desk-row">
                <span class="sp-desk-label">Headquarters</span>
                <span class="sp-desk-value">B&uuml;rgenstockstrasse 52, CH-6373 Ennetb&uuml;rgen</span>
              </div>
            </div>

            <a href="contact-us.html" class="sp-proj-btn">
              <span>General &amp; Residential Inquiries</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
          </div>

          <div class="sp-form-card sp-reveal">
            <div class="sp-form-card-head">
              <span class="sp-eyebrow">Strictly Confidential &middot; NDA Available</span>
              <h3>Submit a Land or Property Opportunity</h3>
              <p>Direct inquiries from landowners, estates, notaries, family offices, and brokers are treated in strict confidence.</p>
            </div>

            <!-- ============================================================
                 PIPEDRIVE WEB FORM EMBED SLOT (LAND ACQUISITION)
                 To activate Pipedrive, replace the fallback <form> inside
                 #spPipedriveLandAcquisition with your Pipedrive Web Form
                 embed snippet (<div> + <script src="https://webforms.pipedrive.com/f/loader">).
                 ============================================================ -->
            <div id="spPipedriveLandAcquisition" class="sp-pipedrive-slot" data-pipedrive-form="land-acquisition">
              <form id="spLandProposalForm" novalidate>
                <div class="sp-form-row-2">
                  <div class="sp-field">
                    <label for="spLandName">Full Name *</label>
                    <input type="text" id="spLandName" name="name" required autocomplete="name" placeholder="Your name" />
                  </div>
                  <div class="sp-field">
                    <label for="spLandRole">Your Capacity *</label>
                    <select id="spLandRole" name="role" required>
                      <option value="Landowner / Seller">Landowner / Property Owner</option>
                      <option value="Family Office / Estate">Family Office / Estate (Hoirie)</option>
                      <option value="Broker / Advisor">Real Estate Broker / Advisor</option>
                      <option value="Notary / Legal">Notary / Legal Representative</option>
                    </select>
                  </div>
                </div>

                <div class="sp-form-row-2">
                  <div class="sp-field">
                    <label for="spLandEmail">Email Address *</label>
                    <input type="email" id="spLandEmail" name="email" required autocomplete="email" placeholder="name@example.ch" />
                  </div>
                  <div class="sp-field">
                    <label for="spLandPhone">Telephone</label>
                    <input type="tel" id="spLandPhone" name="phone" autocomplete="tel" placeholder="+41 ..." />
                  </div>
                </div>

                <div class="sp-form-row-2">
                  <div class="sp-field">
                    <label for="spLandLocation">Municipality &amp; Canton *</label>
                    <input type="text" id="spLandLocation" name="location" required placeholder="e.g. Tr&eacute;lex (VD), Nyon, Ennetb&uuml;rgen (NW)" />
                  </div>
                  <div class="sp-field">
                    <label for="spLandSize">Approx. Plot Area / Parcel No.</label>
                    <input type="text" id="spLandSize" name="plot_size" placeholder="e.g. 2,400 m&sup2; / Parcel #412" />
                  </div>
                </div>

                <div class="sp-field">
                  <label for="spLandNotes">Property Overview &amp; Objectives</label>
                  <textarea id="spLandNotes" name="notes" placeholder="Share any relevant details (bare land, existing villa, preferred timeline, NDA request, or target structure)."></textarea>
                </div>

                <label class="sp-checkbox-row">
                  <input type="checkbox" id="spLandConsent" required />
                  <span>I acknowledge Silverpine&rsquo;s <a href="privacy-policy.html">Privacy Policy</a> and request that this submission be handled in strict confidence.</span>
                </label>

                <button type="submit" class="sp-submit-btn">
                  <span>Submit Confidential Proposal</span>
                  <span aria-hidden="true">&#8599;</span>
                </button>

                <div id="spLandFormFeedback" class="sp-form-feedback" role="status" aria-live="polite"></div>
              </form>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ======================================================================
         SECTION 6: FREQUENTLY ASKED QUESTIONS FOR LANDOWNERS (PURE WHITE)
         ====================================================================== -->
    <section class="sp-land-faq" id="faq">
      <div class="sp-container">
        <div class="sp-faq-grid">
          <div class="sp-faq-left sp-reveal">
            <span class="sp-eyebrow">Landowner Guidance</span>
            <h2>Frequently Asked Questions</h2>
            <p>Clear answers on direct valuation, discretion, Swiss tax-efficient swaps, and flexible handover timelines.</p>
            <a href="#land-proposal" class="sp-proj-btn">
              <span>Speak With Our Desk</span>
              <span class="arr" aria-hidden="true">&#8599;</span>
            </a>
          </div>

          <div class="sp-faq-list sp-reveal">
            <details class="sp-faq-item" open>
              <summary>
                <span>Why should I sell directly to Silverpine rather than through a real estate broker?</span>
                <span class="sp-faq-plus" aria-hidden="true"></span>
              </summary>
              <p class="sp-faq-answer">Selling directly to Silverpine eliminates intermediary brokerage commissions (typically 3% to 5% plus VAT). Furthermore, it provides complete discretion with no public advertisements, online portals, or neighborhood signage. You negotiate directly with the capitalized decision-maker, ensuring faster closings and customized transaction terms.</p>
            </details>

            <details class="sp-faq-item">
              <summary>
                <span>How do you calculate the value of my building plot?</span>
                <span class="sp-faq-plus" aria-hidden="true"></span>
              </summary>
              <p class="sp-faq-answer">We utilize the standardized Swiss residual land value method (<em>valeur r&eacute;siduelle / Residualwertmethode</em>). Our architects assess the maximum constructible gross floor area (IUS/IBUS) according to communal zoning regulations (PGA/PACom), projected construction costs, and localized end-sale values for luxury residences to present you with a competitive, fair market offer.</p>
            </details>

            <details class="sp-faq-item">
              <summary>
                <span>Can I remain in my current home until construction permits are obtained?</span>
                <span class="sp-faq-plus" aria-hidden="true"></span>
              </summary>
              <p class="sp-faq-answer">Yes. Because obtaining architectural permits in Canton de Vaud or Central Switzerland typically requires 12 to 24 months, we frequently structure delayed ownership transfers or occupancy agreements. This allows you to comfortably plan your future residence while securing a guaranteed sale price.</p>
            </details>

            <details class="sp-faq-item">
              <summary>
                <span>Can I exchange my land for a newly built luxury villa in the development?</span>
                <span class="sp-faq-plus" aria-hidden="true"></span>
              </summary>
              <p class="sp-faq-answer">Yes. A property swap (<em>dation en paiement / Realabtausch</em>) is an attractive option. You can exchange all or part of your land value for a bespoke, contemporary turnkey villa in the completed estate, often accompanied by favorable Swiss capital gains tax treatment.</p>
            </details>

            <details class="sp-faq-item">
              <summary>
                <span>What if my land has multiple heirs or complex ownership?</span>
                <span class="sp-faq-plus" aria-hidden="true"></span>
              </summary>
              <p class="sp-faq-answer">We regularly work with family offices, estates (<em>hoiries</em>), and legal representatives. We assist in resolving cadastral details, boundary rectifications, and structuring transparent settlements that provide equitable liquidity to all parties involved.</p>
            </details>
          </div>
        </div>
      </div>
    </section>

  </main>

  {original_footer_html}

  {SPRINGS_HEADER_JS}
  {shared_menu_js}

  <script id="sp-land-page-js">
    (function() {{
      // Hero settle animation
      const hero = document.getElementById('spLandHero');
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

      // Fallback confidential form handler (active until Pipedrive embed replaces it)
      const form = document.getElementById('spLandProposalForm');
      const feedback = document.getElementById('spLandFormFeedback');
      if (form && feedback) {{
        form.addEventListener('submit', function(e) {{
          e.preventDefault();
          const name = (document.getElementById('spLandName').value || '').trim();
          const email = (document.getElementById('spLandEmail').value || '').trim();
          const location = (document.getElementById('spLandLocation').value || '').trim();
          const consent = document.getElementById('spLandConsent').checked;

          if (!name || !email || !location || !consent) {{
            feedback.textContent = 'Please complete all required fields (Name, Email, Municipality & Canton) and confirm confidentiality acknowledgment.';
            feedback.classList.add('is-shown');
            return;
          }}

          const role = document.getElementById('spLandRole').value;
          const phone = document.getElementById('spLandPhone').value;
          const size = document.getElementById('spLandSize').value;
          const notes = document.getElementById('spLandNotes').value;

          const subject = encodeURIComponent('Confidential Land Proposal — ' + location);
          const body = encodeURIComponent(
            'Name: ' + name + '\\n' +
            'Capacity: ' + role + '\\n' +
            'Email: ' + email + '\\n' +
            'Telephone: ' + (phone || 'Not provided') + '\\n' +
            'Municipality & Canton: ' + location + '\\n' +
            'Approx. Area / Parcel: ' + (size || 'Not provided') + '\\n\\n' +
            'Overview:\\n' + (notes || '—')
          );

          feedback.innerHTML = 'Thank you, <strong>' + name.replace(/</g, '&lt;') + '</strong>. Your confidential proposal summary is prepared for Stefan Meister&rsquo;s desk. <a href="mailto:sales@silverpine.ch?subject=' + subject + '&body=' + body + '" style="color:#2d2d2d;text-decoration:underline;">Click here if your email client did not open automatically</a>, or call <a href="tel:+41793954958" style="color:#2d2d2d;text-decoration:underline;">+41 79 395 49 58</a>.';
          feedback.classList.add('is-shown');
          window.location.href = 'mailto:sales@silverpine.ch?subject=' + subject + '&body=' + body;
        }});
      }}
    }})();
  </script>
</body>
</html>
"""

with open('land-acquisition.html', 'w', encoding='utf-8') as f:
    f.write(PAGE_HTML)

print("SUCCESS: Built crisp monochrome architectural land-acquisition.html (" + str(len(PAGE_HTML)) + " bytes)")
