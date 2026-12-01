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

TEAM_PROFILES = [
    {
        'slug': 'stefan-meister.html',
        'name': 'Stefan Meister',
        'role': 'Founder & President',
        'photo': 'assets/images/Stefan-Meister-hs.webp',
        'meta_desc': 'Stefan Meister — Founder & President of Silverpine AG. Decades of international leadership, governance, and multi-asset investment experience.',
        'bio': [
            'Stefan Meister brings several decades of international leadership, governance and investment experience. After completing his studies in Economics (lic. rer. pol.) in Basel, Switzerland, he began his career in finance and controlling at Sandoz Pharma AG (today Novartis).',
            'He later joined Celesio AG (today PHOENIX Pharma SE), where he initially served as CFO of the UK operations and played a key role in the acquisition and integration of the UK pharmaceutical wholesale and pharmacy business. In 1999, he was appointed to the Management Board of the group in Stuttgart, holding responsibility for finance and key central functions, including the rapidly expanding international pharmacy business.',
            'Subsequently, he joined the Management Board of Franz Haniel & Cie. GmbH in Germany as CFO, overseeing multiple business units and group-wide functions.',
            'From 2011 to 2024, Stefan Meister served as Chief Operating Officer of Waypoint Capital (today B-FLEXION) in Geneva. In this role, he was also Managing Director, Board Member and Vice Chairman across the group and its portfolio companies, managing a globally diversified multi-asset investment portfolio.',
            'He currently serves on the Board of Directors of Institut Straumann AG and is Chairman of the Board of Grand Hotel Les Trois Rois in Basel. He is also engaged in various initiatives at the University of St. Gallen.',
        ],
    },
    {
        'slug': 'daniel-meister.html',
        'name': 'Daniel Meister',
        'role': 'Managing Partner',
        'photo': 'assets/images/Daniel-Meister-hs.webp',
        'meta_desc': 'Daniel Meister — Managing Partner & Head of Real Estate at Silverpine AG. International entrepreneurship and Swiss wealth management expertise.',
        'bio': [
            'Daniel Meister holds a Bachelor’s degree in Entrepreneurship from Babson College, Massachusetts (2019), during which he was also a visiting student at Università Bocconi, and a Master’s degree in Wealth Management from the Université de Genève (2022), completed within the Swiss Finance Institute program (SFI).',
            'He began his career at Silverpine AG in 2019, where he has been actively involved in the firm’s asset management activities, including Fortis Capital in Luxembourg, which he oversees. In 2022, he completed a professional internship at Comgest Asset Management in Paris, focusing on U.S. equities.',
            'Since 2023, Daniel heads the Real Estate division at Silverpine AG. With an international academic and professional background, he combines an entrepreneurial mindset with solid investment expertise.',
            'He is fluent in German, English, French, Spanish, and Italian, enabling him to work effectively with a diverse, international client base.',
        ],
    },
    {
        'slug': 'marco-meister.html',
        'name': 'Marco Meister',
        'role': 'Managing Partner',
        'photo': 'assets/images/Marco-Meister.webp',
        'meta_desc': 'Marco Meister — Managing Partner at Silverpine AG. Technology entrepreneur, inventor, and University of St. Gallen economics graduate.',
        'bio': [
            'Marco Meister holds a Bachelor’s degree in Economics from the University of St. Gallen (2018). During his studies, he was a visiting student at Brown University, Columbia University, the Wharton School of the University of Pennsylvania, as well as at the National University of Singapore.',
            'He is an accomplished technology entrepreneur and inventor, having founded atwork Corporate AG in 2018, a leading provider of advanced people analytics solutions.',
            'Since 2026, Marco Meister has been active at Silverpine in asset management. He combines a strong entrepreneurial mindset with international academic exposure and a technology-driven perspective on investment processes.',
            'He is fluent in German, English and Spanish.',
        ],
    },
]

PROFILE_CSS = f"""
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

    /* Unified Editorial Button (LABEL   ↗ / LINE) */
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

    /* Minimal Top Breadcrumb Bar — Seamless Pure White, Zero Clutter Lines */
    .sp-profile-top-bar {{
      margin-top: 86px;
      background-color: var(--sp-white);
    }}

    .sp-profile-crumb-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
      padding: 26px 0 12px 0;
      flex-wrap: wrap;
    }}

    .sp-crumb-trail {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--sp-subtle);
    }}
    .sp-crumb-trail a {{
      color: var(--sp-subtle);
      text-decoration: none;
      transition: color 0.25s ease;
    }}
    .sp-crumb-trail a:hover {{ color: var(--sp-ink); }}
    .sp-crumb-current {{ color: var(--sp-ink); }}

    .sp-back-link {{
      font-size: 10.5px;
      font-weight: 500;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--sp-ink);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      transition: opacity 0.25s ease;
    }}
    .sp-back-link:hover {{ opacity: 0.6; }}

    /* Main Split Profile Section — Clean, Open Editorial Grid */
    .sp-profile-main {{
      background-color: var(--sp-white);
      padding: clamp(28px, 4vh, 48px) 0 clamp(84px, 10vh, 128px);
    }}

    .sp-profile-grid {{
      display: grid;
      grid-template-columns: 0.84fr 1.16fr;
      gap: clamp(40px, 6vw, 88px);
      align-items: start;
    }}

    /* Left Column: Clean Portrait */
    .sp-profile-left {{
      padding: 0;
    }}

    .sp-profile-portrait {{
      width: 100%;
      aspect-ratio: 3 / 3.7;
      overflow: hidden;
      background-color: var(--sp-grey);
    }}

    .sp-profile-portrait img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
    }}

    /* Right Column: Role, Name, Original Bio, Clean Actions */
    .sp-profile-right {{
      padding: 8px 0 0 0;
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
    }}

    .sp-profile-name {{
      font-family: var(--font-display);
      font-size: clamp(42px, 4.8vw, 68px);
      font-weight: 300;
      line-height: 1.02;
      letter-spacing: -0.02em;
      color: var(--sp-ink);
      margin: 14px 0 36px 0;
    }}

    .sp-bio-paragraphs {{
      display: flex;
      flex-direction: column;
      gap: 20px;
      margin-bottom: 44px;
    }}

    .sp-bio-paragraphs p {{
      font-size: 14.5px;
      line-height: 1.88;
      color: var(--sp-muted);
      margin: 0;
      max-width: 620px;
    }}

    .sp-profile-actions {{
      display: flex;
      align-items: center;
      gap: 36px;
      flex-wrap: wrap;
    }}

    @media (max-width: 980px) {{
      .sp-profile-grid {{
        grid-template-columns: 1fr;
        gap: 40px;
      }}
    }}

    @media (max-width: 768px) {{
      .sp-profile-top-bar {{
        margin-top: 66px;
      }}
    }}

    {SPRINGS_HEADER_CSS}
    {shared_menu_footer_css}
"""

for person in TEAM_PROFILES:
    bio_html = "".join([f'<p>{para}</p>' for para in person['bio']])

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{person['name']} | {person['role']} — Silverpine</title>
  <meta name="description" content="{person['meta_desc']}" />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="https://silverpine.ch/{person['slug']}" />
  <meta property="og:type" content="profile" />
  <meta property="og:title" content="{person['name']} | {person['role']} — Silverpine" />
  <meta property="og:description" content="{person['meta_desc']}" />
  <meta property="og:image" content="{person['photo']}" />
  <link rel="icon" type="image/jpeg" sizes="32x32" href="assets/images/cropped-silverpine-favicon-32x32.jpg" />
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/cropped-silverpine-favicon-180x180.jpg" />
  <link rel="stylesheet" href="https://use.typekit.net/ocw6jkq.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet" />
  <style>
    {PROFILE_CSS}
  </style>
</head>
<body>

  {make_springs_header(person['slug'], start_dark=False)}
  {springs_menu_html}

  <main>
    <!-- Minimal Top Breadcrumb Row -->
    <div class="sp-profile-top-bar">
      <div class="sp-container">
        <div class="sp-profile-crumb-row">
          <div class="sp-crumb-trail">
            <a href="index.html">Home</a>
            <span>/</span>
            <a href="about-us.html">About Us</a>
            <span>/</span>
            <a href="about-us.html#our-team">Our Team</a>
            <span>/</span>
            <span class="sp-crumb-current">{person['name']}</span>
          </div>
          <a href="about-us.html#our-team" class="sp-back-link">&larr; Back to Our Team</a>
        </div>
      </div>
    </div>

    <!-- Main Profile Split (Clean Portrait + Original Bio Only) -->
    <section class="sp-profile-main">
      <div class="sp-container">
        <div class="sp-profile-grid">
          <div class="sp-profile-left">
            <div class="sp-profile-portrait">
              <img src="{person['photo']}" alt="{person['name']} — {person['role']}" fetchpriority="high" />
            </div>
          </div>

          <div class="sp-profile-right">
            <span class="sp-eyebrow">{person['role']}</span>
            <h1 class="sp-profile-name">{person['name']}</h1>
            <div class="sp-bio-paragraphs">
              {bio_html}
            </div>

            <div class="sp-profile-actions">
              <a href="contact-us.html" class="sp-proj-btn">
                <span>Get in Touch</span>
                <span class="arr">&#8599;</span>
              </a>
              <a href="our-projects.html" class="sp-proj-btn">
                <span>Explore Our Projects</span>
                <span class="arr">&#8599;</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  {original_footer_html}
  {SPRINGS_HEADER_JS}
  {shared_menu_js}
</body>
</html>
"""
    with open(person['slug'], 'w', encoding='utf-8') as f:
        f.write(page_html)
    print(f"SUCCESS: Built {person['slug']} ({len(page_html)} bytes)")
